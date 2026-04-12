<!DOCTYPE html>
<html lang="{{ app()->getLocale() }}" dir="{{ app()->isLocale('ar') ? 'rtl' : 'ltr' }}" xmlns="http://www.w3.org/1999/xhtml" xmlns:v="urn:schemas-microsoft-com:vml" xmlns:o="urn:schemas-microsoft-com:office:office">
<head>
    <meta charset="UTF-8">
    <meta http-equiv="X-UA-Compatible" content="IE=edge">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <meta name="x-apple-disable-message-reformatting">
    <meta name="format-detection" content="telephone=no, date=no, address=no, email=no">
    <title>{{ __('home.certification_generated') }}</title>

    <!--[if mso]>
    <noscript>
        <xml>
            <o:OfficeDocumentSettings>
                <o:AllowPNG/>
                <o:PixelsPerInch>96</o:PixelsPerInch>
            </o:OfficeDocumentSettings>
        </xml>
    </noscript>
    <![endif]-->

    <style>
        /* Reset */
        body, table, td, a { -webkit-text-size-adjust: 100%; -ms-text-size-adjust: 100%; }
        table, td { mso-table-lspace: 0pt; mso-table-rspace: 0pt; }
        img { -ms-interpolation-mode: bicubic; border: 0; height: auto; line-height: 100%; outline: none; text-decoration: none; }
        table { border-collapse: collapse !important; }
        body { height: 100% !important; margin: 0 !important; padding: 0 !important; width: 100% !important; }

        /* iOS BLUE LINKS */
        a[x-apple-data-detectors] {
            color: inherit !important;
            text-decoration: none !important;
            font-size: inherit !important;
            font-family: inherit !important;
            font-weight: inherit !important;
            line-height: inherit !important;
        }

        /* Gmail Fix */
        u + #body a { color: inherit; text-decoration: none; font-size: inherit; font-family: inherit; font-weight: inherit; line-height: inherit; }
        #MessageViewBody a { color: inherit; text-decoration: none; font-size: inherit; font-family: inherit; font-weight: inherit; line-height: inherit; }

        /* Responsive */
        @media only screen and (max-width: 620px) {
            .email-container { width: 100% !important; max-width: 100% !important; }
            .fluid { max-width: 100% !important; height: auto !important; margin-left: auto !important; margin-right: auto !important; }
            .stack-column, .stack-column-center { display: block !important; width: 100% !important; max-width: 100% !important; direction: ltr !important; }
            .center-on-narrow { text-align: center !important; display: block !important; margin-left: auto !important; margin-right: auto !important; float: none !important; }
            table.center-on-narrow { display: inline-block !important; }
            .padding-mobile { padding-left: 20px !important; padding-right: 20px !important; }
            .header-text { font-size: 22px !important; }
            .btn-mobile { display: block !important; width: 100% !important; }
        }

        /* Dark Mode */
        @media (prefers-color-scheme: dark) {
            .email-bg { background-color: #1a1a2e !important; }
            .darkmode-bg { background-color: #16213e !important; }
            .darkmode-text { color: #e0e0e0 !important; }
            .darkmode-subtext { color: #b0b0b0 !important; }
        }
    </style>
</head>

<body id="body" style="margin: 0; padding: 0; word-spacing: normal; background-color: #f0f4f8; direction: {{ app()->isLocale('ar') ? 'rtl' : 'ltr' }};">
    @php
        $settings = App\Models\Dashboard\Setting\Setting::first();
        $isRtl = app()->isLocale('ar');
        $align = $isRtl ? 'right' : 'left';
    @endphp

    <div role="article" aria-roledescription="email" aria-label="{{ __('home.certification_generated') }}" lang="{{ app()->getLocale() }}" dir="{{ $isRtl ? 'rtl' : 'ltr' }}" style="font-size: medium; font-size: max(16px, 1rem);">

    <!-- Visually Hidden Preheader Text : BEGIN -->
    <div style="display: none; font-size: 1px; line-height: 1px; max-height: 0px; max-width: 0px; opacity: 0; overflow: hidden; mso-hide: all;">
        {{ __('home.your certification has been generated successfully you can check it now') }}
    </div>
    <!-- Visually Hidden Preheader Text : END -->

    <!-- Email Body : BEGIN -->
    <table align="center" role="presentation" cellspacing="0" cellpadding="0" border="0" width="600" style="margin: auto;" class="email-container">

        <!-- Spacer : BEGIN -->
        <tr>
            <td style="height: 20px; background-color: #f0f4f8;" class="email-bg">&nbsp;</td>
        </tr>
        <!-- Spacer : END -->

        <!-- Email Wrapper with rounded corners : BEGIN -->
        <tr>
            <td style="background-color: #f0f4f8;" class="email-bg">
                <table align="center" role="presentation" cellspacing="0" cellpadding="0" border="0" width="100%" style="border-radius: 16px; overflow: hidden; box-shadow: 0 4px 24px rgba(0, 0, 0, 0.08);">

                    <!-- Header : BEGIN -->
                    <tr>
                        <td align="center" valign="middle" style="background: linear-gradient(135deg, #00a3c8 0%, #006d87 100%); background-color: #00a3c8; padding: 48px 30px 40px; text-align: center;">

                            <!-- Decorative top line -->
                            <table role="presentation" cellspacing="0" cellpadding="0" border="0" width="60" align="center" style="margin-bottom: 24px;">
                                <tr>
                                    <td style="height: 3px; background-color: rgba(255,255,255,0.4); border-radius: 2px;"></td>
                                </tr>
                            </table>

                            <!-- Logo -->
                            <table role="presentation" cellspacing="0" cellpadding="0" border="0" align="center" style="margin-bottom: 20px;">
                                <tr>
                                    <td align="center" style="width: 80px; height: 80px; border-radius: 50%; background-color: rgba(255,255,255,0.15); text-align: center; vertical-align: middle;">
                                        @if($settings->logo)
                                            <a href="{{ LaravelLocalization::localizeUrl('/') }}" style="text-decoration: none;">
                                                <img src="{{ asset('uploads/settings/' . $settings->logo) }}" width="50" height="50" alt="{{ $settings->alt_logo }}" style="display: inline-block; border-radius: 50%; border: 0;">
                                            </a>
                                        @else
                                            <img src="https://betraining.com.sa/favicon.ico" width="40" height="40" alt="Be Training" style="display: inline-block; border: 0;">
                                        @endif
                                    </td>
                                </tr>
                            </table>

                            <!-- Certificate Icon -->
                            <table role="presentation" cellspacing="0" cellpadding="0" border="0" align="center" style="margin-bottom: 20px;">
                                <tr>
                                    <td align="center" style="font-size: 44px; line-height: 1;">
                                        &#127941;
                                    </td>
                                </tr>
                            </table>

                            <!-- Header Text -->
                            <table role="presentation" cellspacing="0" cellpadding="0" border="0" width="100%">
                                <tr>
                                    <td align="center" style="font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif; font-size: 26px; font-weight: 700; color: #ffffff; line-height: 1.3; padding-bottom: 12px;" class="header-text">
                                        {{ __('home.certification_generated') }}
                                    </td>
                                </tr>
                                <tr>
                                    <td align="center" style="font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif; font-size: 15px; font-weight: 400; color: rgba(255,255,255,0.85); line-height: 1.5;">
                                        {{ __('home.your certification has been generated successfully you can check it now') }}
                                    </td>
                                </tr>
                            </table>

                            <!-- Decorative bottom line -->
                            <table role="presentation" cellspacing="0" cellpadding="0" border="0" width="60" align="center" style="margin-top: 24px;">
                                <tr>
                                    <td style="height: 3px; background-color: rgba(255,255,255,0.4); border-radius: 2px;"></td>
                                </tr>
                            </table>
                        </td>
                    </tr>
                    <!-- Header : END -->

                    <!-- Body Content : BEGIN -->
                    <tr>
                        <td style="background-color: #ffffff; padding: 40px 36px;" class="padding-mobile darkmode-bg">

                            <!-- Greeting -->
                            <table role="presentation" cellspacing="0" cellpadding="0" border="0" width="100%">
                                <tr>
                                    <td align="{{ $align }}" style="font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif; font-size: 22px; font-weight: 600; color: #1a202c; line-height: 1.4; padding-bottom: 16px; direction: {{ $isRtl ? 'rtl' : 'ltr' }};" class="darkmode-text">
                                        {{ __('home.hello') }} {{ $user->name }}! &#128075;
                                    </td>
                                </tr>
                            </table>

                            <!-- Message -->
                            <table role="presentation" cellspacing="0" cellpadding="0" border="0" width="100%">
                                <tr>
                                    <td align="{{ $align }}" style="font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif; font-size: 15px; color: #4a5568; line-height: 1.8; padding-bottom: 28px; direction: {{ $isRtl ? 'rtl' : 'ltr' }};" class="darkmode-subtext">
                                        {{ $emailContent }} {{ __('home.your certification code is') }}
                                    </td>
                                </tr>
                            </table>

                            <!-- Certification Card : BEGIN -->
                            <table role="presentation" cellspacing="0" cellpadding="0" border="0" width="100%" style="margin-bottom: 28px;">
                                <tr>
                                    <td style="border-radius: 12px; border: 1px solid #e2e8f0; overflow: hidden;">

                                        <!-- Card top accent -->
                                        <table role="presentation" cellspacing="0" cellpadding="0" border="0" width="100%">
                                            <tr>
                                                <td style="height: 4px; background: linear-gradient(90deg, #00a3c8 0%, #00d4aa 100%); background-color: #00a3c8;"></td>
                                            </tr>
                                        </table>

                                        <!-- Card content -->
                                        <table role="presentation" cellspacing="0" cellpadding="0" border="0" width="100%">
                                            <tr>
                                                <td align="center" style="background-color: #f8fafb; padding: 36px 24px; text-align: center;">

                                                    <!-- Success checkmark -->
                                                    <table role="presentation" cellspacing="0" cellpadding="0" border="0" align="center" style="margin-bottom: 20px;">
                                                        <tr>
                                                            <td align="center" style="width: 56px; height: 56px; border-radius: 50%; background-color: #e6f9f0; text-align: center; vertical-align: middle; font-size: 28px; line-height: 56px;">
                                                                &#9989;
                                                            </td>
                                                        </tr>
                                                    </table>

                                                    <table role="presentation" cellspacing="0" cellpadding="0" border="0" width="100%" style="margin-bottom: 24px;">
                                                        <tr>
                                                            <td align="center" style="font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif; font-size: 14px; color: #718096; line-height: 1.5; padding-bottom: 8px;">
                                                                {{ $isRtl ? 'شهادتك جاهزة للتحقق' : 'Your certificate is ready for verification' }}
                                                            </td>
                                                        </tr>
                                                    </table>

                                                    <!-- CTA Button -->
                                                    <table role="presentation" cellspacing="0" cellpadding="0" border="0" align="center" class="btn-mobile">
                                                        <tr>
                                                            <td align="center" style="border-radius: 50px; background: linear-gradient(135deg, #00a3c8 0%, #0088a8 100%); background-color: #00a3c8;">
                                                                <a href="{{ route('certificate_verfication') }}" target="_blank" style="display: inline-block; background: linear-gradient(135deg, #00a3c8 0%, #0088a8 100%); background-color: #00a3c8; color: #ffffff; font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif; font-size: 15px; font-weight: 600; text-decoration: none; padding: 14px 36px; border-radius: 50px; letter-spacing: 0.3px; mso-padding-alt: 0; text-align: center;">
                                                                    <!--[if mso]>
                                                                    <i style="letter-spacing: 36px; mso-font-width: -100%; mso-text-raise: 26pt;">&nbsp;</i>
                                                                    <![endif]-->
                                                                    <span style="mso-text-raise: 13pt;">{{ __('home.check you certification now') }}</span>
                                                                    <!--[if mso]>
                                                                    <i style="letter-spacing: 36px; mso-font-width: -100%;">&nbsp;</i>
                                                                    <![endif]-->
                                                                </a>
                                                            </td>
                                                        </tr>
                                                    </table>

                                                </td>
                                            </tr>
                                        </table>
                                    </td>
                                </tr>
                            </table>
                            <!-- Certification Card : END -->

                            <!-- Alternative Link : BEGIN -->
                            <table role="presentation" cellspacing="0" cellpadding="0" border="0" width="100%" style="margin-bottom: 24px;">
                                <tr>
                                    <td style="background-color: #f7fafc; border-radius: 8px; padding: 18px 20px; border: 1px solid #edf2f7;">
                                        <table role="presentation" cellspacing="0" cellpadding="0" border="0" width="100%">
                                            <tr>
                                                <td align="{{ $align }}" style="font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif; font-size: 13px; color: #718096; line-height: 1.5; padding-bottom: 10px; direction: {{ $isRtl ? 'rtl' : 'ltr' }};">
                                                    {{ __('home.trouble_clicking_button') }}
                                                </td>
                                            </tr>
                                            <tr>
                                                <td align="{{ $align }}" style="word-break: break-all; direction: ltr;">
                                                    <a href="{{ route('certificate_verfication') }}" style="font-family: 'Courier New', Courier, monospace; font-size: 12px; color: #00a3c8; text-decoration: underline; line-height: 1.5;">{{ route('certificate_verfication') }}</a>
                                                </td>
                                            </tr>
                                        </table>
                                    </td>
                                </tr>
                            </table>
                            <!-- Alternative Link : END -->

                            <!-- Security Notice : BEGIN -->
                            <table role="presentation" cellspacing="0" cellpadding="0" border="0" width="100%">
                                <tr>
                                    <td style="padding: 16px 20px; border-radius: 8px; background-color: #fffbeb; border-{{ $isRtl ? 'right' : 'left' }}: 4px solid #f6ad55;">
                                        <table role="presentation" cellspacing="0" cellpadding="0" border="0" width="100%">
                                            <tr>
                                                <td align="{{ $align }}" style="font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif; font-size: 13px; color: #92400e; line-height: 1.6; direction: {{ $isRtl ? 'rtl' : 'ltr' }};">
                                                    <strong style="color: #b45309;">&#128274; {{ $isRtl ? 'ملاحظة أمنية' : 'Security Note' }}</strong><br>
                                                    {{ $isRtl ? 'إذا لم تطلب هذه الشهادة، يرجى تجاهل هذا البريد الإلكتروني.' : 'If you did not request this certificate, please ignore this email.' }}
                                                </td>
                                            </tr>
                                        </table>
                                    </td>
                                </tr>
                            </table>
                            <!-- Security Notice : END -->

                        </td>
                    </tr>
                    <!-- Body Content : END -->

                    <!-- Divider : BEGIN -->
                    <tr>
                        <td style="background-color: #ffffff;" class="darkmode-bg">
                            <table role="presentation" cellspacing="0" cellpadding="0" border="0" width="85%" align="center">
                                <tr>
                                    <td style="height: 1px; background-color: #edf2f7;"></td>
                                </tr>
                            </table>
                        </td>
                    </tr>
                    <!-- Divider : END -->

                    <!-- Footer : BEGIN -->
                    <tr>
                        <td style="background-color: #ffffff; padding: 28px 36px 32px; border-radius: 0 0 16px 16px;" class="padding-mobile darkmode-bg">

                            <table role="presentation" cellspacing="0" cellpadding="0" border="0" width="100%">
                                <!-- Sent from -->
                                <tr>
                                    <td align="center" style="font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif; font-size: 13px; color: #a0aec0; line-height: 1.6; padding-bottom: 8px;" class="darkmode-subtext">
                                        {{ __('home.sent_from') }}
                                        <strong style="color: #00a3c8;">{{ config('app.name') }}</strong>
                                    </td>
                                </tr>

                                <!-- Website link -->
                                <tr>
                                    <td align="center" style="font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif; font-size: 12px; color: #cbd5e0; line-height: 1.6; padding-bottom: 16px;">
                                        <a href="{{ LaravelLocalization::localizeUrl('/') }}" style="color: #00a3c8; text-decoration: none;">betraining.com.sa</a>
                                    </td>
                                </tr>

                                <!-- Social Links -->
                                <tr>
                                    <td align="center" style="padding-bottom: 16px;">
                                        <table role="presentation" cellspacing="0" cellpadding="0" border="0" align="center">
                                            <tr>
                                                <!-- Twitter/X -->
                                                <td style="padding: 0 8px;">
                                                    <a href="https://x.com/betrainingsa" style="text-decoration: none; color: #a0aec0; font-family: 'Segoe UI', Tahoma, sans-serif; font-size: 20px;">&#120143;</a>
                                                </td>
                                                <!-- Instagram -->
                                                <td style="padding: 0 8px;">
                                                    <a href="https://www.instagram.com/betrainingsa/" style="text-decoration: none; font-size: 20px;">&#128247;</a>
                                                </td>
                                                <!-- LinkedIn -->
                                                <td style="padding: 0 8px;">
                                                    <a href="https://www.linkedin.com/company/betrainingsa" style="text-decoration: none; font-size: 20px;">&#128101;</a>
                                                </td>
                                                <!-- TikTok -->
                                                <td style="padding: 0 8px;">
                                                    <a href="https://www.tiktok.com/@betrainingsa" style="text-decoration: none; font-size: 20px;">&#127916;</a>
                                                </td>
                                            </tr>
                                        </table>
                                    </td>
                                </tr>

                                <!-- Copyright -->
                                <tr>
                                    <td align="center" style="font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif; font-size: 11px; color: #cbd5e0; line-height: 1.6;">
                                        &copy; {{ date('Y') }} {{ config('app.name') }}. {{ $isRtl ? 'جميع الحقوق محفوظة.' : 'All rights reserved.' }}
                                    </td>
                                </tr>
                            </table>

                        </td>
                    </tr>
                    <!-- Footer : END -->

                </table>
            </td>
        </tr>

        <!-- Spacer : BEGIN -->
        <tr>
            <td style="height: 20px; background-color: #f0f4f8;" class="email-bg">&nbsp;</td>
        </tr>
        <!-- Spacer : END -->

    </table>
    <!-- Email Body : END -->

    </div>
</body>
</html>
