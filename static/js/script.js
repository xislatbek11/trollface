// Navbar functionality
const navbar = document.getElementById('navbar');
const navToggle = document.getElementById('navToggle');
const navMenu = document.getElementById('navMenu');
const navLinks = document.querySelectorAll('.nav-link');

// Navbar scroll effect
window.addEventListener('scroll', () => {
    if (window.scrollY > 50) {
        navbar.classList.add('scrolled');
    } else {
        navbar.classList.remove('scrolled');
    }
});

// Mobile menu toggle
if (navToggle) {
    navToggle.addEventListener('click', () => {
        navMenu.classList.toggle('active');
        navToggle.classList.toggle('active');
    });
}

// Close mobile menu when clicking on a link
navLinks.forEach(link => {
    link.addEventListener('click', () => {
        navMenu.classList.remove('active');
        navToggle.classList.remove('active');
    });
});

// Smooth scroll for anchor links
navLinks.forEach(link => {
    link.addEventListener('click', (e) => {
        const href = link.getAttribute('href');
        if (href.startsWith('#')) {
            e.preventDefault();
            const targetId = href.substring(1);
            const targetElement = document.getElementById(targetId);
            if (targetElement) {
                targetElement.scrollIntoView({
                    behavior: 'smooth',
                    block: 'start'
                });
            }
        }
    });
});

// Video card animations on scroll
const observerOptions = {
    threshold: 0.1,
    rootMargin: '0px 0px -50px 0px'
};

const observer = new IntersectionObserver((entries) => {
    entries.forEach(entry => {
        if (entry.isIntersecting) {
            entry.target.classList.add('visible');
            observer.unobserve(entry.target);
        }
    });
}, observerOptions);

// Observe all video cards
document.addEventListener('DOMContentLoaded', () => {
    const videoCards = document.querySelectorAll('.video-card');
    videoCards.forEach((card) => {
        const delay = card.getAttribute('data-delay') || 0;
        card.style.animationDelay = `${delay * 0.1}s`;
        observer.observe(card);
    });

    // Scroll to videos section when clicking "Ko'rishni boshlash"
    const startButton = document.querySelector('.btn-primary');
    if (startButton) {
        startButton.addEventListener('click', () => {
            const videoGrid = document.getElementById('videoGrid');
            if (videoGrid) {
                videoGrid.scrollIntoView({
                    behavior: 'smooth',
                    block: 'start'
                });
            }
        });
    }
});

// Video modal functionality
let currentVideoId = null;
let currentVideoUrl = null;

function openVideo(videoId) {
    currentVideoId = videoId;
    const modal = document.getElementById('videoModal');
    const videoPlayer = document.getElementById('videoPlayer');
    const videoInfo = document.getElementById('videoInfo');
    
    // Show loading state
    videoPlayer.innerHTML = '<div class="loading"><div class="spinner"></div><p>Yuklanmoqda...</p></div>';
    modal.style.display = 'block';
    document.body.style.overflow = 'hidden';
    
    // Fetch video details
    fetch(`/video/${videoId}/`)
        .then(response => response.text())
        .then(html => {
            const parser = new DOMParser();
            const doc = parser.parseFromString(html, 'text/html');
            const videoElement = doc.querySelector('.video-player-element');
            const iframe = doc.querySelector('.video-iframe');
            const details = doc.querySelector('.video-details');
            
            // Video fayl yoki iframe ni ko'rsatish
            if (videoElement) {
                videoPlayer.innerHTML = videoElement.outerHTML;
                currentVideoUrl = videoElement.querySelector('source')?.src || '';
            } else if (iframe) {
                videoPlayer.innerHTML = iframe.outerHTML;
                currentVideoUrl = iframe.src;
            } else {
                videoPlayer.innerHTML = '<div class="no-video-message"><i class="fas fa-exclamation-triangle"></i><p>Video topilmadi</p></div>';
            }
            
            if (details) {
                const title = details.querySelector('h2')?.textContent || '';
                const artist = details.querySelector('.artist')?.textContent || '';
                const stats = details.querySelector('.video-stats')?.innerHTML || '';
                const description = details.querySelector('.description')?.innerHTML || '';
                
                videoInfo.innerHTML = `
                    <h2>${title}</h2>
                    ${artist ? `<p class="artist">${artist}</p>` : ''}
                    <div class="video-stats">${stats}</div>
                    ${description ? `<div class="description">${description}</div>` : ''}
                `;
            }
        })
        .catch(error => {
            console.error('Error:', error);
            videoPlayer.innerHTML = '<div class="no-video-message"><i class="fas fa-exclamation-triangle"></i><p>Video yuklashda xatolik yuz berdi</p></div>';
        });
}

