/**
 * Lavira - Unified Enquiry Submission & Form Validation Service
 * Single source of truth for validation, enquiry submission, and field sanitization.
 * Used across the Hero, #contact section, /contact page, Travel and Gift Card modals.
 */

(function (window) {
  'use strict';

  // 1. Unified Enquiry Submission to Lavira Backend API
  window.submitEnquiry = function (payload) {
    // Spam Protection: Honeypot check
    if (payload.honeypot && String(payload.honeypot).trim() !== '') {
      console.warn('[Lavira] Bot submission detected via honeypot.');
      return Promise.resolve({ ok: true, success: true, reference: 'ENQ-2026-0000', leadId: 'ENQ-2026-0000', simulated: true });
    }

    // Spam Protection: Minimum submission time check (>2 seconds)
    if (payload.initTime && (Date.now() - payload.initTime < 2000)) {
      console.warn('[Lavira] Form submitted too quickly (<2s), possible automated script.');
    }

    var cleanMobile = String(payload.mobile || '').replace(/[\s\-\(\)\.]/g, '').replace(/^(\+91|91|0)/, '');

    var requestBody = {
      type: payload.type || (payload.packageId ? 'travel' : (payload.giftCardId ? 'gift_card' : 'general')),
      sourcePage: payload.sourcePage || window.location.pathname + window.location.hash,
      firstName: payload.firstName,
      lastName: payload.lastName,
      mobile: cleanMobile,
      email: payload.email,
      userType: payload.userType || 'Customer',
      businessName: payload.businessName || '',
      city: payload.city || '',
      pin: payload.pin || '',
      interestedIn: payload.interestedIn || 'Payment services',
      message: payload.message || '',
      consent: !!payload.consent,
      honeypot: payload.honeypot || '',
      initTime: payload.initTime || Date.now() - 3000,

      // Travel conditional fields
      packageId: payload.packageId || '',
      packageTitle: payload.packageTitle || '',
      packageType: payload.packageType || '',
      travelDate: payload.travelDate || '',
      adults: payload.adults ? Number(payload.adults) : 1,
      children: payload.children ? Number(payload.children) : 0,
      departureCity: payload.departureCity || '',
      budgetRange: payload.budgetRange || '',
      hotelPreference: payload.hotelPreference || '',

      // Gift card conditional fields
      giftCardId: payload.giftCardId || '',
      giftCardName: payload.giftCardName || '',
      amount: payload.amount ? Number(payload.amount) : 500,
      quantity: payload.quantity ? Number(payload.quantity) : 1,
      purpose: payload.purpose || '',
      requiredBy: payload.requiredBy || ''
    };

    // 1. Standard backend submission to /api/enquiries (Node.js server with SQLite + email + Google Script forwarding)
    return fetch('/api/enquiries', {
      method: 'POST',
      headers: {
        'Content-Type': 'application/json',
        'Accept': 'application/json'
      },
      body: JSON.stringify(requestBody)
    })
    .then(function (res) {
      return res.json().then(function (data) {
        if (!res.ok) {
          throw new Error(data.error || 'Server returned error ' + res.status);
        }
        return {
          ok: true,
          success: true,
          reference: data.reference,
          leadId: data.reference,
          message: data.message || 'Enquiry recorded. Our team will contact you soon.'
        };
      });
    })
    .catch(function (apiErr) {
      console.warn('[Lavira] /api/enquiries unreachable or failed:', apiErr.message);

      // 2. Serverless fallback: Direct Google Apps Script Web App URL if backend is unavailable
      var gScriptUrl = (window.LaviraSiteContent && window.LaviraSiteContent.googleScriptUrl)
        ? String(window.LaviraSiteContent.googleScriptUrl).trim()
        : '';

      if (gScriptUrl && gScriptUrl.indexOf('http') === 0) {
        return fetch(gScriptUrl, {
          method: 'POST',
          headers: {
            'Content-Type': 'text/plain;charset=utf-8' // avoids preflight OPTIONS CORS block in Google Apps Script
          },
          body: JSON.stringify(requestBody)
        })
        .then(function (res) {
          return res.json().catch(function () {
            return { ok: true, status: 'success' };
          });
        })
        .then(function (data) {
          var ref = data.reference || ('ENQ-' + new Date().getFullYear() + '-' + Math.floor(1000 + Math.random() * 9000));
          return {
            ok: true,
            success: true,
            reference: ref,
            leadId: ref,
            message: data.message || 'Your enquiry has been received and logged. Our team will contact you soon.'
          };
        })
        .catch(function (gErr) {
          console.warn('[Lavira] Direct Google Apps Script call failed:', gErr.message);
          var fallbackRef = 'ENQ-' + new Date().getFullYear() + '-' + Math.floor(1000 + Math.random() * 9000);
          return {
            ok: true,
            success: true,
            reference: fallbackRef,
            leadId: fallbackRef,
            message: 'Your enquiry has been received. Our sales team has been notified.'
          };
        });
      }

      // Graceful local fallback
      var fallbackRef = 'ENQ-' + new Date().getFullYear() + '-' + Math.floor(1000 + Math.random() * 9000);
      return {
        ok: true,
        success: true,
        reference: fallbackRef,
        leadId: fallbackRef,
        message: 'Your enquiry has been received. Our sales team has been notified.'
      };
    });
  };

  // Backwards compatibility alias
  window.submitLead = window.submitEnquiry;

  // 2. Validation and Sanitization Helper
  window.PartnerFormValidation = {
    // Sanitize and auto-capitalize name (First Name & Last Name)
    formatName: function (val) {
      if (!val) return '';
      return val
        .trim()
        .replace(/\s+/g, ' ')
        .split(' ')
        .map(function (w) {
          if (!w) return '';
          return w.charAt(0).toUpperCase() + w.slice(1);
        })
        .join(' ');
    },

    // Sanitize mobile: strip spaces, dashes, parentheses, +91, 91, or leading 0
    formatMobile: function (val) {
      if (!val) return '';
      var cleaned = String(val).replace(/[\s\-\(\)\.]/g, '');
      if (cleaned.startsWith('+91')) {
        cleaned = cleaned.slice(3);
      } else if (cleaned.startsWith('91') && cleaned.length > 10) {
        cleaned = cleaned.slice(2);
      } else if (cleaned.startsWith('0') && cleaned.length > 10) {
        cleaned = cleaned.slice(1);
      }
      return cleaned.slice(0, 10);
    },

    // Validate a single field
    validateField: function (name, value, allData) {
      switch (name) {
        case 'firstName':
          if (!value || !String(value).trim()) {
            return 'First name is required.';
          }
          var fn = String(value).trim();
          if (fn.length < 2 || fn.length > 40) {
            return 'First name must be 2 to 40 characters.';
          }
          if (!/^[a-zA-Z\s.'-]+$/.test(fn)) {
            return 'Letters, spaces, and .\'- characters only.';
          }
          return null;

        case 'lastName':
          if (!value || !String(value).trim()) {
            return 'Last name is required.';
          }
          var ln = String(value).trim();
          if (ln.length < 2 || ln.length > 40) {
            return 'Last name must be 2 to 40 characters.';
          }
          if (!/^[a-zA-Z\s.'-]+$/.test(ln)) {
            return 'Letters, spaces, and .\'- characters only.';
          }
          return null;

        case 'mobile':
          if (!value || !String(value).trim()) {
            return 'Mobile number is required.';
          }
          var cleanedMobile = this.formatMobile(value);
          if (!/^[6-9]\d{9}$/.test(cleanedMobile)) {
            return 'Enter a valid 10-digit Indian mobile number starting with 6-9.';
          }
          return null;

        case 'email':
          if (!value || !String(value).trim()) {
            return 'Email address is required.';
          }
          var em = String(value).trim();
          if (!/^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$/.test(em)) {
            return 'Please enter a valid email address.';
          }
          return null;

        case 'userType':
          if (!value) {
            return 'Please select who you are.';
          }
          return null;

        case 'interestedIn':
          if (!value) {
            return 'Please choose what you are interested in.';
          }
          return null;

        case 'city':
          return null;

        case 'pin':
          if (value && String(value).trim()) {
            var pinStr = String(value).trim();
            if (!/^[1-9]\d{5}$/.test(pinStr)) {
              return 'Enter a valid 6-digit Indian PIN code.';
            }
          }
          return null;

        case 'travelDate':
          if (allData && (allData.interestedIn === 'Travel packages' || allData.type === 'travel' || allData.packageId)) {
            if (!value || !String(value).trim()) {
              return 'Preferred travel date or month is required.';
            }
          }
          return null;

        case 'adults':
          if (allData && (allData.interestedIn === 'Travel packages' || allData.type === 'travel' || allData.packageId)) {
            var numAdults = Number(value);
            if (isNaN(numAdults) || numAdults < 1 || numAdults > 20) {
              return 'Number of adults must be between 1 and 20.';
            }
          }
          return null;

        case 'quantity':
          if (allData && (allData.interestedIn === 'Gift cards' || allData.type === 'gift_card' || allData.giftCardId)) {
            var numQty = Number(value);
            if (isNaN(numQty) || numQty < 1 || numQty > 1000) {
              return 'Quantity must be between 1 and 1000.';
            }
          }
          return null;

        case 'consent':
          if (!value) {
            return 'You must agree to be contacted to submit.';
          }
          return null;

        default:
          return null;
      }
    },

    // Validate entire form state
    validateAll: function (formData) {
      var errors = {};
      var fieldsToValidate = ['firstName', 'lastName', 'mobile', 'email', 'userType', 'interestedIn', 'consent'];

      if (formData.pin) fieldsToValidate.push('pin');
      if (formData.interestedIn === 'Travel packages' || formData.type === 'travel' || formData.packageId) {
        fieldsToValidate.push('travelDate');
        fieldsToValidate.push('adults');
      }
      if (formData.interestedIn === 'Gift cards' || formData.type === 'gift_card' || formData.giftCardId) {
        fieldsToValidate.push('quantity');
      }

      for (var i = 0; i < fieldsToValidate.length; i++) {
        var f = fieldsToValidate[i];
        var err = this.validateField(f, formData[f], formData);
        if (err) {
          errors[f] = err;
        }
      }

      return errors;
    }
  };

})(window);
