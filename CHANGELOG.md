# Changelog

## [4.3.0](https://github.com/City-of-Helsinki/pysakoinnin-sahk-asiointi/compare/pysakoinnin-sahk-asiointi-v4.2.7...pysakoinnin-sahk-asiointi-v4.3.0) (2027-01-02)


### Features

* Add changed_after filter to delivery reports endpoint ([85672b9](https://github.com/City-of-Helsinki/pysakoinnin-sahk-asiointi/commit/85672b9f4c8e6b25e01d097125494eb72e3bf44e))
* Configure DeliveryReport and Message admin views ([2269636](https://github.com/City-of-Helsinki/pysakoinnin-sahk-asiointi/commit/2269636a4c0244e5360e36e640fa6870374e05c8))
* Enable Helsinki Login for Django admin ([e83c884](https://github.com/City-of-Helsinki/pysakoinnin-sahk-asiointi/commit/e83c88499f3a430c782e10cbde3deec71690b910))
* Forward proxy HTTPS protocol header for admin and OIDC ([9f548d7](https://github.com/City-of-Helsinki/pysakoinnin-sahk-asiointi/commit/9f548d78ed7a731c1d4649fc0f16cf77363be806))
* Register User model in Django admin ([8bb919d](https://github.com/City-of-Helsinki/pysakoinnin-sahk-asiointi/commit/8bb919d892b6bbd54d3555a253b60237e683a294))
* Set Django Ninja pagination max limit to 1000 ([fc7172e](https://github.com/City-of-Helsinki/pysakoinnin-sahk-asiointi/commit/fc7172e9f26d46246452ae984488c92585f446de))


### Bug Fixes

* Correct access logs and filter health checks ([adcf405](https://github.com/City-of-Helsinki/pysakoinnin-sahk-asiointi/commit/adcf405748da40a61a0cedc3f1f68c40133dfd4a))
* Update updated_at when marking delivery report as read ([460a512](https://github.com/City-of-Helsinki/pysakoinnin-sahk-asiointi/commit/460a51249e8e049dcc19dd0783b40922b7a32ecd))


### Dependencies

* Bump django from 5.2.17 to 5.2.20 ([2b59f2b](https://github.com/City-of-Helsinki/pysakoinnin-sahk-asiointi/commit/2b59f2b35850ec5e2039e77044c7b2543097d38b))
* Bump sqlparse from 0.6.0 to 0.6.1 ([1924a87](https://github.com/City-of-Helsinki/pysakoinnin-sahk-asiointi/commit/1924a877d6a1f85bc298c743d69186d42eb38a8f))

## [4.2.7](https://github.com/City-of-Helsinki/pysakoinnin-sahk-asiointi/compare/pysakoinnin-sahk-asiointi-v4.2.6...pysakoinnin-sahk-asiointi-v4.2.7) (2026-11-23)


### Dependencies

* Bump dnspython from 2.9.0 to 2.9.2 ([a4c92d6](https://github.com/City-of-Helsinki/pysakoinnin-sahk-asiointi/commit/a4c92d63c18d78744ed9fbb14051d4880b3a5cdc))

## [4.2.6](https://github.com/City-of-Helsinki/pysakoinnin-sahk-asiointi/compare/pysakoinnin-sahk-asiointi-v4.2.5...pysakoinnin-sahk-asiointi-v4.2.6) (2026-11-10)


### Dependencies

* Bump django-helusers from 1.3.0 to 1.3.2 ([a3839a1](https://github.com/City-of-Helsinki/pysakoinnin-sahk-asiointi/commit/a3839a18a3e3d819049631b41968ce8c8b0a1572))
* Bump dnspython from 2.8.0 to 2.9.0 ([0a5d95b](https://github.com/City-of-Helsinki/pysakoinnin-sahk-asiointi/commit/0a5d95be77fa195199420dd13294ce147921d79f))
* Bump oauthlib from 4.0.0 to 4.0.1 ([8c06025](https://github.com/City-of-Helsinki/pysakoinnin-sahk-asiointi/commit/8c06025c0f25ed5f38e7981c25318832c85aefd4))
* Bump social-auth-core from 5.2.0 to 6.2.0 ([c5b1df2](https://github.com/City-of-Helsinki/pysakoinnin-sahk-asiointi/commit/c5b1df2642b6b1887e09ee15c1be851890a64496))

## [4.2.5](https://github.com/City-of-Helsinki/pysakoinnin-sahk-asiointi/compare/pysakoinnin-sahk-asiointi-v4.2.4...pysakoinnin-sahk-asiointi-v4.2.5) (2026-10-23)


### Bug Fixes

* Bump uv version to 0.13.5 ([bb4d044](https://github.com/City-of-Helsinki/pysakoinnin-sahk-asiointi/commit/bb4d04471fef197107019eded8b84701f2d36fa6))


### Dependencies

* Bump certifi to 2026.10.19 ([2d47301](https://github.com/City-of-Helsinki/pysakoinnin-sahk-asiointi/commit/2d473019127258142ea6a9e04011e5b51b4aaefc))

## [4.2.4](https://github.com/City-of-Helsinki/pysakoinnin-sahk-asiointi/compare/pysakoinnin-sahk-asiointi-v4.2.3...pysakoinnin-sahk-asiointi-v4.2.4) (2026-10-13)


### Dependencies

* Bump pyjwt from 2.13.0 to 2.15.0 ([d1c2c69](https://github.com/City-of-Helsinki/pysakoinnin-sahk-asiointi/commit/d1c2c6968335e8e3d29ddb416ba085c67352ba53))
* Bump urllib3 from 2.7.0 to 2.8.0 ([0bada38](https://github.com/City-of-Helsinki/pysakoinnin-sahk-asiointi/commit/0bada385b984d5703ab29cda52a872582d9e86e8))
* Upgrade django-helusers and add social auth dependencies ([6215474](https://github.com/City-of-Helsinki/pysakoinnin-sahk-asiointi/commit/621547473664b5fcc4a4f76dc892a417a0dd7a12))

## [4.2.3](https://github.com/City-of-Helsinki/pysakoinnin-sahk-asiointi/compare/pysakoinnin-sahk-asiointi-v4.2.2...pysakoinnin-sahk-asiointi-v4.2.3) (2026-09-14)


### Bug Fixes

* Capture sentry message when a message exceeds retry time ([3da136c](https://github.com/City-of-Helsinki/pysakoinnin-sahk-asiointi/commit/3da136c67f862e8e23d5c9ecc386c74331668a1d))
* Ignore personal github skills directory ([de62888](https://github.com/City-of-Helsinki/pysakoinnin-sahk-asiointi/commit/de62888413f8f8a1a38a92a0b430118eb86b6dbe))
* Reduce sentry scrubber nesting for maintainability ([68a9258](https://github.com/City-of-Helsinki/pysakoinnin-sahk-asiointi/commit/68a9258521ebe795250be3fa5a9286db6c44b67b))
* Remove useless log when message is sent ([3aca1bf](https://github.com/City-of-Helsinki/pysakoinnin-sahk-asiointi/commit/3aca1bf548eecfee7b0f6edfaf1899b702de2fa0))


### Dependencies

* Bump sqlparse from 0.5.5 to 0.6.0 ([1eb5f44](https://github.com/City-of-Helsinki/pysakoinnin-sahk-asiointi/commit/1eb5f44bdb3f7097841345c0376ddf859b01d69c))

## [4.2.2](https://github.com/City-of-Helsinki/pysakoinnin-sahk-asiointi/compare/pysakoinnin-sahk-asiointi-v4.2.1...pysakoinnin-sahk-asiointi-v4.2.2) (2026-08-14)


### Bug Fixes

* Abort suomifi command calls if feature is disabled ([8ac1f31](https://github.com/City-of-Helsinki/pysakoinnin-sahk-asiointi/commit/8ac1f31e04bee2937eb1424632c3e59c658c6adc))
* **deps:** Replace python-jose with pyjwt via django-helusers upgrade ([871a223](https://github.com/City-of-Helsinki/pysakoinnin-sahk-asiointi/commit/871a22341e207652fab1268c9ffcc52b20a6071e))
* **deps:** Update django-resilient-logger compatibility for v.2.3.0 ([d2252ed](https://github.com/City-of-Helsinki/pysakoinnin-sahk-asiointi/commit/d2252ed4ffbbdf3674d42ab835f21eeff078fd3c))


### Dependencies

* Bump cryptography from 48.0.1 to 50.0.0 ([e52cd6f](https://github.com/City-of-Helsinki/pysakoinnin-sahk-asiointi/commit/e52cd6fe543e888fcfcf74318bbbed08e43163c5))
* Bump django from 5.2.14 to 5.2.15 ([3e1d9e4](https://github.com/City-of-Helsinki/pysakoinnin-sahk-asiointi/commit/3e1d9e419e6ecda70918a4930c146341b395e398))
* Bump django from 5.2.15 to 5.2.16 ([90c7613](https://github.com/City-of-Helsinki/pysakoinnin-sahk-asiointi/commit/90c7613fb1004e44a405a15cabc47219d7a5619f))
* Bump pip from 26.1 to 26.1.2 ([8074a44](https://github.com/City-of-Helsinki/pysakoinnin-sahk-asiointi/commit/8074a44842286314e779b2a8bfbc88a425430fc7))
* Bump pyasn1 from 0.6.3 to 0.6.4 ([c515d93](https://github.com/City-of-Helsinki/pysakoinnin-sahk-asiointi/commit/c515d935e2343d1af9ea4fe8b9bdf3ad9966a4cd))
* Bump setuptools from 80.9.0 to 83.0.0 ([c91d9d2](https://github.com/City-of-Helsinki/pysakoinnin-sahk-asiointi/commit/c91d9d2fcc2068ce8aa37b0eca8bc08bdb0592a2))
* Update pre-commit tool versions ([b9f62be](https://github.com/City-of-Helsinki/pysakoinnin-sahk-asiointi/commit/b9f62be45e5460b111ec74515d680b96813b2c9f))

## [4.2.1](https://github.com/City-of-Helsinki/pysakoinnin-sahk-asiointi/compare/pysakoinnin-sahk-asiointi-v4.2.0...pysakoinnin-sahk-asiointi-v4.2.1) (2026-07-09)


### Bug Fixes

* Add root logger for Django ([8b6ff43](https://github.com/City-of-Helsinki/pysakoinnin-sahk-asiointi/commit/8b6ff4344c8ff17b5c8a9df178f6bd97a3b71e93))

## [4.2.0](https://github.com/City-of-Helsinki/pysakoinnin-sahk-asiointi/compare/pysakoinnin-sahk-asiointi-v4.1.1...pysakoinnin-sahk-asiointi-v4.2.0) (2026-07-07)


### Features

* Log document status changes ([9935171](https://github.com/City-of-Helsinki/pysakoinnin-sahk-asiointi/commit/993517106a44792359d66e2fc5f5a4e09e6ca885))

## [4.1.1](https://github.com/City-of-Helsinki/pysakoinnin-sahk-asiointi/compare/pysakoinnin-sahk-asiointi-v4.1.0...pysakoinnin-sahk-asiointi-v4.1.1) (2026-06-22)


### Dependencies

* Bump cryptography from 46.0.7 to 48.0.1 ([b778d04](https://github.com/City-of-Helsinki/pysakoinnin-sahk-asiointi/commit/b778d04febd83bb6eb4fdcda4e4262b54f3aac55))

## [4.1.0](https://github.com/City-of-Helsinki/pysakoinnin-sahk-asiointi/compare/pysakoinnin-sahk-asiointi-v4.0.0...pysakoinnin-sahk-asiointi-v4.1.0) (2026-06-12)


### Features

* Remove suomi.fi messages from due date extension ([c9f15f0](https://github.com/City-of-Helsinki/pysakoinnin-sahk-asiointi/commit/c9f15f023242ab8ef1fcde86d2eb53303acf88b1))


### Bug Fixes

* Adjust translations and template layout ([6303c22](https://github.com/City-of-Helsinki/pysakoinnin-sahk-asiointi/commit/6303c220d67b91d910ceac22658d26b478e6b9ea))

## [4.0.0](https://github.com/City-of-Helsinki/pysakoinnin-sahk-asiointi/compare/pysakoinnin-sahk-asiointi-v3.6.1...pysakoinnin-sahk-asiointi-v4.0.0) (2026-06-11)


### ⚠ BREAKING CHANGES

* remove sendDecisionViaEService from external API

### Features

* Add line wrapping to message_service plaintext messages ([a5a2d5f](https://github.com/City-of-Helsinki/pysakoinnin-sahk-asiointi/commit/a5a2d5fa704a066699a48b2b47e65e14a9ba6302))
* Configurable status updates ([8e6fd94](https://github.com/City-of-Helsinki/pysakoinnin-sahk-asiointi/commit/8e6fd94d1284efb2e6dde34aec3b91d91dcd617b))
* Remove sendDecisionViaEService from external API ([bf2073a](https://github.com/City-of-Helsinki/pysakoinnin-sahk-asiointi/commit/bf2073a66e9938d940dd411c6a4543a6269ec21e))
* Update message_service templates with new format ([7dd9873](https://github.com/City-of-Helsinki/pysakoinnin-sahk-asiointi/commit/7dd987302fb9fc1268d02ca7b36a9007cc092236))

## [3.6.1](https://github.com/City-of-Helsinki/pysakoinnin-sahk-asiointi/compare/pysakoinnin-sahk-asiointi-v3.6.0...pysakoinnin-sahk-asiointi-v3.6.1) (2026-06-03)


### Dependencies

* Bump idna from 3.11 to 3.15 ([bd48eff](https://github.com/City-of-Helsinki/pysakoinnin-sahk-asiointi/commit/bd48eff224f1dabc4ddf28b3522a9d3e91f7a4cc))
* Bump urllib3 from 2.6.3 to 2.7.0 ([cd24fc9](https://github.com/City-of-Helsinki/pysakoinnin-sahk-asiointi/commit/cd24fc93db15f6d16d3f44309cec99cc325a9dbd))

## [3.6.0](https://github.com/City-of-Helsinki/pysakoinnin-sahk-asiointi/compare/pysakoinnin-sahk-asiointi-v3.5.1...pysakoinnin-sahk-asiointi-v3.6.0) (2026-05-21)


### Features

* Increase gunicorn worker timeout from 30s to 60s ([1d21428](https://github.com/City-of-Helsinki/pysakoinnin-sahk-asiointi/commit/1d2142897643b4eb22577e610e96d7e6d76581fb))

## [3.5.1](https://github.com/City-of-Helsinki/pysakoinnin-sahk-asiointi/compare/pysakoinnin-sahk-asiointi-v3.5.0...pysakoinnin-sahk-asiointi-v3.5.1) (2026-05-11)


### Dependencies

* Bump django from 5.2.13 to 5.2.14 ([93ab465](https://github.com/City-of-Helsinki/pysakoinnin-sahk-asiointi/commit/93ab465af9afff571a9d558126571f9045adc67b))
* Bump pip from 26.0 to 26.1 ([6dd6e31](https://github.com/City-of-Helsinki/pysakoinnin-sahk-asiointi/commit/6dd6e317ab471cf173e5c4744ddca7c3bd3578bc))

## [3.5.0](https://github.com/City-of-Helsinki/pysakoinnin-sahk-asiointi/compare/pysakoinnin-sahk-asiointi-v3.4.1...pysakoinnin-sahk-asiointi-v3.5.0) (2026-04-29)


### Features

* Use django-helsinki-health-endpoints for readiness and healthz ([be1bc0d](https://github.com/City-of-Helsinki/pysakoinnin-sahk-asiointi/commit/be1bc0d1eacf64602527a582ad455efbd1811af2))

## [3.4.1](https://github.com/City-of-Helsinki/pysakoinnin-sahk-asiointi/compare/pysakoinnin-sahk-asiointi-v3.4.0...pysakoinnin-sahk-asiointi-v3.4.1) (2026-04-14)


### Dependencies

* Bump cryptography from 46.0.5 to 46.0.6 ([ef6f062](https://github.com/City-of-Helsinki/pysakoinnin-sahk-asiointi/commit/ef6f062fc3450558e80906dcb5672b5b1b1e4110))
* Bump cryptography from 46.0.6 to 46.0.7 ([c78d8c3](https://github.com/City-of-Helsinki/pysakoinnin-sahk-asiointi/commit/c78d8c33638fe77c5e22fa31662d38ba5dfe24f5))
* Bump django from 5.2.12 to 5.2.13 ([a380ef2](https://github.com/City-of-Helsinki/pysakoinnin-sahk-asiointi/commit/a380ef28f7084b550dac32e9f6eac558e9bea531))
* Bump ecdsa from 0.19.1 to 0.19.2 ([1d83050](https://github.com/City-of-Helsinki/pysakoinnin-sahk-asiointi/commit/1d8305074cdef149483e88b9a40f26586856bf97))
* Bump pygments from 2.19.2 to 2.20.0 ([f75121d](https://github.com/City-of-Helsinki/pysakoinnin-sahk-asiointi/commit/f75121dde366edb5c00b3a1c06929d97f11d6bb3))
* Bump pytest from 8.4.2 to 9.0.3 ([4774cf5](https://github.com/City-of-Helsinki/pysakoinnin-sahk-asiointi/commit/4774cf505cb1270e413a846aef9d36f11b5d8607))
* Bump requests from 2.32.5 to 2.33.1 ([38cf2ab](https://github.com/City-of-Helsinki/pysakoinnin-sahk-asiointi/commit/38cf2abf70bb485a44ae492d5349257b705b320a))
* Bump urllib3 from 2.5.0 to 2.6.3 ([042d0e3](https://github.com/City-of-Helsinki/pysakoinnin-sahk-asiointi/commit/042d0e34bc8c5a64df888003ea7d0a510b089ab6))

## [3.4.0](https://github.com/City-of-Helsinki/pysakoinnin-sahk-asiointi/compare/pysakoinnin-sahk-asiointi-v3.3.1...pysakoinnin-sahk-asiointi-v3.4.0) (2026-03-26)


### Features

* Add id to DeliveryReportSchema ([4108932](https://github.com/City-of-Helsinki/pysakoinnin-sahk-asiointi/commit/4108932c685105f039d2e862862d290b165b0b38))

## [3.3.1](https://github.com/City-of-Helsinki/pysakoinnin-sahk-asiointi/compare/pysakoinnin-sahk-asiointi-v3.3.0...pysakoinnin-sahk-asiointi-v3.3.1) (2026-03-20)


### Dependencies

* Update to django-helsinki-suomifi-messages v1.0.0 ([80ffa5d](https://github.com/City-of-Helsinki/pysakoinnin-sahk-asiointi/commit/80ffa5d1b78a601c6a8bd06d0d154d00818193be))

## [3.3.0](https://github.com/City-of-Helsinki/pysakoinnin-sahk-asiointi/compare/pysakoinnin-sahk-asiointi-v3.2.0...pysakoinnin-sahk-asiointi-v3.3.0) (2026-03-19)


### Features

* Add handling for new suomi.fi client errors ([ca89a13](https://github.com/City-of-Helsinki/pysakoinnin-sahk-asiointi/commit/ca89a13d260e49983f33eb948b4c9b6d4b7bc10b))
* Enforce saveObjection to use authenticated Helsinki profile email ([06e6808](https://github.com/City-of-Helsinki/pysakoinnin-sahk-asiointi/commit/06e6808aa0b495b028589383cae22ba46284a821))

## [3.2.0](https://github.com/City-of-Helsinki/pysakoinnin-sahk-asiointi/compare/pysakoinnin-sahk-asiointi-v3.1.0...pysakoinnin-sahk-asiointi-v3.2.0) (2026-03-18)


### Features

* Add send_messages management command ([0a97e4b](https://github.com/City-of-Helsinki/pysakoinnin-sahk-asiointi/commit/0a97e4bbb7f2a070ffa8e35b018629c27073e85f))
* Make Message.send return boolean indicating success ([9e7da3e](https://github.com/City-of-Helsinki/pysakoinnin-sahk-asiointi/commit/9e7da3e1566a68412f31bd1959d982ce2834f9f5))
* Retrieve_suomifi_read_status command ([c106898](https://github.com/City-of-Helsinki/pysakoinnin-sahk-asiointi/commit/c106898b59bb131f8b9350b40af89e800a030461))


### Bug Fixes

* Handle email send returning zero ([465283f](https://github.com/City-of-Helsinki/pysakoinnin-sahk-asiointi/commit/465283fe8fca84ac568c79c2a60b7541ca91d526))
* Rename send_attempt_count -&gt; send_failure_count ([ae1c5ee](https://github.com/City-of-Helsinki/pysakoinnin-sahk-asiointi/commit/ae1c5ee592c6a84cb4b74e7ef12918653218b630))


### Dependencies

* Bump pyasn1 from 0.6.2 to 0.6.3 ([74d866f](https://github.com/City-of-Helsinki/pysakoinnin-sahk-asiointi/commit/74d866f8b162fc55a8018184fdbcded1c79c3522))

## [3.1.0](https://github.com/City-of-Helsinki/pysakoinnin-sahk-asiointi/compare/pysakoinnin-sahk-asiointi-v3.0.0...pysakoinnin-sahk-asiointi-v3.1.0) (2026-03-13)


### Features

* Add DeliveryReport API view ([0b066f9](https://github.com/City-of-Helsinki/pysakoinnin-sahk-asiointi/commit/0b066f9b2e0e645f8bcae1c2730fa2f5947760a7))
* Add support for sending suomifi messages ([97dbc55](https://github.com/City-of-Helsinki/pysakoinnin-sahk-asiointi/commit/97dbc55798a4cfa365954e33ac2c03c119c46448))


### Bug Fixes

* Improve DeliveryReportSchema type information ([109ed78](https://github.com/City-of-Helsinki/pysakoinnin-sahk-asiointi/commit/109ed78882bcc719efa6c0abd4327f915cfa6e87))
* Improve warning log ([cd11bea](https://github.com/City-of-Helsinki/pysakoinnin-sahk-asiointi/commit/cd11bea0a69262b79020bac297af96158f1b9bd2))
* Make Message.external_id be unique ([33e1284](https://github.com/City-of-Helsinki/pysakoinnin-sahk-asiointi/commit/33e12845e1fef15193d5d6927245e975a5d9abc0))
* Update DeliveryReport status to Failed ([6f77b37](https://github.com/City-of-Helsinki/pysakoinnin-sahk-asiointi/commit/6f77b371dc59364f56ee9d9a2a1d0dde391f67ce))

## [3.0.0](https://github.com/City-of-Helsinki/pysakoinnin-sahk-asiointi/compare/pysakoinnin-sahk-asiointi-v2.6.1...pysakoinnin-sahk-asiointi-v3.0.0) (2026-03-10)


### ⚠ BREAKING CHANGES

* remove obsolete AuditLog model

### Features

* Add command for checking stale messages ([4331a4d](https://github.com/City-of-Helsinki/pysakoinnin-sahk-asiointi/commit/4331a4dd397d5e50e2a6603f01a2f4d2f27e6788))
* Remove obsolete AuditLog model ([deacd7e](https://github.com/City-of-Helsinki/pysakoinnin-sahk-asiointi/commit/deacd7efc3bcd5b6d4ec65fd16adb47a3f2d4f3d))


### Dependencies

* Bump django from 5.2.11 to 5.2.12 ([38da433](https://github.com/City-of-Helsinki/pysakoinnin-sahk-asiointi/commit/38da433bf9b1cc4361c0d9d8b52c00b70c0f7ee3))
* Bump sqlparse from 0.5.3 to 0.5.4 ([36cc59f](https://github.com/City-of-Helsinki/pysakoinnin-sahk-asiointi/commit/36cc59f2b2e72d1d536e9e67db6cdf1611850d8e))

## [2.6.1](https://github.com/City-of-Helsinki/pysakoinnin-sahk-asiointi/compare/pysakoinnin-sahk-asiointi-v2.6.0...pysakoinnin-sahk-asiointi-v2.6.1) (2026-02-11)


### Dependencies

* Bump cryptography from 46.0.3 to 46.0.5 ([ba42ff5](https://github.com/City-of-Helsinki/pysakoinnin-sahk-asiointi/commit/ba42ff5c7fef56efcd5e62391ff52e13004fb25c))

## [2.6.0](https://github.com/City-of-Helsinki/pysakoinnin-sahk-asiointi/compare/pysakoinnin-sahk-asiointi-v2.5.3...pysakoinnin-sahk-asiointi-v2.6.0) (2026-02-09)


### Features

* Add json application logging to gunicorn ([595bc9f](https://github.com/City-of-Helsinki/pysakoinnin-sahk-asiointi/commit/595bc9fa63c5facd52e81705050bdaf9f8b30f47))
* Allow dynamic sentry trace ignore paths ([b51b0fc](https://github.com/City-of-Helsinki/pysakoinnin-sahk-asiointi/commit/b51b0fc0e2442d278b6a150ad2a67f6db792fa87))
* Change audit log to use resilient logger ([9235906](https://github.com/City-of-Helsinki/pysakoinnin-sahk-asiointi/commit/9235906ef7a8a9e6f6d5879fc6c0d85d4fb53558))


### Bug Fixes

* Change audit log environment variable audit_log_env ([297734d](https://github.com/City-of-Helsinki/pysakoinnin-sahk-asiointi/commit/297734df3da615d8494cef993b54fcd7c986bfdb))
* Refactor pipelines ([#239](https://github.com/City-of-Helsinki/pysakoinnin-sahk-asiointi/issues/239)) ([b64bd72](https://github.com/City-of-Helsinki/pysakoinnin-sahk-asiointi/commit/b64bd72ed7e771e5908e33d84df654e5f5213db2))


### Dependencies

* Add django logger extra ([4f88763](https://github.com/City-of-Helsinki/pysakoinnin-sahk-asiointi/commit/4f88763846f4bb3e82f03f43b2b9ecf0160994f2))
* Add resilient logger dependency ([297bc1d](https://github.com/City-of-Helsinki/pysakoinnin-sahk-asiointi/commit/297bc1da6b6acf6e644ec386726556be9b4ef1e4))
* Bump django from 5.2.9 to 5.2.11 ([887bad4](https://github.com/City-of-Helsinki/pysakoinnin-sahk-asiointi/commit/887bad44f253fa1f27757fd591b807ddfb0c38c0))
* Bump pip from 25.3 to 26.0 ([fe52d6a](https://github.com/City-of-Helsinki/pysakoinnin-sahk-asiointi/commit/fe52d6ad9cfcea5ba4feadc0687644e94f160785))
* Bump pyasn1 from 0.6.1 to 0.6.2 ([f9a94e2](https://github.com/City-of-Helsinki/pysakoinnin-sahk-asiointi/commit/f9a94e2e3bdb60a73c80fdf76dc115c32c67808b))
* Bump wheel from 0.45.1 to 0.46.2 ([42223f8](https://github.com/City-of-Helsinki/pysakoinnin-sahk-asiointi/commit/42223f81f4e3adfe3029fad08b6257c4eb0bbd24))

## [2.5.3](https://github.com/City-of-Helsinki/pysakoinnin-sahk-asiointi/compare/pysakoinnin-sahk-asiointi-v2.5.2...pysakoinnin-sahk-asiointi-v2.5.3) (2025-12-04)


### Dependencies

* Bump django from 5.2.8 to 5.2.9 ([1fe2051](https://github.com/City-of-Helsinki/pysakoinnin-sahk-asiointi/commit/1fe20515ad0f3bc003f6392a16c0fbc90ee54ded))

## [2.5.2](https://github.com/City-of-Helsinki/pysakoinnin-sahk-asiointi/compare/pysakoinnin-sahk-asiointi-v2.5.1...pysakoinnin-sahk-asiointi-v2.5.2) (2025-11-27)


### Dependencies

* Bump django from 5.2.7 to 5.2.8 ([d7bbf32](https://github.com/City-of-Helsinki/pysakoinnin-sahk-asiointi/commit/d7bbf32fbc929cc5fa24199170080c78b57f13a2))

## [2.5.1](https://github.com/City-of-Helsinki/pysakoinnin-sahk-asiointi/compare/pysakoinnin-sahk-asiointi-v2.5.0...pysakoinnin-sahk-asiointi-v2.5.1) (2025-11-03)


### Bug Fixes

* Remove dueDate from FoulRequestMetadata ([9b925f3](https://github.com/City-of-Helsinki/pysakoinnin-sahk-asiointi/commit/9b925f3dbd9b87503c4fb99da7bafeaa095e3a56))


### Dependencies

* Bump pip from 25.2 to 25.3 ([e1260be](https://github.com/City-of-Helsinki/pysakoinnin-sahk-asiointi/commit/e1260be09f8feaeb0b2f042b8de312dbd6e66807))

## [2.5.0](https://github.com/City-of-Helsinki/pysakoinnin-sahk-asiointi/compare/pysakoinnin-sahk-asiointi-v2.4.0...pysakoinnin-sahk-asiointi-v2.5.0) (2025-10-24)


### Features

* **sentry:** Update sentry configuration ([3cc636d](https://github.com/City-of-Helsinki/pysakoinnin-sahk-asiointi/commit/3cc636d53d97cebb32c108abc77d802cad4a7de8))


### Bug Fixes

* Disable mailer lockfile ([114eea8](https://github.com/City-of-Helsinki/pysakoinnin-sahk-asiointi/commit/114eea8cf2072e8779d8eb919dd6b206494355e3))


### Dependencies

* Bump sentry-sdk from 2.39.0 to 2.42.0 ([a19127e](https://github.com/City-of-Helsinki/pysakoinnin-sahk-asiointi/commit/a19127ebe6ee1246bb4d5e8b0bdc071d057cb76e))

## [2.4.0](https://github.com/City-of-Helsinki/pysakoinnin-sahk-asiointi/compare/pysakoinnin-sahk-asiointi-v2.3.0...pysakoinnin-sahk-asiointi-v2.4.0) (2025-10-16)


### Features

* Add CSP ([41d657a](https://github.com/City-of-Helsinki/pysakoinnin-sahk-asiointi/commit/41d657ab9400526ccba35a845c1352812d94d818))
* Add retry_deferred_low management command ([c72a086](https://github.com/City-of-Helsinki/pysakoinnin-sahk-asiointi/commit/c72a0866de708f3552ba733cdc0caf7a277f305e))
* Expect Objection.email to be an email ([f7c8280](https://github.com/City-of-Helsinki/pysakoinnin-sahk-asiointi/commit/f7c8280cd7f1f6a7e8f7dcb97877908c9688ea3a))
* ExtendDueDate.metadata has required fields ([50dcd15](https://github.com/City-of-Helsinki/pysakoinnin-sahk-asiointi/commit/50dcd15670ebd46293759cde3375b9c407462340))


### Bug Fixes

* Check attachment existense before iterating them ([fcf4258](https://github.com/City-of-Helsinki/pysakoinnin-sahk-asiointi/commit/fcf4258587bac14a8b0c981a25fc3842508988dc))
* Define return values for optional fields ([72baa3b](https://github.com/City-of-Helsinki/pysakoinnin-sahk-asiointi/commit/72baa3b570f2249839b3c14b8a336e043c69faa3))
* Properly raise errors for setDocumentStatus endpoint ([d38efc7](https://github.com/City-of-Helsinki/pysakoinnin-sahk-asiointi/commit/d38efc7d6325ebb4350b11e95798ed8f6accfdbd))
* Readiness and health endpoints ([ff507dd](https://github.com/City-of-Helsinki/pysakoinnin-sahk-asiointi/commit/ff507ddbb70ee6305d4c984771a1252f81870c1e))
* Resolve build error when installing python modules ([69738e1](https://github.com/City-of-Helsinki/pysakoinnin-sahk-asiointi/commit/69738e18b76b3caccd125aa1e96e6bb40deea4ba))
* Support CORS_ALLOWED_ORIGIN_REGEXES ([4d5f019](https://github.com/City-of-Helsinki/pysakoinnin-sahk-asiointi/commit/4d5f019c8a68d26fa92845584169381c1c1f8350))
* Use logger in sentry_scrubber ([1f50cf9](https://github.com/City-of-Helsinki/pysakoinnin-sahk-asiointi/commit/1f50cf98e90d5381b9df8065e9116b3f7be8f824))


### Dependencies

* Add email-validator as a requirement ([15f5795](https://github.com/City-of-Helsinki/pysakoinnin-sahk-asiointi/commit/15f5795f8ae3e79dd3cad08a315010bb9a811a58))
* Add ipython and pip-tools, remove ruff ([fc1f2ce](https://github.com/City-of-Helsinki/pysakoinnin-sahk-asiointi/commit/fc1f2ce7031d259f5586c2a4801c612da7e2dbe3))
* Add syrupy to dev requirements ([7add9fc](https://github.com/City-of-Helsinki/pysakoinnin-sahk-asiointi/commit/7add9fcc8bb0d70d271b5402513b793d79d88696))
* Upgrade to django 5.2 ([81e4c6f](https://github.com/City-of-Helsinki/pysakoinnin-sahk-asiointi/commit/81e4c6f9b8a97fe86df74b573f00f126815bd90e))

## [2.3.0](https://github.com/City-of-Helsinki/pysakoinnin-sahk-asiointi/compare/pysakoinnin-sahk-asiointi-v2.2.1...pysakoinnin-sahk-asiointi-v2.3.0) (2025-09-12)


### Features

* Use default email address in outgoing mails ([5febf39](https://github.com/City-of-Helsinki/pysakoinnin-sahk-asiointi/commit/5febf394eb8e77bc0bbbf377926c5193340dc649))

## [2.2.1](https://github.com/City-of-Helsinki/pysakoinnin-sahk-asiointi/compare/pysakoinnin-sahk-asiointi-v2.2.0...pysakoinnin-sahk-asiointi-v2.2.1) (2025-09-10)


### Dependencies

* Bump django from 4.2.23 to 4.2.24 ([4e7bc6b](https://github.com/City-of-Helsinki/pysakoinnin-sahk-asiointi/commit/4e7bc6b75419fc80045291188d1dda5839af9cb2))
* Use psycopg-c ([2c6d304](https://github.com/City-of-Helsinki/pysakoinnin-sahk-asiointi/commit/2c6d304a870ebb5406361a000c3b34edb3323b4a))

## [2.2.0](https://github.com/City-of-Helsinki/pysakoinnin-sahk-asiointi/compare/pysakoinnin-sahk-asiointi-v2.1.1...pysakoinnin-sahk-asiointi-v2.2.0) (2025-09-01)


### Features

* Change default email address ([d7f30ab](https://github.com/City-of-Helsinki/pysakoinnin-sahk-asiointi/commit/d7f30abc528021345b5523d82994a42dc0360e8a))

## [2.1.1](https://github.com/City-of-Helsinki/pysakoinnin-sahk-asiointi/compare/pysakoinnin-sahk-asiointi-v2.1.0...pysakoinnin-sahk-asiointi-v2.1.1) (2025-09-01)


### Dependencies

* Upgrade to python 3.12 ([9f070f3](https://github.com/City-of-Helsinki/pysakoinnin-sahk-asiointi/commit/9f070f3890cdda597bc6f99b3a76359733e1fcbd))

## [2.1.0](https://github.com/City-of-Helsinki/pysakoinnin-sahk-asiointi/compare/pysakoinnin-sahk-asiointi-v2.0.0...pysakoinnin-sahk-asiointi-v2.1.0) (2025-07-03)


### Features

* Allow OUTGOING_REQUEST_TIMEOUT read from env ([22d7084](https://github.com/City-of-Helsinki/pysakoinnin-sahk-asiointi/commit/22d7084fed5bc5cc7d6177645cc0328dc5c76e77))


### Bug Fixes

* Increase outgoing request timeout ([3c9c47b](https://github.com/City-of-Helsinki/pysakoinnin-sahk-asiointi/commit/3c9c47bfececf8db568048257c3ca628a34704a6))

## [2.0.0](https://github.com/City-of-Helsinki/pysakoinnin-sahk-asiointi/compare/pysakoinnin-sahk-asiointi-v1.1.6...pysakoinnin-sahk-asiointi-v2.0.0) (2025-06-25)


### ⚠ BREAKING CHANGES

* remove getDocumentByTransactionId endpoint

### Features

* Improve Gunicorn settings ([08eec4c](https://github.com/City-of-Helsinki/pysakoinnin-sahk-asiointi/commit/08eec4ca980768e60b0913bed7a8c74593d23eac))


### Bug Fixes

* Remove getDocumentByTransactionId endpoint ([bafce9a](https://github.com/City-of-Helsinki/pysakoinnin-sahk-asiointi/commit/bafce9a45dbcb28c17c277c0671e9cfd0a3bc835))

## [1.1.6](https://github.com/City-of-Helsinki/pysakoinnin-sahk-asiointi/compare/pysakoinnin-sahk-asiointi-v1.1.5...pysakoinnin-sahk-asiointi-v1.1.6) (2025-06-11)


### Dependencies

* Bump django 4.2.22 -&gt; 4.2.23, requests 2.32.3 -> 2.32.4 ([f274641](https://github.com/City-of-Helsinki/pysakoinnin-sahk-asiointi/commit/f274641a52b0bc77ed0fc7f394de30b53fda31f3))

## [1.1.5](https://github.com/City-of-Helsinki/pysakoinnin-sahk-asiointi/compare/pysakoinnin-sahk-asiointi-v1.1.4...pysakoinnin-sahk-asiointi-v1.1.5) (2025-06-10)


### Dependencies

* Bump django from 4.2.21 to 4.2.22 ([e5c23ba](https://github.com/City-of-Helsinki/pysakoinnin-sahk-asiointi/commit/e5c23baa5d34cb8633341f66d7b5b85c0c91574c))

## [1.1.4](https://github.com/City-of-Helsinki/pysakoinnin-sahk-asiointi/compare/pysakoinnin-sahk-asiointi-v1.1.3...pysakoinnin-sahk-asiointi-v1.1.4) (2025-05-13)


### Dependencies

* Bump django from 4.2.20 to 4.2.21 ([7954f54](https://github.com/City-of-Helsinki/pysakoinnin-sahk-asiointi/commit/7954f540be39d059130eec4feb3975849d8bbb98))

## [1.1.3](https://github.com/City-of-Helsinki/pysakoinnin-sahk-asiointi/compare/pysakoinnin-sahk-asiointi-v1.1.2...pysakoinnin-sahk-asiointi-v1.1.3) (2025-04-24)


### Dependencies

* Bump gunicorn from 22.0.0 to 23.0.0 ([7d76e55](https://github.com/City-of-Helsinki/pysakoinnin-sahk-asiointi/commit/7d76e55cef04c58815e06e0556ae9d6e09b6dd1e))

## [1.1.2](https://github.com/City-of-Helsinki/pysakoinnin-sahk-asiointi/compare/pysakoinnin-sahk-asiointi-v1.1.1...pysakoinnin-sahk-asiointi-v1.1.2) (2025-03-07)


### Bug Fixes

* Constant condition in _get_operation_name ([f3707a7](https://github.com/City-of-Helsinki/pysakoinnin-sahk-asiointi/commit/f3707a7eae0753579f7eac3b57ddb2ad68b8b992))


### Dependencies

* Bump cryptography from 43.0.1 to 44.0.1 ([2eb33f0](https://github.com/City-of-Helsinki/pysakoinnin-sahk-asiointi/commit/2eb33f0e8d8a0e95d15bb61fcb406b39302833d0))
* Bump django from 4.2.17 to 4.2.20 ([fd1f869](https://github.com/City-of-Helsinki/pysakoinnin-sahk-asiointi/commit/fd1f8699f6cc6d3e3857f97e8cf98fdf497d38d9))
* Bump python-jose from 3.3.0 to 3.4.0 ([bccf71e](https://github.com/City-of-Helsinki/pysakoinnin-sahk-asiointi/commit/bccf71e73b4d0382efd4d0ec42dc5e0236027d25))

## [1.1.1](https://github.com/City-of-Helsinki/pysakoinnin-sahk-asiointi/compare/pysakoinnin-sahk-asiointi-v1.1.0...pysakoinnin-sahk-asiointi-v1.1.1) (2024-12-17)


### Bug Fixes

* Add 'httplib_request_kw' to sentry scrublist ([f0bf81f](https://github.com/City-of-Helsinki/pysakoinnin-sahk-asiointi/commit/f0bf81fa85ffe5cc20980038b85857627719677c))
* Make GDPR api more compliant with standard ([8cf6957](https://github.com/City-of-Helsinki/pysakoinnin-sahk-asiointi/commit/8cf69573cb00dcb6d51b5df11b7dd26748eb0fc3))
* Sentry scrub recursively and deny "request" and "body" ([124a7ea](https://github.com/City-of-Helsinki/pysakoinnin-sahk-asiointi/commit/124a7ea96a8dcdaec4693e422a649aa1f134300c))
* Support lists in token auth settings ([149adf2](https://github.com/City-of-Helsinki/pysakoinnin-sahk-asiointi/commit/149adf20f3160b98c70ad13b503ef8c28559c2f3))


### Dependencies

* Bump django from 4.2.16 to 4.2.17 ([029bebf](https://github.com/City-of-Helsinki/pysakoinnin-sahk-asiointi/commit/029bebfa8d40f3118ecabfbaa08029ed29b5d0aa))

## [1.1.0](https://github.com/City-of-Helsinki/pysakoinnin-sahk-asiointi/compare/pysakoinnin-sahk-asiointi-v1.0.4...pysakoinnin-sahk-asiointi-v1.1.0) (2024-10-08)


### Features

* Add django-heluser's back-channel logout ([62b7004](https://github.com/City-of-Helsinki/pysakoinnin-sahk-asiointi/commit/62b7004166b57b363f897794a976f8e43b9ee13c))
* Add timeout to all requests ([c6541b8](https://github.com/City-of-Helsinki/pysakoinnin-sahk-asiointi/commit/c6541b84098cad98f07d7862708cefccfa47f16d))
* Add timeout to virus scanning request ([2c2d044](https://github.com/City-of-Helsinki/pysakoinnin-sahk-asiointi/commit/2c2d044fe20e2b5c46f745535eeef93975c3e2b1))
* **settings:** Use DATABASE_PASSWORD if present in env ([401128b](https://github.com/City-of-Helsinki/pysakoinnin-sahk-asiointi/commit/401128bb126580072972d3668366def2c3b13627))
* Strip api parameter values ([88154c5](https://github.com/City-of-Helsinki/pysakoinnin-sahk-asiointi/commit/88154c5cbc141668e63663dee7e88bf3f71d888d))


### Dependencies

* Bump requirements with security fixes ([15f4e88](https://github.com/City-of-Helsinki/pysakoinnin-sahk-asiointi/commit/15f4e888266381ab8425df525c0276bbfda084f3))
* Bump urllib3 from 2.2.1 to 2.2.2 ([b82346b](https://github.com/City-of-Helsinki/pysakoinnin-sahk-asiointi/commit/b82346b68e86667cc9258f0e636ff1da19ba4338))

## [1.0.4](https://github.com/City-of-Helsinki/pysakoinnin-sahk-asiointi/compare/pysakoinnin-sahk-asiointi-v1.0.3...pysakoinnin-sahk-asiointi-v1.0.4) (2024-06-19)


### Bug Fixes

* Downgrade django-ninja to v0.x ([3509812](https://github.com/City-of-Helsinki/pysakoinnin-sahk-asiointi/commit/3509812568f7ee27f85ce29539e24bd349e88341))


### Dependencies

* Upgrade requests to v2.32.3 ([0b27853](https://github.com/City-of-Helsinki/pysakoinnin-sahk-asiointi/commit/0b278538a7e17869f80912d9c34e932acef7a057))

## [1.0.3](https://github.com/City-of-Helsinki/pysakoinnin-sahk-asiointi/compare/pysakoinnin-sahk-asiointi-v1.0.2...pysakoinnin-sahk-asiointi-v1.0.3) (2024-06-13)


### Dependencies

* Upgrade dependencies ([dd21336](https://github.com/City-of-Helsinki/pysakoinnin-sahk-asiointi/commit/dd213360af1c36dad9ed83c12eb5629dc2bc8953))
* Upgrade Django and other dependencies ([576f423](https://github.com/City-of-Helsinki/pysakoinnin-sahk-asiointi/commit/576f423b58bcf7520ce975b478f85a62811b55f1))

## [1.0.2](https://github.com/City-of-Helsinki/pysakoinnin-sahk-asiointi/compare/pysakoinnin-sahk-asiointi-v1.0.1...pysakoinnin-sahk-asiointi-v1.0.2) (2024-04-10)


### Bug Fixes

* Add missing commas to sentry deny list ([8e27dcc](https://github.com/City-of-Helsinki/pysakoinnin-sahk-asiointi/commit/8e27dccda6e3651f3c576bea6ecf36e3d0482c4c))
