(function () {
    'use strict';

    function getUrlParam(name) {
        var url = new URL(window.location.href);
        return url.searchParams.get(name) || '';
    }

    function getStoredParam(name) {
        try {
            return sessionStorage.getItem('dev_cta_' + name) || getUrlParam(name);
        } catch (e) {
            return getUrlParam(name);
        }
    }

    // Store UTM/campaign params in session for persistence across pages
    function storeParams() {
        var params = ['utm_source', 'utm_medium', 'utm_campaign', 'utm_term', 'utm_content', 'gclid', 'fbclid'];
        try {
            for (var i = 0; i < params.length; i++) {
                var val = getUrlParam(params[i]);
                if (val) {
                    sessionStorage.setItem('dev_cta_' + params[i], val);
                }
            }
        } catch (e) {
            // sessionStorage not available
        }
    }

    function trackClick(ctaType) {
        if (typeof devCtaData === 'undefined') return;

        var data = new FormData();
        data.append('action', 'dev_cta_track');
        data.append('nonce', devCtaData.nonce);
        data.append('cta_type', ctaType);
        data.append('page_url', window.location.href);
        data.append('referrer', document.referrer);
        data.append('utm_source', getStoredParam('utm_source'));
        data.append('utm_medium', getStoredParam('utm_medium'));
        data.append('utm_campaign', getStoredParam('utm_campaign'));
        data.append('utm_term', getStoredParam('utm_term'));
        data.append('utm_content', getStoredParam('utm_content'));
        data.append('gclid', getStoredParam('gclid'));
        data.append('fbclid', getStoredParam('fbclid'));

        // Send tracking via Beacon API (non-blocking) or fallback to XHR
        if (navigator.sendBeacon) {
            navigator.sendBeacon(devCtaData.ajax_url, data);
        } else {
            var xhr = new XMLHttpRequest();
            xhr.open('POST', devCtaData.ajax_url, true);
            xhr.send(data);
        }

        // Fire Google Ads conversion event if gtag available
        if (typeof gtag === 'function') {
            gtag('event', 'conversion', {
                event_category: 'CTA',
                event_label: ctaType,
                value: 1
            });
        }

        // Fire Facebook Pixel event if fbq available
        if (typeof fbq === 'function') {
            fbq('track', 'Contact', { content_name: ctaType });
        }

        // Fire Google Analytics 4 event
        if (typeof gtag === 'function') {
            gtag('event', 'cta_click', {
                cta_type: ctaType,
                page_location: window.location.href
            });
        }
    }

    function init() {
        storeParams();

        var buttons = document.querySelectorAll('.dev-cta-btn');
        for (var i = 0; i < buttons.length; i++) {
            buttons[i].addEventListener('click', function () {
                var type = this.getAttribute('data-cta-type');
                if (type) {
                    trackClick(type);
                }
            });
        }
    }

    if (document.readyState === 'loading') {
        document.addEventListener('DOMContentLoaded', init);
    } else {
        init();
    }
})();
