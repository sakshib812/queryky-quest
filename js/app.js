/**
 * Lavira - Complete AngularJS 1.8 Application
 * Single Page Application Architecture
 * Payments · Travel · Gifting for Retailers & Partners
 */

(function () {
  'use strict';

  var app = angular.module('paisaraApp', ['ngRoute']);

  // Route Configuration
  app.config(['$routeProvider', '$locationProvider', function ($routeProvider, $locationProvider) {
    $locationProvider.hashPrefix('');

    $routeProvider
      .when('/', {
        templateUrl: 'views/home.html',
        controller: 'HomeController'
      })
      .when('/travel', {
        templateUrl: 'views/travel.html',
        controller: 'TravelController'
      })
      .when('/travel/:slug', {
        redirectTo: function () {
          return '/travel';
        }
      })
      .when('/gift-cards', {
        templateUrl: 'views/gift-cards.html',
        controller: 'GiftCardsController'
      })
      .when('/gift-cards/:slug', {
        templateUrl: 'views/gift-card-detail.html',
        controller: 'GiftCardDetailController'
      })
      .when('/contact', {
        templateUrl: 'views/contact.html',
        controller: 'ContactPageController'
      })
      .when('/privacy-policy', {
        templateUrl: 'views/privacy-policy.html',
        controller: 'PolicyController'
      })
      .when('/terms-and-conditions', {
        templateUrl: 'views/terms-and-conditions.html',
        controller: 'PolicyController'
      })
      .when('/refund-policy', {
        templateUrl: 'views/refund-policy.html',
        controller: 'PolicyController'
      })
      .otherwise({
        redirectTo: '/'
      });
  }]);

  // Root Controller (Global navigation, scroll helpers, & Shared Reusable Popup Modal)
  app.controller('RootController', ['$scope', '$rootScope', '$location', '$window', '$timeout', '$sce', function ($scope, $rootScope, $location, $window, $timeout, $sce) {
    $scope.isScrolled = false;
    $scope.showBackToTop = false;

    // Scroll listener for sticky header and back to top
    angular.element($window).on('scroll', function () {
      $scope.$apply(function () {
        var scrollY = $window.pageYOffset || document.documentElement.scrollTop;
        $scope.isScrolled = scrollY > 20;
        $scope.showBackToTop = scrollY > 400;
      });
    });

    // Helper: Scroll to top
    $scope.scrollToTop = function () {
      $window.scrollTo({ top: 0, behavior: 'smooth' });
    };

    // Helper: Scroll to anchor with offset
    $scope.scrollToAnchor = function (targetId, $event) {
      if ($event) {
        $event.preventDefault();
      }

      var currentPath = $location.path();
      if (currentPath !== '/') {
        $location.path('/');
        $timeout(function () {
          performScroll(targetId);
        }, 150);
      } else {
        performScroll(targetId);
      }
    };

    function performScroll(targetId) {
      if (targetId === 'hero') {
        var el = document.getElementById('hero');
        if (el) {
          el.scrollIntoView({ behavior: 'smooth', block: 'start' });
        }
        return;
      }
      if (targetId === 'contact' || targetId === 'hero-contact-card') {
        var el = document.getElementById('contact') || document.getElementById('hero-contact-card');
        if (el) {
          var headerOffset = 64;
          var elementPosition = el.getBoundingClientRect().top + ($window.pageYOffset || 0);
          var offsetPosition = elementPosition - headerOffset;
          $window.scrollTo({
            top: offsetPosition,
            behavior: 'smooth'
          });
          var card = document.getElementById('hero-contact-card') || el.querySelector('.hero-contact-card') || el;
          if (card) {
            card.classList.remove('form-glow-pulse', 'glow-pulse');
            void card.offsetWidth;
            card.classList.add('glow-pulse');
            var input = card.querySelector('input:not([type=hidden])');
            if (input) {
              $timeout(function () { input.focus(); }, 400);
            }
          }
        }
        return;
      }
      var el = document.getElementById(targetId);
      if (el) {
        var allReveal = document.querySelectorAll('.reveal-on-scroll');
        var targetTop = el.getBoundingClientRect().top + ($window.scrollY || 0);
        for (var i = 0; i < allReveal.length; i++) {
          var rTop = allReveal[i].getBoundingClientRect().top + ($window.scrollY || 0);
          if (rTop <= targetTop + 500) {
            allReveal[i].classList.add('is-revealed');
          }
        }
        el.scrollIntoView({ behavior: 'smooth', block: 'start' });
      } else if (targetId && (targetId.indexOf('service') !== -1 || targetId === 'services')) {
        var servicesEl = document.getElementById('services');
        if (servicesEl) {
          servicesEl.scrollIntoView({ behavior: 'smooth', block: 'start' });
        }
      }
    }

    // =========================================================================
    // SHARED REUSABLE POPUP MODAL (Travel & Gift Card Variants)
    // FLIP Expand Animation from Card / Fallback Fade, 400px compact width
    // =========================================================================
    $scope.isModalOpen = false;
    $scope.modalVariant = 'travel'; // 'travel' or 'gift_card'
    $scope.modalData = {};
    $scope.lastFocusedElement = null;
    var activeSourceRect = null;

    $scope.modalForm = {
      firstName: '',
      lastName: '',
      mobile: '',
      email: '',
      city: '',
      travelMonth: '',
      travellers: 2,
      quantity: 1,
      message: '',
      consent: false,
      honeypot: ''
    };

    $scope.modalErrors = {};
    $scope.modalState = {
      isSubmitting: false,
      isSuccess: false,
      reference: '',
      errorMessage: ''
    };

    function resetModalForm() {
      $scope.modalForm = {
        firstName: '',
        lastName: '',
        mobile: '',
        email: '',
        city: '',
        travelMonth: '',
        travellers: 2,
        quantity: 1,
        message: '',
        consent: false,
        honeypot: ''
      };
      $scope.showModalNote = false;
      $scope.modalErrors = {};
      $scope.modalState = {
        isSubmitting: false,
        isSuccess: false,
        reference: '',
        errorMessage: ''
      };
    }

    $scope.toggleModalNote = function ($event) {
      if ($event) $event.preventDefault();
      $scope.showModalNote = !$scope.showModalNote;
    };

    function runFlipOpen(sourceEl) {
      if (!sourceEl || typeof sourceEl.getBoundingClientRect !== 'function') {
        activeSourceRect = null;
        return;
      }
      var isReduced = $window.matchMedia && $window.matchMedia('(prefers-reduced-motion: reduce)').matches;
      if (isReduced) {
        activeSourceRect = null;
        return;
      }
      activeSourceRect = sourceEl.getBoundingClientRect();
      $timeout(function () {
        var dialog = document.querySelector('.shared-modal-dialog');
        var backdrop = document.querySelector('.shared-modal-backdrop');
        if (!dialog || !activeSourceRect) return;

        var dRect = dialog.getBoundingClientRect();
        var deltaX = (activeSourceRect.left + activeSourceRect.width / 2) - (dRect.left + dRect.width / 2);
        var deltaY = (activeSourceRect.top + activeSourceRect.height / 2) - (dRect.top + dRect.height / 2);
        var scaleX = Math.max(0.18, Math.min(1.0, activeSourceRect.width / dRect.width));
        var scaleY = Math.max(0.18, Math.min(1.0, activeSourceRect.height / dRect.height));

        dialog.style.transition = 'none';
        dialog.style.transformOrigin = 'center center';
        dialog.style.transform = 'translate(' + deltaX + 'px, ' + deltaY + 'px) scale(' + scaleX + ', ' + scaleY + ')';
        dialog.style.opacity = '0.35';
        if (backdrop) backdrop.style.opacity = '0';

        // Force reflow
        void dialog.offsetHeight;

        dialog.style.transition = 'transform 320ms cubic-bezier(0.2, 0.8, 0.2, 1), opacity 320ms ease';
        if (backdrop) backdrop.style.transition = 'opacity 320ms ease';

        dialog.style.transform = 'translate(0, 0) scale(1)';
        dialog.style.opacity = '1';
        if (backdrop) backdrop.style.opacity = '1';
      }, 10);
    }

    // Open Travel Modal
    $scope.openTravelModal = function (pkg, $event) {
      var sourceEl = null;
      if ($event) {
        sourceEl = $event.currentTarget || $event.target;
        $scope.lastFocusedElement = sourceEl;
      }
      resetModalForm();
      $scope.modalVariant = 'travel';
      $scope.modalData = {
        id: pkg ? pkg.id : 'other',
        title: pkg ? pkg.title : 'Other destination',
        destination: pkg ? pkg.destination : '',
        duration: pkg ? pkg.duration : '',
        alt: pkg ? (pkg.alt || pkg.title) : 'Holiday package',
        image: pkg ? pkg.image : null,
        isPlaceholder: pkg ? pkg.isPlaceholder : false
      };
      $scope.isModalOpen = true;
      runFlipOpen(sourceEl);

      $timeout(function () {
        var input = document.getElementById('m-fname');
        if (input) input.focus();
      }, 100);
    };

    // Open Gift Card Modal
    $scope.openGiftCardModal = function (card, amount, $event) {
      var sourceEl = null;
      if ($event) {
        sourceEl = $event.currentTarget || $event.target;
        $scope.lastFocusedElement = sourceEl;
      }
      resetModalForm();
      $scope.modalVariant = 'gift_card';
      $scope.modalData = {
        id: card ? card.id : 'other',
        slug: card ? card.slug : 'other',
        name: card ? card.name : 'Other brand',
        category: card ? card.category : 'General',
        image: card ? card.image : null,
        isPlaceholder: card ? card.isPlaceholder : false,
        amount: amount || (card && card.amounts ? card.amounts[0] : 2000)
      };
      $scope.isModalOpen = true;
      runFlipOpen(sourceEl);

      $timeout(function () {
        var input = document.getElementById('m-fname');
        if (input) input.focus();
      }, 100);
    };

    // Global Event Listeners to trigger modal from child controllers
    $rootScope.$on('openTravelModal', function (evt, pkg, originalEvent) {
      $scope.openTravelModal(pkg, originalEvent);
    });

    $rootScope.$on('openGiftCardModal', function (evt, card, amount, originalEvent) {
      $scope.openGiftCardModal(card, amount, originalEvent);
    });

    // Close Modal & Return Focus with Reverse FLIP Animation
    $scope.closeModal = function () {
      var isReduced = $window.matchMedia && $window.matchMedia('(prefers-reduced-motion: reduce)').matches;
      var dialog = document.querySelector('.shared-modal-dialog');
      var backdrop = document.querySelector('.shared-modal-backdrop');

      function finishClose() {
        $scope.isModalOpen = false;
        activeSourceRect = null;
        if ($scope.lastFocusedElement && typeof $scope.lastFocusedElement.focus === 'function') {
          $timeout(function () {
            $scope.lastFocusedElement.focus();
          }, 50);
        }
      }

      if (!isReduced && activeSourceRect && dialog) {
        var dRect = dialog.getBoundingClientRect();
        var deltaX = (activeSourceRect.left + activeSourceRect.width / 2) - (dRect.left + dRect.width / 2);
        var deltaY = (activeSourceRect.top + activeSourceRect.height / 2) - (dRect.top + dRect.height / 2);
        var scaleX = Math.max(0.18, Math.min(1.0, activeSourceRect.width / dRect.width));
        var scaleY = Math.max(0.18, Math.min(1.0, activeSourceRect.height / dRect.height));

        dialog.style.transition = 'transform 240ms cubic-bezier(0.2, 0.8, 0.2, 1), opacity 240ms ease';
        if (backdrop) backdrop.style.transition = 'opacity 240ms ease';

        dialog.style.transform = 'translate(' + deltaX + 'px, ' + deltaY + 'px) scale(' + scaleX + ', ' + scaleY + ')';
        dialog.style.opacity = '0';
        if (backdrop) backdrop.style.opacity = '0';

        $timeout(function () {
          $scope.$apply(function () {
            finishClose();
          });
        }, 240);
      } else {
        finishClose();
      }
    };

    // Close modal automatically on route change
    $rootScope.$on('$routeChangeStart', function () {
      $scope.closeModal();
    });

    $scope.handleBackdropClick = function ($event) {
      if ($event.target === $event.currentTarget) {
        $scope.closeModal();
      }
    };

    // Esc Key listener
    angular.element($window).on('keydown', function (e) {
      if (e.key === 'Escape' && $scope.isModalOpen) {
        $scope.$apply(function () {
          $scope.closeModal();
        });
      }
    });

    // Steppers
    $scope.incrementTravellers = function () {
      if ($scope.modalForm.travellers < 20) $scope.modalForm.travellers++;
    };
    $scope.decrementTravellers = function () {
      if ($scope.modalForm.travellers > 1) $scope.modalForm.travellers--;
    };
    $scope.incrementQuantity = function () {
      if ($scope.modalForm.quantity < 1000) $scope.modalForm.quantity++;
    };
    $scope.decrementQuantity = function () {
      if ($scope.modalForm.quantity > 1) $scope.modalForm.quantity--;
    };

    // Submit Popup Modal Form
    $scope.submitModal = function ($event) {
      if ($event) $event.preventDefault();
      if ($scope.modalState.isSubmitting) return;

      $scope.modalErrors = {};
      var errors = {};

      // Name validation
      if (!String($scope.modalForm.firstName).trim()) {
        errors.firstName = 'First name is required.';
      } else if (!/^[A-Za-z\s]{2,40}$/.test(String($scope.modalForm.firstName).trim())) {
        errors.firstName = 'Letters only, min 2 characters.';
      }

      if (!String($scope.modalForm.lastName).trim()) {
        errors.lastName = 'Last name is required.';
      } else if (!/^[A-Za-z\s]{2,40}$/.test(String($scope.modalForm.lastName).trim())) {
        errors.lastName = 'Letters only, min 2 characters.';
      }

      // Mobile validation
      var cleanMob = String($scope.modalForm.mobile || '').replace(/[\s\-\(\)\.]/g, '').replace(/^(\+91|91|0)/, '');
      if (!cleanMob) {
        errors.mobile = 'Mobile number is required.';
      } else if (!/^[6-9]\d{9}$/.test(cleanMob)) {
        errors.mobile = 'Enter a valid 10-digit Indian mobile number.';
      }

      // Email validation
      if (!String($scope.modalForm.email).trim()) {
        errors.email = 'Email address is required.';
      } else if (!/^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(String($scope.modalForm.email).trim())) {
        errors.email = 'Enter a valid email address.';
      }

      // Consent validation
      if (!$scope.modalForm.consent) {
        errors.consent = 'Consent is required to be contacted.';
      }

      if (Object.keys(errors).length > 0) {
        $scope.modalErrors = errors;
        return;
      }

      $scope.modalState.isSubmitting = true;
      $scope.modalState.errorMessage = '';

      var payload = {
        type: $scope.modalVariant === 'travel' ? 'travel' : 'gift_card',
        sourcePage: $location.path() || '/',
        firstName: String($scope.modalForm.firstName).trim(),
        lastName: String($scope.modalForm.lastName).trim(),
        mobile: cleanMob,
        email: String($scope.modalForm.email).trim(),
        message: String($scope.modalForm.message || '').trim(),
        consent: true,
        honeypot: $scope.modalForm.honeypot || ''
      };

      if ($scope.modalVariant === 'travel') {
        payload.packageId = $scope.modalData.id || '';
        payload.packageTitle = $scope.modalData.title || '';
        payload.destination = $scope.modalData.destination || '';
        payload.city = String($scope.modalForm.city || '').trim();
        payload.travelDate = String($scope.modalForm.travelMonth || '').trim();
        payload.adults = Number($scope.modalForm.travellers || 2);
        payload.interestedIn = 'Travel packages';
      } else {
        payload.giftCardId = $scope.modalData.id || '';
        payload.giftCardName = $scope.modalData.name || '';
        payload.category = $scope.modalData.category || '';
        payload.amount = Number($scope.modalData.amount || 1000);
        payload.quantity = Number($scope.modalForm.quantity || 1);
        payload.interestedIn = 'Gift cards';
      }

      if ($window.submitEnquiry) {
        $window.submitEnquiry(payload).then(function (res) {
          $scope.$apply(function () {
            $scope.modalState.isSubmitting = false;
            $scope.modalState.isSuccess = true;
            $scope.modalState.reference = res.reference || 'ENQ-2026-0001';
          });
        }).catch(function (err) {
          $scope.$apply(function () {
            $scope.modalState.isSubmitting = false;
            $scope.modalState.errorMessage = err.message || 'Error submitting enquiry. Please try again.';
          });
        });
      } else {
        $scope.modalState.isSubmitting = false;
        $scope.modalState.isSuccess = true;
        $scope.modalState.reference = 'ENQ-2026-0001';
      }
    };

  }]);

  // Policy Pages Controller
  app.controller('PolicyController', ['$scope', '$window', function ($scope, $window) {
    $window.scrollTo(0, 0);
  }]);

  // Header Controller (Floating Pill Navbar, Dropdowns & Mobile Menu)
  app.controller('HeaderController', ['$scope', '$location', '$window', '$timeout', function ($scope, $location, $window, $timeout) {
    $scope.isTravelDropdownOpen = false;
    $scope.isRolesDropdownOpen = false;
    $scope.isMoreDropdownOpen = false;
    $scope.isMobileMenuOpen = false;
    $scope.activeSection = 'hero';

    $scope.isActive = function (path, section) {
      var curPath = $location.path();
      if (section) {
        return curPath === '/' && $scope.activeSection === section;
      }
      if (path === '/') {
        return curPath === '/' && ($scope.activeSection === 'hero' || !$scope.activeSection);
      }
      return curPath.indexOf(path) === 0;
    };

    angular.element($window).on('scroll', function () {
      if ($location.path() !== '/') return;
      var scrollPos = ($window.scrollY || document.documentElement.scrollTop || 0) + 160;
      var sections = ['faq', 'roles', 'why-partner', 'brands', 'services', 'hero'];
      for (var i = 0; i < sections.length; i++) {
        var secEl = document.getElementById(sections[i]);
        if (secEl && secEl.offsetTop <= scrollPos) {
          if ($scope.activeSection !== sections[i]) {
            $scope.$apply(function () {
              $scope.activeSection = sections[i];
            });
          }
          break;
        }
      }
    });

    $scope.toggleRolesDropdown = function ($event) {
      if ($event) $event.stopPropagation();
      $scope.isRolesDropdownOpen = !$scope.isRolesDropdownOpen;
      $scope.isMoreDropdownOpen = false;
    };

    $scope.closeAllDropdowns = function () {
      $scope.isRolesDropdownOpen = false;
      $scope.isMoreDropdownOpen = false;
    };

    $scope.toggleMobileMenu = function () {
      $scope.isMobileMenuOpen = !$scope.isMobileMenuOpen;
      $scope.closeAllDropdowns();
    };

    $scope.closeMobileMenu = function () {
      $scope.isMobileMenuOpen = false;
      $scope.closeAllDropdowns();
    };

    // Close on outside click or Esc
    angular.element($window).on('click', function () {
      if ($scope.isRolesDropdownOpen || $scope.isMoreDropdownOpen) {
        $scope.$apply(function () {
          $scope.closeAllDropdowns();
        });
      }
    });

    angular.element($window).on('keydown', function (e) {
      if (e.key === 'Escape') {
        $scope.$apply(function () {
          $scope.closeAllDropdowns();
          $scope.isMobileMenuOpen = false;
        });
      }
    });

    $scope.navigateToRole = function (roleId, $event) {
      if ($event) {
        $event.preventDefault();
        $event.stopPropagation();
      }
      $scope.closeAllDropdowns();
      $scope.closeMobileMenu();

      var currentPath = $location.path();
      if (currentPath !== '/') {
        $location.path('/');
        $timeout(function () {
          performRoleScroll(roleId);
        }, 150);
      } else {
        performRoleScroll(roleId);
      }
    };

    function performRoleScroll(roleId) {
      var rolesEl = document.getElementById('roles');
      if (rolesEl) {
        rolesEl.scrollIntoView({ behavior: 'smooth', block: 'start' });
        $rootScope.$broadcast('switchRoleTab', roleId);
      }
    }
  }]);

  // Home Controller
  app.controller('HomeController', ['$scope', '$rootScope', '$location', '$window', '$timeout', '$sce', function ($scope, $rootScope, $location, $window, $timeout, $sce) {
    // 4 Featured packages: first package of Dubai, Thailand, Bali and Kashmir
    var destinations = ($window.LaviraData && $window.LaviraData.travelDestinations) || [];
    var teaserList = [];
    if (destinations.length > 0) {
      // Pick first package from Dubai (0), Thailand (1), Bali (2), Kashmir (3)
      for (var d = 0; d < Math.min(4, destinations.length); d++) {
        if (destinations[d].packages && destinations[d].packages.length > 0) {
          teaserList.push(destinations[d].packages[0]);
        }
      }
    } else {
      teaserList = ($window.LaviraData && $window.LaviraData.travelPackages || []).slice(0, 4);
    }

    $scope.teaserPackages = teaserList.map(function (pkg) {
      var copy = angular.copy(pkg);
      if ($window.LaviraData && $window.LaviraData.illustrations && pkg.imageKey) {
        copy.trustedSvg = $sce.trustAsHtml($window.LaviraData.illustrations.getSvg(pkg.imageKey, pkg.accent || '#6D4FC9'));
      }
      return copy;
    });

    // 4 Featured gift cards: Amazon, Flipkart, Zomato, Starbucks
    var allCards = ($window.LaviraData && $window.LaviraData.giftCards) || [];
    var targetSlugs = ['amazon', 'flipkart', 'zomato', 'starbucks'];
    $scope.teaserGiftCards = targetSlugs.map(function (slug) {
      return allCards.find(function (c) { return c.slug === slug; });
    }).filter(Boolean);

    if ($scope.teaserGiftCards.length === 0) {
      $scope.teaserGiftCards = allCards.slice(0, 4);
    }

    
    // Top Mobile Brands with SVGs and details for horizontal scrolling
    var rawBrands = [
      {
        id: 'apple',
        name: 'Apple',
        badge: 'Premium Flagship',
        tagline: 'iPhone 16 Pro · 15 · SE Ecosystem',
        popularModels: ['iPhone 16 Pro', 'iPhone 15', 'iPhone 14'],
        perk: 'Instant Recharges & Apple Store Cards',
        bgGradient: 'linear-gradient(135deg, #1c1c1e 0%, #000000 100%)',
        textColor: '#ffffff',
        svg: '<svg width="24" height="24" viewBox="0 0 24 24" fill="currentColor"><path d="M18.71 19.5c-.83 1.24-1.71 2.45-3.05 2.47-1.34.03-1.77-.79-3.29-.79-1.53 0-2 .77-3.27.82-1.31.05-2.3-1.32-3.14-2.53C4.25 17 2.94 12.45 4.7 9.39c.87-1.52 2.43-2.48 4.12-2.51 1.28-.02 2.5.87 3.29.87.78 0 2.26-1.07 3.81-.91.65.03 2.47.26 3.64 1.98-.09.06-2.17 1.28-2.15 3.81.03 3.02 2.65 4.03 2.68 4.04-.03.07-.42 1.44-1.38 2.83M15.97 6.37c.62-.75 1.04-1.8 0.92-2.85-.9.04-2 .6-2.65 1.34-.56.63-.99 1.68-.86 2.69 1.01.08 2.02-.51 2.59-1.18z"/></svg>'
      },
      {
        id: 'samsung',
        name: 'Samsung',
        badge: 'Global #1',
        tagline: 'Galaxy S25 Ultra · Z Fold6 · A-Series',
        popularModels: ['Galaxy S24 Ultra', 'Z Flip6', 'Galaxy A55'],
        perk: 'Galaxy AI Support & High Demand Plans',
        bgGradient: 'linear-gradient(135deg, #0c2340 0%, #1428a0 100%)',
        textColor: '#ffffff',
        svg: '<svg width="26" height="26" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"><path d="M7 4h10a2 2 0 0 1 2 2v12a2 2 0 0 1-2 2H7a2 2 0 0 1-2-2V6a2 2 0 0 1 2-2z"/><circle cx="12" cy="17" r="1" fill="currentColor"/><line x1="10" y1="8" x2="14" y2="8"/></svg>'
      },
      {
        id: 'oneplus',
        name: 'OnePlus',
        badge: 'Fast & Smooth',
        tagline: 'OnePlus 12 · 12R · Nord 4 5G',
        popularModels: ['OnePlus 12', 'Nord CE4', 'OnePlus Open'],
        perk: '100W SuperVOOC & 5G Data Add-ons',
        bgGradient: 'linear-gradient(135deg, #b80512 0%, #eb0028 100%)',
        textColor: '#ffffff',
        svg: '<svg width="24" height="24" viewBox="0 0 24 24" fill="currentColor"><path d="M2 3h20v18H2V3zm18 16V5H4v14h16zM8 7h2v10H8V7zm4 4h4v2h-4v-2zm1-3h2v8h-2V8z"/></svg>'
      },
      {
        id: 'xiaomi',
        name: 'Xiaomi',
        badge: 'Best Seller',
        tagline: 'Xiaomi 14 · Redmi Note 13 Pro+ · HyperOS',
        popularModels: ['Xiaomi 14', 'Redmi Note 13', 'Redmi 13 5G'],
        perk: 'Leica Optics & Maximum Counter Volume',
        bgGradient: 'linear-gradient(135deg, #e65100 0%, #ff6900 100%)',
        textColor: '#ffffff',
        svg: '<svg width="24" height="24" viewBox="0 0 24 24" fill="currentColor"><rect x="3" y="3" width="18" height="18" rx="5" fill="none" stroke="currentColor" stroke-width="2"/><text x="12" y="15.5" font-family="system-ui, sans-serif" font-size="10" font-weight="900" text-anchor="middle" fill="currentColor">mi</text></svg>'
      },
      {
        id: 'google-pixel',
        name: 'Google Pixel',
        badge: 'Pure Google AI',
        tagline: 'Pixel 9 Pro · 8a · Tensor G4 AI',
        popularModels: ['Pixel 9 Pro XL', 'Pixel 9', 'Pixel 8a'],
        perk: 'Gemini Assistant & Studio Pro Photography',
        bgGradient: 'linear-gradient(135deg, #1a73e8 0%, #4285f4 100%)',
        textColor: '#ffffff',
        svg: '<svg width="24" height="24" viewBox="0 0 24 24"><path fill="#ffffff" d="M12 2a10 10 0 1 0 10 10A10 10 0 0 0 12 2zm4.8 11.2h-4.8v-2.4h7.1a7.4 7.4 0 0 1-7.1 6 7.2 7.2 0 1 1 5.1-12.3l-1.7 1.7A4.8 4.8 0 1 0 12 16.8a4.8 4.8 0 0 0 4.8-3.6z"/></svg>'
      },
      {
        id: 'vivo',
        name: 'Vivo',
        badge: 'ZEISS Optics',
        tagline: 'Vivo X100 Pro · V40 5G · T3 Ultra',
        popularModels: ['Vivo X100', 'V40 Pro', 'T3x 5G'],
        perk: 'Studio Portraits & Ultra-Long Battery Life',
        bgGradient: 'linear-gradient(135deg, #0d47a1 0%, #2979ff 100%)',
        textColor: '#ffffff',
        svg: '<svg width="26" height="26" viewBox="0 0 24 24" fill="currentColor"><text x="12" y="16" font-family="system-ui, sans-serif" font-size="11" font-weight="900" font-style="italic" text-anchor="middle">vivo</text></svg>'
      },
      {
        id: 'oppo',
        name: 'Oppo',
        badge: 'Portrait Expert',
        tagline: 'Find X7 Ultra · Reno 12 Pro 5G · ColorOS',
        popularModels: ['Reno 12 Pro', 'Find N3 Flip', 'F27 Pro+'],
        perk: 'AI Portrait Eraser & Rapid Flash Charge',
        bgGradient: 'linear-gradient(135deg, #004d40 0%, #00897b 100%)',
        textColor: '#ffffff',
        svg: '<svg width="26" height="26" viewBox="0 0 24 24" fill="currentColor"><text x="12" y="16" font-family="system-ui, sans-serif" font-size="11" font-weight="900" text-anchor="middle">oppo</text></svg>'
      },
      {
        id: 'realme',
        name: 'Realme',
        badge: 'Youth Flagship',
        tagline: 'Realme GT 6 · 13 Pro+ · Narzo 70 Turbo',
        popularModels: ['GT 6 5G', '13 Pro+ 5G', 'Narzo 70'],
        perk: 'Snapdragon 8s Gen 3 & Sony LYT Sensor',
        bgGradient: 'linear-gradient(135deg, #d84315 0%, #ff8f00 100%)',
        textColor: '#ffffff',
        svg: '<svg width="24" height="24" viewBox="0 0 24 24" fill="currentColor"><circle cx="12" cy="12" r="9" fill="none" stroke="currentColor" stroke-width="2"/><text x="12" y="16.5" font-family="system-ui, sans-serif" font-size="13" font-weight="900" text-anchor="middle">r</text></svg>'
      },
      {
        id: 'motorola',
        name: 'Motorola',
        badge: 'Clean Android',
        tagline: 'Edge 50 Ultra · Razr 50 Ultra · Moto G85',
        popularModels: ['Razr 50 Ultra', 'Edge 50 Pro', 'G85 5G'],
        perk: 'Pantone Curated Colors & Moto AI Suite',
        bgGradient: 'linear-gradient(135deg, #002244 0%, #004080 100%)',
        textColor: '#ffffff',
        svg: '<svg width="24" height="24" viewBox="0 0 24 24" fill="currentColor"><circle cx="12" cy="12" r="9" fill="none" stroke="currentColor" stroke-width="2"/><path d="M7 15l2.5-6L12 13l2.5-4L17 15"/></svg>'
      },
      {
        id: 'nothing',
        name: 'Nothing',
        badge: 'Design Icon',
        tagline: 'Phone (2) · Phone (2a) Plus · CMF Phone 1',
        popularModels: ['Phone 2a Plus', 'Phone 2', 'CMF Phone 1'],
        perk: 'Glyph Matrix Interface & Minimalist UI',
        bgGradient: 'linear-gradient(135deg, #18181b 0%, #27272a 100%)',
        textColor: '#ffffff',
        svg: '<svg width="24" height="24" viewBox="0 0 24 24" fill="currentColor"><circle cx="8" cy="8" r="2"/><circle cx="16" cy="8" r="2"/><circle cx="12" cy="12" r="2"/><circle cx="8" cy="16" r="2"/><circle cx="16" cy="16" r="2"/></svg>'
      },
      {
        id: 'iqoo',
        name: 'iQOO',
        badge: 'Gaming Power',
        tagline: 'iQOO 12 5G · Neo 9 Pro · Z9s Pro',
        popularModels: ['iQOO 12 5G', 'Neo 9 Pro', 'Z9s 5G'],
        perk: 'Supercomputing Q1 Chip & 144FPS Gaming',
        bgGradient: 'linear-gradient(135deg, #bf360c 0%, #e65100 100%)',
        textColor: '#ffffff',
        svg: '<svg width="26" height="26" viewBox="0 0 24 24" fill="currentColor"><text x="12" y="16" font-family="system-ui, sans-serif" font-size="10" font-weight="900" font-style="italic" text-anchor="middle">iQOO</text></svg>'
      },
      {
        id: 'poco',
        name: 'POCO',
        badge: 'Disruptive Speed',
        tagline: 'POCO F6 Pro · X6 Pro 5G · M6 Plus',
        popularModels: ['POCO F6 5G', 'X6 Pro', 'M6 Pro 5G'],
        perk: 'WildBoost 3.0 & Flagship Chip Performance',
        bgGradient: 'linear-gradient(135deg, #e5a800 0%, #ffcc00 100%)',
        textColor: '#1a1a1a',
        svg: '<svg width="26" height="26" viewBox="0 0 24 24" fill="currentColor"><text x="12" y="16" font-family="system-ui, sans-serif" font-size="10" font-weight="900" text-anchor="middle">POCO</text></svg>'
      }
    ];

    $scope.mobileBrands = rawBrands.map(function (b) {
      var copy = angular.copy(b);
      copy.trustedSvg = $sce.trustAsHtml(b.svg);
      return copy;
    });

    $scope.scrollBrandsLeft = function () {
      var el = document.getElementById('brands-scroll-track');
      if (el) {
        el.scrollBy({ left: -320, behavior: 'smooth' });
      }
    };

    $scope.scrollBrandsRight = function () {
      var el = document.getElementById('brands-scroll-track');
      if (el) {
        el.scrollBy({ left: 320, behavior: 'smooth' });
      }
    };

    $scope.openEnquiryModal = function (pkg, $event) {
      $rootScope.$broadcast('openTravelModal', pkg, $event);
    };

    // FAQ items populated for home page
    var siteContent = $window.SITE_CONTENT || $window.LaviraSiteContent || {};
    $scope.faqItems = (siteContent.faq && siteContent.faq.items) || [];
    $scope.openIndex = -1;
    $scope.isOpen = function (idx) {
      return $scope.openIndex === idx;
    };
    $scope.toggleFaq = function (idx) {
      $scope.openIndex = ($scope.openIndex === idx ? -1 : idx);
    };

    // Initialize scroll-reveal on home page
    angular.element(document).ready(function () {
      var revealEls = document.querySelectorAll('.reveal-on-scroll');
      if ('IntersectionObserver' in $window && revealEls.length > 0) {
        document.documentElement.classList.add('js-has-observer');
        var observer = new IntersectionObserver(function (entries, obs) {
          entries.forEach(function (entry) {
            if (entry.isIntersecting) {
              entry.target.classList.add('is-revealed');
              obs.unobserve(entry.target);
            }
          });
        }, { rootMargin: '0px 0px -8% 0px', threshold: 0.05 });

        revealEls.forEach(function (el) {
          observer.observe(el);
          $timeout(function () {
            el.classList.add('is-revealed');
          }, 1500);
        });
      }
    });
  }]);

  // Faq Controller
  app.controller('FaqController', ['$scope', '$window', function ($scope, $window) {
    var siteContent = $window.SITE_CONTENT || $window.LaviraSiteContent || {};
    $scope.faq = siteContent.faq || {};
    $scope.openIndex = -1;
    $scope.isOpen = function (idx) {
      return $scope.openIndex === idx;
    };
    $scope.toggleFaq = function (idx) {
      $scope.openIndex = ($scope.openIndex === idx ? -1 : idx);
    };
  }]);

  // Hero & Contact Form Controller
  app.controller('HeroContactController', ['$scope', '$rootScope', '$location', '$window', '$timeout', function ($scope, $rootScope, $location, $window, $timeout) {
    var initTimestamp = Date.now();

    $scope.packagesList = ($window.LaviraData && $window.LaviraData.travelPackages) || [];
    $scope.giftCardsList = ($window.LaviraData && $window.LaviraData.giftCards) || [];

    $scope.interestOptions = [
      'Payment services',
      'Become a Retailer / Agent',
      'Become a Distributor',
      'Become a Master Distributor',
      'Whitelabel partnership',
      'Insurance services',
      'Travel packages',
      'Gift cards',
      'Other'
    ];

    $scope.userTypes = [
      'Customer',
      'Travel agent / Partner',
      'Retailer',
      'Distributor',
      'Other'
    ];

    $scope.formData = {
      firstName: '',
      lastName: '',
      mobile: '',
      email: '',
      userType: 'Customer',
      businessName: '',
      city: '',
      pin: '',
      interestedIn: 'Payment services',
      message: '',
      consent: false,
      honeypot: '',

      // Travel fields
      packageTitle: $scope.packagesList.length > 0 ? $scope.packagesList[0].title : 'Dubai City & Desert',
      travelDate: '',
      adults: 2,

      // Gift card fields
      giftCardName: '',
      amount: 1000,
      quantity: 1
    };

    $scope.fieldErrors = {};
    $scope.touchedFields = {};
    $scope.focusedField = null;
    $scope.isSubmitting = false;
    $scope.isSuccess = false;
    $scope.errorMsg = '';
    $scope.leadId = '';

    function checkUrlPreselection() {
      var query = $location.search() || {};
      if (query.role) {
        if (query.role === 'retailer') $scope.formData.interestedIn = 'Become a Retailer / Agent';
        else if (query.role === 'distributor') $scope.formData.interestedIn = 'Become a Distributor';
        else if (query.role === 'master-distributor') $scope.formData.interestedIn = 'Become a Master Distributor';
        else if (query.role === 'whitelabel') $scope.formData.interestedIn = 'Whitelabel partnership';
        else $scope.formData.interestedIn = query.role;
      } else if (query.service === 'travel' || query.package) {
        $scope.formData.interestedIn = 'Travel packages';
        if (query.package) {
          var matchedPkg = $scope.packagesList.find(function (p) { return p.slug === query.package || p.id === query.package; });
          if (matchedPkg) {
            $scope.formData.packageTitle = matchedPkg.title;
          } else {
            $scope.formData.packageTitle = 'Other destination';
          }
        }
      } else if (query.service === 'gift-card' || query.card) {
        $scope.formData.interestedIn = 'Gift cards';
        if (query.card) {
          var matchedCard = $scope.giftCardsList.find(function (c) { return c.id === query.card || c.slug === query.card; });
          if (matchedCard) {
            $scope.formData.giftCardName = matchedCard.name;
          }
        }
      } else if (query.service) {
        $scope.formData.interestedIn = query.service;
      }
    }

    checkUrlPreselection();

    $rootScope.$on('selectServiceInterest', function (event, interest) {
      $scope.$applyAsync(function () {
        if (interest === 'Travel Packages' || interest === 'travel') {
          $scope.formData.interestedIn = 'Travel packages';
        } else if (interest === 'Gift Cards' || interest === 'gift-card') {
          $scope.formData.interestedIn = 'Gift cards';
        } else {
          $scope.formData.interestedIn = interest;
        }
      });
    });

    $rootScope.$on('prefillEnquiryInterest', function (event, interest) {
      $scope.$applyAsync(function () {
        $scope.formData.interestedIn = interest;
      });
    });

    $scope.onFieldFocus = function (fieldName) {
      $scope.focusedField = fieldName;
    };

    $scope.onFieldBlur = function (fieldName) {
      $scope.focusedField = null;
      $scope.touchedFields[fieldName] = true;
      if ($window.PartnerFormValidation) {
        var error = $window.PartnerFormValidation.validateField(fieldName, $scope.formData[fieldName], $scope.formData);
        if (error) {
          $scope.fieldErrors[fieldName] = error;
        } else {
          delete $scope.fieldErrors[fieldName];
        }
      }
    };

    $scope.isFieldFocused = function (fieldName) {
      return $scope.focusedField === fieldName;
    };

    $scope.incrementAdults = function () {
      if ($scope.formData.adults < 20) $scope.formData.adults++;
    };
    $scope.decrementAdults = function () {
      if ($scope.formData.adults > 1) $scope.formData.adults--;
    };

    // Submission
    $scope.submitCallback = function ($event) {
      if ($event) $event.preventDefault();
      if ($scope.isSubmitting) return;

      var allFields = ['firstName', 'lastName', 'mobile', 'email', 'consent'];
      if ($scope.formData.interestedIn === 'Travel packages') {
        allFields.push('travelDate');
      }
      for (var i = 0; i < allFields.length; i++) {
        $scope.touchedFields[allFields[i]] = true;
      }

      if ($window.PartnerFormValidation) {
        $scope.fieldErrors = $window.PartnerFormValidation.validateAll($scope.formData);
      }

      if (Object.keys($scope.fieldErrors).length > 0) {
        $scope.errorMsg = 'Please complete all required fields correctly.';
        return;
      }

      $scope.errorMsg = '';
      $scope.isSubmitting = true;

      var payload = angular.copy($scope.formData);
      payload.sourcePage = $location.path() || '/';
      payload.initTime = initTimestamp;

      $window.submitEnquiry(payload).then(function (res) {
        $scope.$apply(function () {
          $scope.isSubmitting = false;
          $scope.isSuccess = true;
          $scope.leadId = res.reference || 'ENQ-2026-0001';
        });
      }).catch(function (err) {
        $scope.$apply(function () {
          $scope.isSubmitting = false;
          $scope.errorMsg = err.message || 'Error sending enquiry. Please retry.';
        });
      });
    };

    $scope.resetForm = function () {
      $scope.isSuccess = false;
      $scope.errorMsg = '';
      $scope.fieldErrors = {};
      $scope.touchedFields = {};
      $scope.formData.firstName = '';
      $scope.formData.lastName = '';
      $scope.formData.mobile = '';
      $scope.formData.email = '';
      $scope.formData.message = '';
      $scope.formData.consent = false;
    };
  }]);

  // Partner Form Card Controller (Alias for component reusability)
  app.controller('PartnerFormCardController', ['$controller', '$scope', function ($controller, $scope) {
    $controller('HeroContactController', { $scope: $scope });
  }]);

  // Contact Page Controller
  app.controller('ContactPageController', ['$controller', '$scope', '$window', function ($controller, $scope, $window) {
    $window.scrollTo(0, 0);
    $controller('HeroContactController', { $scope: $scope });
  }]);

  // Services Grid Controller (10 Cards: Mobile, DTH, Electricity, Utility, Insurance, Support, Reports, Distributor, Travel Packages, Gift Cards)
  app.controller('ServicesGridController', ['$scope', '$rootScope', '$location', '$sce', '$window', '$timeout', function ($scope, $rootScope, $location, $sce, $window, $timeout) {
    $scope.hoveredIndex = null;
    $scope.isInView = true;

    $scope.services = [
      {
        id: 'mobile-recharge-api',
        title: 'Mobile Recharge API',
        tagline: 'High-speed multi-operator mobile top-ups',
        description: 'Offer prepaid and postpaid recharges across all Indian telecom operators with automated retries and real-time status webhooks.',
        stat1: { value: 'Real-time', label: 'STATUS' },
        stat2: { value: 'Multi-operator', label: 'COVERAGE' },
        interest: 'Payment services',
        iconSvg: $sce.trustAsHtml('<svg width="24" height="24" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><rect width="14" height="20" x="5" y="2" rx="2" ry="2" /><path d="M12 18h.01" /></svg>')
      },
      {
        id: 'dth-recharge',
        title: 'DTH Recharge',
        tagline: 'Direct-to-home satellite recharges',
        description: 'Provide instant DTH balance renewals across Tata Play, Airtel Digital TV, Dish TV, and Sun Direct with accurate customer balance lookups.',
        stat1: { value: 'Instant', label: 'CONFIRMATION' },
        stat2: { value: 'Full logs', label: 'TRANSACTIONS' },
        interest: 'Payment services',
        iconSvg: $sce.trustAsHtml('<svg width="24" height="24" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><rect width="20" height="15" x="2" y="7" rx="2" ry="2" /><polyline points="17 2 12 7 7 2" /></svg>')
      },
      {
        id: 'electricity-bill-payments',
        title: 'Electricity & Bill Payments',
        tagline: 'Nationwide electricity boards & utility dues',
        description: 'Fetch electricity dues dynamically across 100+ state boards and private utilities with instant receipt printing for customers.',
        stat1: { value: 'Instant', label: 'BILL FETCH' },
        stat2: { value: '100+ Boards', label: 'COVERAGE' },
        interest: 'Payment services',
        iconSvg: $sce.trustAsHtml('<svg width="24" height="24" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M4 2v20l2-1 2 1 2-1 2 1 2-1 2 1 2-1 2 1V2l-2 1-2-1-2 1-2-1-2 1-2-1-2 1Z" /><path d="M16 8h-6a2 2 0 1 0 0 4h4a2 2 0 1 1 0 4H8" /></svg>')
      },
      {
        id: 'utility-fee-payments',
        title: 'Utility & Fee Payments',
        tagline: 'FASTag, municipal taxes, gas & school fees',
        description: 'Accept highway FASTag top-ups, piped gas bills, drinking water tariffs, property taxes, and school fee collections from one counter.',
        stat1: { value: 'Unified', label: 'COUNTER' },
        stat2: { value: 'One flow', label: 'SETTLEMENT' },
        interest: 'Payment services',
        iconSvg: $sce.trustAsHtml('<svg width="24" height="24" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M4 14a1 1 0 0 1-.78-1.63l9.9-10.2a.5.5 0 0 1 .86.46l-1.92 6.02A1 1 0 0 0 13 10h7a1 1 0 0 1 .78 1.63l-9.9 10.2a.5.5 0 0 1-.86-.46l1.92-6.02A1 1 0 0 0 11 14z" /></svg>')
      },
      {
        id: 'insurance-distribution',
        title: 'Insurance Services',
        tagline: 'Life, two-wheeler, commercial & health cover',
        description: 'Help customers pay existing insurance premiums and acquire tailored cover policies with guided workflows and prompt digital issuance.',
        stat1: { value: 'Multi-insurer', label: 'PARTNERS' },
        stat2: { value: 'Renewals', label: 'INSTANT' },
        interest: 'Insurance services',
        iconSvg: $sce.trustAsHtml('<svg width="24" height="24" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M20 13c0 5-3.5 7.5-7.66 8.95a1 1 0 0 1-.67-.01C7.5 20.5 4 18 4 13V6a1 1 0 0 1 1-1c2 0 4.5-1.2 6.24-2.72a1.17 1.17 0 0 1 1.52 0C14.51 3.81 17 5 19 5a1 1 0 0 1 1 1z" /><path d="m9 12 2 2 4-4" /></svg>')
      },
      
      
      {
        id: 'distributor-network',
        title: 'Distributor & Network Management',
        tagline: 'Multi-tier channel governance and margin control',
        description: 'Structure custom sub-distributor and agent tiers, assign service permissions, calibrate margin splits, and manage liquidity.',
        stat1: { value: 'Multi-tier', label: 'HIERARCHY' },
        stat2: { value: 'Instant', label: 'COMMISSION' },
        interest: 'Become a Distributor',
        iconSvg: $sce.trustAsHtml('<svg width="24" height="24" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><rect x="9" y="3" width="6" height="6" rx="1" /><rect x="2" y="15" width="6" height="6" rx="1" /><rect x="9" y="15" width="6" height="6" rx="1" /><rect x="16" y="15" width="6" height="6" rx="1" /><path d="M12 9v3" /><path d="M5 12h14" /></svg>')
      },
      {
        id: 'travel-packages',
        title: 'Travel Packages',
        tagline: 'Curated holiday itineraries',
        description: 'Offer holiday packages with curated itineraries and personalized assistance. Customers send an enquiry and our team takes it from there.',
        stat1: { value: 'Popular Spots', label: 'DESTINATIONS' },
        stat2: { value: '10 Packages', label: 'CURATED' },
        link: '#/travel',
        chips: ['Dubai', 'Thailand', 'Bali'],
        isFeatured: true,
        iconSvg: $sce.trustAsHtml('<svg width="24" height="24" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M17.8 19.2 16 11l3.5-3.5C21 6 21.5 4 21 3c-1-.5-3 0-4.5 1.5L13 8 4.8 6.2c-.5-.1-.9.1-1.1.5l-.3.5c-.2.5-.1 1 .3 1.3L9 12l-2 3H4l-1 1 3 2 2 3 1-1v-3l3-2 3.5 5.3c.3.4.8.5 1.3.3l.5-.2c.4-.3.6-.7.5-1.2z"/></svg>')
      },
      {
        id: 'gift-cards',
        title: 'Gift Cards',
        tagline: 'Thoughtful gifting, made simple',
        description: 'Browse gift cards across popular brands and categories. Pick a card and send us an enquiry for personal or corporate requirements.',
        stat1: { value: 'Multiple values', label: 'AMOUNTS' },
        stat2: { value: '4 Categories', label: 'BRANDS' },
        link: '#/gift-cards',
        chips: ['E-commerce', 'Travel', 'Food'],
        isFeatured: true,
        iconSvg: $sce.trustAsHtml('<svg width="24" height="24" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><rect x="3" y="8" width="18" height="14" rx="2"/><path d="M12 8v14"/><path d="M19.5 8a2.5 2.5 0 0 0 0-5A4.5 4.5 0 0 0 12 7.5a4.5 4.5 0 0 0-7.5-4.5 2.5 2.5 0 0 0 0 5"/></svg>')
      },
      {
        id: 'analytics-reports',
        title: 'Analytics & Reports',
        tagline: 'Real-time sales insights and settlement ledgers',
        description: 'Comprehensive counter summaries, commission breakdowns, customer order trends, and exportable financial reconciliations.',
        stat1: { value: 'Live sync', label: 'INSIGHTS' },
        stat2: { value: 'CSV / PDF', label: 'EXPORTS' },
        interest: 'Payment services',
        iconSvg: $sce.trustAsHtml('<svg width="24" height="24" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><polyline points="22 7 13.5 15.5 8.5 10.5 2 17" /><polyline points="16 7 22 7 22 13" /></svg>')
      },
      {
        id: 'partner-support',
        title: 'Dedicated Partner Support',
        tagline: 'Responsive technical & operational desk',
        description: 'Direct human support for fast transaction resolution, ledger reconciliations, dispute assistance, and retailer onboarding guidance.',
        stat1: { value: 'Priority', label: 'DESK' },
        stat2: { value: 'Dedicated', label: 'MANAGERS' },
        interest: 'Payment services',
        iconSvg: $sce.trustAsHtml('<svg width="24" height="24" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M3 11h3a2 2 0 0 1 2 2v3a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2v-5Zm0 0a9 9 0 1 1 18 0m0 0v5a2 2 0 0 1-2 2h-1a2 2 0 0 1-2-2v-3a2 2 0 0 1 2-2h3Z" /></svg>')
      }
    ];

    $scope.onServiceClick = function (service, $event) {
      if (service.link) {
        $location.path(service.link.replace('#', ''));
        return;
      }
      if ($event) $event.preventDefault();
      $rootScope.$broadcast('selectServiceInterest', service.interest);
      var contactEl = document.getElementById('contact') || document.getElementById('hero-contact-card');
      if (contactEl) {
        var headerOffset = 64;
        var elementPosition = contactEl.getBoundingClientRect().top + ($window.pageYOffset || 0);
        var offsetPosition = elementPosition - headerOffset;
        $window.scrollTo({
          top: offsetPosition,
          behavior: 'smooth'
        });
        var card = document.getElementById('hero-contact-card') || contactEl.querySelector('.hero-contact-card') || contactEl;
        if (card) {
          card.classList.remove('form-glow-pulse', 'glow-pulse');
          void card.offsetWidth;
          card.classList.add('glow-pulse');
        }
      }
    };
  }]);
  // Roles Controller (Partner Network Tiers)
  app.controller('RolesController', ['$scope', '$rootScope', '$timeout', function ($scope, $rootScope, $timeout) {
    $scope.rolesList = [
      {
        id: 'whitelabel',
        label: 'Whitelabel',
        title: 'Complete Brand Ownership',
        tag: 'Full Brand Ownership',
        description: 'Deploy your own branded platform with customized portal URLs, bespoke app builds, and comprehensive multi-tier network margins.',
        bullets: [
          'Full web & Android white-label solution under your brand name',
          'Dedicated server instance with custom domains and SSL',
          'Set custom commission tiers and real-time ledger overrides',
          'Direct API integration and custom payment gateway setup'
        ],
        interestValue: 'Whitelabel',
        ctaLabel: 'Apply for Whitelabel'
      },
      {
        id: 'master-distributor',
        label: 'Master Distributor',
        title: 'Regional Network Authority',
        tag: 'Regional Network',
        description: 'Build and manage large distributor networks across multiple districts with consolidated ledgers and override earnings.',
        bullets: [
          'Appoint distributors and agents across state/district zones',
          'Bulk liquidity balance transfer with instant margin credits',
          'Real-time hierarchy reporting and commission reconciliation',
          'Dedicated key account manager and priority tech support'
        ],
        interestValue: 'Become a Master Distributor',
        ctaLabel: 'Apply as Master Distributor'
      },
      {
        id: 'distributor',
        label: 'Distributor',
        title: 'Local Channel Partner',
        tag: 'Local Distributor',
        description: 'Onboard and support retail outlets within your local market with real-time liquidity management.',
        bullets: [
          'Onboard local retailers, travel desks and general stores',
          'Instant float balance dispensing via unified wallet',
          'Earn recurring margin on every transaction across your counter network',
          'Free localized marketing collateral and digital training'
        ],
        interestValue: 'Become a Distributor',
        ctaLabel: 'Apply as Distributor'
      },
      {
        id: 'retailer',
        label: 'Retailer / Agent',
        title: 'Direct Customer Counter',
        tag: 'Storefront Counter',
        description: 'Offer bill payments, recharges, travel bookings and gift cards directly to walk-in consumers with instant margins.',
        bullets: [
          'Single unified wallet for 100+ services and billers',
          'High commission on mobile, DTH and holiday bookings',
          'Zero hardware lock-in — runs on smartphone, tablet or PC',
          'Instant digital receipts with SMS/WhatsApp confirmation'
        ],
        interestValue: 'Become a Retailer',
        ctaLabel: 'Start as Retailer'
      }
    ];

    $scope.roles = $scope.rolesList;
    $scope.selectedRoleId = 'retailer';
    $scope.activeRoleId = 'retailer';

    $scope.selectRole = function (roleId) {
      $scope.selectedRoleId = roleId;
      $scope.activeRoleId = roleId;
    };

    $scope.applyForRole = function (interestValue, $event) {
      if ($event) $event.preventDefault();
      $rootScope.$broadcast('selectServiceInterest', interestValue || 'Become a Partner');
      $rootScope.$broadcast('prefillEnquiryInterest', interestValue || 'Become a Partner');
      var contactEl = document.getElementById('contact') || document.getElementById('hero-contact-card');
      if (contactEl) {
        var headerOffset = 64;
        var elementPosition = contactEl.getBoundingClientRect().top + (window.pageYOffset || 0);
        var offsetPosition = elementPosition - headerOffset;
        window.scrollTo({
          top: offsetPosition,
          behavior: 'smooth'
        });
        var card = document.getElementById('hero-contact-card') || contactEl.querySelector('.hero-contact-card') || contactEl;
        if (card) {
          card.classList.remove('form-glow-pulse', 'glow-pulse');
          void card.offsetWidth;
          card.classList.add('glow-pulse');
        }
      }
    };

    $rootScope.$on('switchRoleTab', function (event, roleId) {
      $timeout(function () {
        $scope.selectedRoleId = roleId;
        $scope.activeRoleId = roleId;
      }, 0);
    });
  }]);

  // Stats Controller
  app.controller('StatsController', ['$scope', function ($scope) {
    var rawStats = (window.SITE_CONTENT && window.SITE_CONTENT.stats && window.SITE_CONTENT.stats.items) || [];
    $scope.stats = rawStats.map(function (s) {
      return {
        id: s.id,
        number: s.number,
        suffix: s.suffix || '',
        label: s.label,
        text: s.text,
        icon: s.icon
      };
    });
  }]);

    // ==========================================================================
  // TRAVEL PACKAGES CONTROLLER (/travel)
  // Minimal text tabs, sliding underline, image-led cards (4:3), URL sync (?destination=)
  // ==========================================================================
  app.controller('TravelController', ['$scope', '$rootScope', '$location', '$window', '$timeout', function ($scope, $rootScope, $location, $window, $timeout) {
    $window.scrollTo(0, 0);

    var rawDestinations = ($window.LaviraData && $window.LaviraData.travelDestinations) || [];
    var allPackages = ($window.LaviraData && $window.LaviraData.travelPackages) || [];

    // Travel tabs: All | Dubai | Thailand | Bali | Kashmir | Goa (NO COUNTS!)
    var tabs = [{ id: 'all', name: 'All' }];
    rawDestinations.forEach(function (d) {
      tabs.push({ id: d.id, name: d.name, tagline: d.tagline });
    });
    $scope.destinationTabs = tabs;

    function syncIndicator(retries) {
      if (typeof retries === 'undefined') retries = 8;
      $timeout(function () {
        var btn = document.getElementById('tab-dest-' + $scope.activeTab);
        var tablist = btn ? btn.closest('.minimal-tablist') : null;
        var indicator = tablist ? tablist.querySelector('.minimal-tab-indicator') : null;
        if (btn && indicator && btn.offsetWidth > 0) {
          indicator.style.left = btn.offsetLeft + 'px';
          indicator.style.width = btn.offsetWidth + 'px';
          if (typeof btn.scrollIntoView === 'function') {
            btn.scrollIntoView({ behavior: 'smooth', inline: 'center', block: 'nearest' });
          }
        } else if (retries > 0) {
          syncIndicator(retries - 1);
        }
      }, 50);
    }

    function syncFromUrl() {
      var searchParams = $location.search() || {};
      var destParam = (searchParams.destination || 'all').toLowerCase();
      var validIds = tabs.map(function (t) { return t.id; });
      if (validIds.indexOf(destParam) === -1) {
        destParam = 'all';
      }
      $scope.activeTab = destParam;
      updateVisiblePackages();
      syncIndicator();
    }

    function updateVisiblePackages() {
      if ($scope.activeTab === 'all') {
        $scope.visiblePackages = allPackages;
        $scope.activeDestination = null;
      } else {
        var foundDest = tabs.find(function (t) { return t.id === $scope.activeTab; });
        $scope.activeDestination = foundDest || null;
        $scope.visiblePackages = allPackages.filter(function (p) {
          return p.destination.toLowerCase() === (foundDest ? foundDest.name.toLowerCase() : '');
        });
      }
    }

    syncFromUrl();

    $scope.selectTab = function (tabId) {
      if ($scope.activeTab === tabId) return;
      $scope.activeTab = tabId;
      if (tabId === 'all') {
        $location.search('destination', null);
      } else {
        $location.search('destination', tabId);
      }
      updateVisiblePackages();
      syncIndicator();
    };

    $scope.onTabKeydown = function ($event, index) {
      var key = $event.key;
      var newIndex = -1;
      if (key === 'ArrowRight' || key === 'ArrowDown') {
        newIndex = (index + 1) % tabs.length;
      } else if (key === 'ArrowLeft' || key === 'ArrowUp') {
        newIndex = (index - 1 + tabs.length) % tabs.length;
      } else if (key === 'Home') {
        newIndex = 0;
      } else if (key === 'End') {
        newIndex = tabs.length - 1;
      }
      if (newIndex >= 0) {
        $event.preventDefault();
        var nextTab = tabs[newIndex];
        $scope.selectTab(nextTab.id);
        $timeout(function () {
          var btn = document.getElementById('tab-dest-' + nextTab.id);
          if (btn) btn.focus();
        }, 50);
      }
    };

    angular.element($window).on('resize', syncIndicator);
    $scope.$on('$destroy', function () {
      angular.element($window).off('resize', syncIndicator);
    });

    $scope.$on('$locationChangeSuccess', function () {
      syncFromUrl();
    });

    $scope.openEnquiryModal = function (pkg, $event) {
      $rootScope.$broadcast('openTravelModal', pkg, $event);
    };

    $scope.openOtherDestinationModal = function ($event) {
      $rootScope.$broadcast('openTravelModal', {
        id: 'other',
        title: 'Other destination',
        destination: 'Custom',
        duration: '',
        alt: 'Looking for another destination',
        image: null
      }, $event);
    };
  }]);

  // ==========================================================================
  // GIFT CARDS LISTING CONTROLLER (/gift-cards)
  // Minimal text tabs, sliding underline, square tiles, URL sync (?category=)
  // ==========================================================================
  app.controller('GiftCardsController', ['$scope', '$rootScope', '$location', '$window', '$timeout', function ($scope, $rootScope, $location, $window, $timeout) {
    $window.scrollTo(0, 0);

    var allCards = ($window.LaviraData && $window.LaviraData.giftCards) || [];
    var categories = ($window.LaviraData && $window.LaviraData.giftCards && $window.LaviraData.giftCards.categories) || [
      { id: 'e-commerce', slug: 'e-commerce', title: 'E-commerce' },
      { id: 'travel', slug: 'travel', title: 'Travel' },
      { id: 'food', slug: 'food', title: 'Food' },
      { id: 'hot-deals', slug: 'hot-deals', title: 'Hot Deals' }
    ];

    // Gift card tabs: All | E-commerce | Travel | Food | Hot Deals (NO COUNTS!)
    var tabs = [{ slug: 'all', title: 'All' }];
    categories.forEach(function (cat) {
      tabs.push({ slug: cat.slug, title: cat.title });
    });
    $scope.categoryTabs = tabs;

    function syncIndicator() {
      $timeout(function () {
        var btn = document.getElementById('tab-cat-' + $scope.activeCategory);
        var tablist = btn ? btn.closest('.minimal-tablist') : null;
        var indicator = tablist ? tablist.querySelector('.minimal-tab-indicator') : null;
        if (btn && indicator) {
          indicator.style.left = btn.offsetLeft + 'px';
          indicator.style.width = btn.offsetWidth + 'px';
          if (typeof btn.scrollIntoView === 'function') {
            btn.scrollIntoView({ behavior: 'smooth', inline: 'center', block: 'nearest' });
          }
        }
      }, 30);
    }

    function syncFromUrl() {
      var searchParams = $location.search() || {};
      var catParam = (searchParams.category || 'all').toLowerCase();
      var validSlugs = tabs.map(function (t) { return t.slug; });
      if (validSlugs.indexOf(catParam) === -1) {
        catParam = 'all';
      }
      $scope.activeCategory = catParam;
      updateVisibleCards();
      syncIndicator();
    }

    function updateVisibleCards() {
      if ($scope.activeCategory === 'all') {
        $scope.visibleCards = allCards;
        $scope.currentCategoryObj = null;
      } else {
        var foundCat = tabs.find(function (t) { return t.slug === $scope.activeCategory; });
        $scope.currentCategoryObj = foundCat || null;
        $scope.visibleCards = allCards.filter(function (c) {
          return c.categorySlug === $scope.activeCategory || c.category.toLowerCase() === (foundCat ? foundCat.title.toLowerCase() : '');
        });
      }
    }

    syncFromUrl();

    $scope.selectCategory = function (catSlug) {
      if ($scope.activeCategory === catSlug) return;
      $scope.activeCategory = catSlug;
      if (catSlug === 'all') {
        $location.search('category', null);
      } else {
        $location.search('category', catSlug);
      }
      updateVisibleCards();
      syncIndicator();
    };

    $scope.onTabKeydown = function ($event, index) {
      var key = $event.key;
      var newIndex = -1;
      if (key === 'ArrowRight' || key === 'ArrowDown') {
        newIndex = (index + 1) % tabs.length;
      } else if (key === 'ArrowLeft' || key === 'ArrowUp') {
        newIndex = (index - 1 + tabs.length) % tabs.length;
      } else if (key === 'Home') {
        newIndex = 0;
      } else if (key === 'End') {
        newIndex = tabs.length - 1;
      }
      if (newIndex >= 0) {
        $event.preventDefault();
        var nextTab = tabs[newIndex];
        $scope.selectCategory(nextTab.slug);
        $timeout(function () {
          var btn = document.getElementById('tab-cat-' + nextTab.slug);
          if (btn) btn.focus();
        }, 50);
      }
    };

    angular.element($window).on('resize', syncIndicator);
    $scope.$on('$destroy', function () {
      angular.element($window).off('resize', syncIndicator);
    });

    $scope.$on('$locationChangeSuccess', function () {
      syncFromUrl();
    });

    $scope.openOtherBrandModal = function ($event) {
      $rootScope.$broadcast('openGiftCardModal', {
        id: 'other-brand',
        slug: 'other',
        name: 'Other brand',
        category: 'Gift card',
        image: null,
        isPlaceholder: true,
        amounts: [2000]
      }, 2000, $event);
    };
  }]);

  app.controller('GiftCardDetailController', ['$scope', '$rootScope', '$routeParams', '$location', '$window', '$timeout', function ($scope, $rootScope, $routeParams, $location, $window, $timeout) {
    $window.scrollTo(0, 0);

    var slug = $routeParams.slug;
    var allCards = ($window.LaviraData && $window.LaviraData.giftCards) || [];
    var matchedCard = allCards.find(function (c) { return c.slug === slug || c.id === slug; });

    if (matchedCard) {
      $scope.notFound = false;
      $scope.giftCard = matchedCard;
      $scope.amounts = matchedCard.amounts || [1000, 2000, 5000, 10000];
      $scope.selectedAmount = $scope.amounts[0] || 1000;
      $window.document.title = matchedCard.name + ' Gift Card | Lavira';

      // Calculate "More in Category" (other cards from same category, or from All if none)
      var sameCatCards = allCards.filter(function (c) {
        return c.slug !== matchedCard.slug && c.category === matchedCard.category;
      });
      if (sameCatCards.length === 0) {
        sameCatCards = allCards.filter(function (c) { return c.slug !== matchedCard.slug; }).slice(0, 5);
      }
      $scope.moreCards = sameCatCards.slice(0, 5);
    } else {
      $scope.notFound = true;
      $scope.giftCard = null;
      $window.document.title = 'Gift Card Not Found | Lavira';
    }

    $scope.selectAmount = function (amt) {
      $scope.selectedAmount = amt;
    };

    // Keyboard navigation for amount chips (Arrow keys + space/enter)
    $scope.onChipKeydown = function ($event, index) {
      var key = $event.key;
      var newIndex = -1;
      if (key === 'ArrowRight' || key === 'ArrowDown') {
        newIndex = (index + 1) % $scope.amounts.length;
      } else if (key === 'ArrowLeft' || key === 'ArrowUp') {
        newIndex = (index - 1 + $scope.amounts.length) % $scope.amounts.length;
      }
      if (newIndex >= 0) {
        $event.preventDefault();
        $scope.selectedAmount = $scope.amounts[newIndex];
      }
    };

    $scope.openCardModal = function ($event) {
      if ($scope.giftCard) {
        $rootScope.$broadcast('openGiftCardModal', $scope.giftCard, $scope.selectedAmount, $event);
      }
    };
  }]);

  app.controller('PartnerTickerController', ['$scope', '$sce', function ($scope, $sce) {
    var tickerConfig = (window.SITE_CONTENT && window.SITE_CONTENT.partnerTicker) || {};
    $scope.row1Chips = (tickerConfig.row1 && tickerConfig.row1.chips) || [];
    var row2Strings = (tickerConfig.row2 && tickerConfig.row2.chips) || [];

    $scope.row2Chips = row2Strings.map(function (item) {
      return {
        text: item,
        iconSvg: $sce.trustAsHtml('<svg width="15" height="15" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><circle cx="12" cy="12" r="8"/></svg>')
      };
    });
  }]);

  // Footer Controller
  app.controller('FooterController', ['$scope', function ($scope) {
    $scope.currentYear = new Date().getFullYear();
  }]);

  // Directive to render raw SVG HTML safely
  app.directive('renderSvg', ['$sce', function ($sce) {
    return {
      restrict: 'A',
      scope: {
        renderSvg: '='
      },
      link: function (scope, element) {
        scope.$watch('renderSvg', function (svgHtml) {
          if (svgHtml) {
            element.html(svgHtml);
          }
        });
      }
    };
  }]);


  // HeroVisualController
  app.controller('HeroVisualController', ['$scope', '$interval', '$element', function ($scope, $interval, $element) {
 var services = ['recharge', 'bills', 'travel', 'gift'];
 $scope.activeService = 'recharge';
 $scope.isHovered = false;
 var timer = null;
 var isVisible = true;

 function startCycle() {
 stopCycle();
 timer = $interval(function () {
 if (!$scope.isHovered && isVisible && !document.hidden) {
 var currentIdx = services.indexOf($scope.activeService);
 var nextIdx = (currentIdx + 1) % services.length;
 $scope.activeService = services[nextIdx];
 }
 }, 3200);
 }

 function stopCycle() {
 if (timer) {
 $interval.cancel(timer);
 timer = null;
 }
 }

 $scope.onTileHover = function (serviceName) {
 $scope.isHovered = true;
 $scope.activeService = serviceName;
 };

 $scope.onTileLeave = function () {
 $scope.isHovered = false;
 };

 startCycle();

 var el = $element[0];

 var observer;
 if ('IntersectionObserver' in window) {
 observer = new IntersectionObserver(function (entries) {
 entries.forEach(function (entry) {
 isVisible = entry.isIntersecting;
 if (isVisible && !document.hidden) {
 el.classList.remove('hv-paused');
 } else {
 el.classList.add('hv-paused');
 }
 });
 }, { threshold: 0.1 });
 observer.observe(el);
 }

 function onVisibilityChange() {
 if (document.hidden) {
 el.classList.add('hv-paused');
 } else if (isVisible) {
 el.classList.remove('hv-paused');
 }
 }
 document.addEventListener('visibilitychange', onVisibilityChange);

 var parallaxCleanup = null;
 if (window.innerWidth >= 992 && window.matchMedia && window.matchMedia('(hover: hover)').matches) {
 var heroSection = el.closest('.hero-section') || el;
 var phoneGroup = el.querySelector('.hv-phone-group');
 var tilesGroup = el.querySelector('.hv-tiles-group');
 var orbitGroup = el.querySelector('.hv-orbit-group');

 function onMouseMove(e) {
 if (window.matchMedia('(prefers-reduced-motion: reduce)').matches) return;
 var rect = heroSection.getBoundingClientRect();
 var cx = rect.left + rect.width / 2;
 var cy = rect.top + rect.height / 2;
 var dx = (e.clientX - cx) / (rect.width / 2);
 var dy = (e.clientY - cy) / (rect.height / 2);

 if (phoneGroup) phoneGroup.style.transform = 'translate(' + (dx * 4).toFixed(1) + 'px, ' + (dy * 4).toFixed(1) + 'px)';
 if (tilesGroup) tilesGroup.style.transform = 'translate(' + (dx * 8).toFixed(1) + 'px, ' + (dy * 8).toFixed(1) + 'px)';
 if (orbitGroup) orbitGroup.style.transform = 'translate(' + (dx * 12).toFixed(1) + 'px, ' + (dy * 12).toFixed(1) + 'px)';
 }

 function onMouseLeave() {
 if (phoneGroup) phoneGroup.style.transform = '';
 if (tilesGroup) tilesGroup.style.transform = '';
 if (orbitGroup) orbitGroup.style.transform = '';
 }

 heroSection.addEventListener('mousemove', onMouseMove);
 heroSection.addEventListener('mouseleave', onMouseLeave);

 parallaxCleanup = function () {
 heroSection.removeEventListener('mousemove', onMouseMove);
 heroSection.removeEventListener('mouseleave', onMouseLeave);
 };
 }

 $scope.$on('$destroy', function () {
 stopCycle();
 if (observer) observer.disconnect();
 document.removeEventListener('visibilitychange', onVisibilityChange);
 if (parallaxCleanup) parallaxCleanup();
 });
 }]);

})();