function closeModal() {
    const modal = document.getElementById('videoModal');
    modal.style.display = 'none';
    document.body.style.overflow = 'auto';
    const videoPlayer = document.getElementById('videoPlayer');
    videoPlayer.innerHTML = '';
}

function downloadVideo(videoId) {
    if (!videoId && currentVideoId) {
        videoId = currentVideoId;
    }
    
    if (!videoId) {
        alert('Video topilmadi');
        return;
    }
    
    const downloadBtn = document.getElementById('downloadBtn');
    if (downloadBtn) {
        const originalText = downloadBtn.innerHTML;
        downloadBtn.innerHTML = '<i class="fas fa-spinner fa-spin"></i> Yuklanmoqda...';
        downloadBtn.disabled = true;
    }
    
    // Video fayl yoki URL ni yuklab olish
    fetch(`/download/${videoId}/`)
        .then(response => {
            // Agar fayl bo'lsa, FileResponse qaytaradi
            if (response.headers.get('content-type')?.includes('video')) {
                return response.blob().then(blob => {
                    const url = window.URL.createObjectURL(blob);
                    const link = document.createElement('a');
                    link.href = url;
                    link.download = response.headers.get('content-disposition')?.split('filename=')[1] || 'video.mp4';
                    document.body.appendChild(link);
                    link.click();
                    document.body.removeChild(link);
                    window.URL.revokeObjectURL(url);
                    
                    if (downloadBtn) {
                        downloadBtn.innerHTML = '<i class="fas fa-check"></i> Yuklab olindi!';
                        setTimeout(() => {
                            downloadBtn.innerHTML = originalText;
                            downloadBtn.disabled = false;
                        }, 2000);
                    }
                });
            } else {
                // JSON response (URL uchun)
                return response.json().then(data => {
                    if (data.success) {
                        if (data.url) {
                            window.open(data.url, '_blank');
                            if (downloadBtn) {
                                downloadBtn.innerHTML = '<i class="fas fa-check"></i> Ochildi!';
                                setTimeout(() => {
                                    downloadBtn.innerHTML = originalText;
                                    downloadBtn.disabled = false;
                                }, 2000);
                            }
                        }
                    } else {
                        alert('Xatolik: ' + data.message);
                        if (downloadBtn) {
                            downloadBtn.innerHTML = originalText;
                            downloadBtn.disabled = false;
                        }
                    }
                });
            }
        })
        .catch(error => {
            console.error('Error:', error);
            alert('Yuklab olishda xatolik yuz berdi');
            if (downloadBtn) {
                downloadBtn.innerHTML = originalText;
                downloadBtn.disabled = false;
            }
        });
}

// Close modal when clicking outside
window.onclick = function(event) {
    const modal = document.getElementById('videoModal');
    if (event.target == modal) {
        closeModal();
    }
}

// Close modal with ESC key
document.addEventListener('keydown', function(event) {
    if (event.key === 'Escape') {
        closeModal();
    }
});

// Search input focus animation
const searchInput = document.getElementById('searchInput');
if (searchInput) {
    searchInput.addEventListener('focus', function() {
        this.parentElement.style.transform = 'scale(1.02)';
    });
    
    searchInput.addEventListener('blur', function() {
        this.parentElement.style.transform = 'scale(1)';
    });
}

// Add parallax effect to hero section
window.addEventListener('scroll', () => {
    const scrolled = window.pageYOffset;
    const heroSection = document.querySelector('.hero-section');
    if (heroSection) {
        heroSection.style.transform = `translateY(${scrolled * 0.5}px)`;
    }
    
    // Parallax for floating circles
    const circles = document.querySelectorAll('.floating-circle');
    circles.forEach((circle, index) => {
        const speed = (index + 1) * 0.1;
        circle.style.transform = `translateY(${scrolled * speed}px)`;
    });
});

// Add active class to nav links based on scroll position
const sections = document.querySelectorAll('section[id]');
window.addEventListener('scroll', () => {
    let current = '';
    sections.forEach(section => {
        const sectionTop = section.offsetTop;
        const sectionHeight = section.clientHeight;
        if (window.pageYOffset >= sectionTop - 200) {
            current = section.getAttribute('id');
        }
    });

    navLinks.forEach(link => {
        link.classList.remove('active');
        if (link.getAttribute('href') === `#${current}`) {
            link.classList.add('active');
        }
    });
});
