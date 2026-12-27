---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Self-serve signup
  onboarding: self-serve
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - rate-limits
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: listed
    mcp_server: platform
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: false
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 35.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 7
  human_in_the_loop: 0
  name: Abstract API Agentic Access
  operation_count: 25
  slug: abstract-api-agentic-access
  summary_line: 25 operations · 7 acting
api_count: 13
apis:
- baseURL: https://vat.abstractapi.com/v1/
  baseurl_source: declared
  description: VAT number validation and rate lookup
  name: Abstract API VAT Validation API
  phrasing_intents:
  - id: validateVATNumber
    intent: Validate a VAT number and company
    question: Is this VAT number valid and which company does it belong to?
  - id: getVATRates
    intent: Look up a country's VAT rates
    question: What VAT rates apply in a given country?
  - id: calculateVAT
    intent: Calculate VAT-inclusive or VAT-exclusive price
    question: How much is a given amount including VAT in a country?
  phrasing_ops: 3
  slug: abstract-api-vat-validation-api
- baseURL: https://avatars.abstractapi.com/v1/
  baseurl_source: declared
  description: The Abstract Avatars API API from Abstract API — 1 operation(s) for abstract avatars api.
  name: Abstract API Abstract Avatars API
  phrasing_intents:
  - id: getAvatar
    intent: Generate an avatar image from a name
    question: How do I get a square avatar image with someone's initials?
  - id: postAvatar
    intent: Generate an avatar image from a name (POST)
    question: Can I send the name in a POST body instead of the query string?
  phrasing_ops: 2
  slug: abstract-api-abstract-avatars-api-api
- baseURL: https://vat.abstractapi.com/v1
  baseurl_source: contract
  description: The Calculate API from Abstract API — 1 operation(s) for calculate.
  name: Abstract API Calculate API
  phrasing_intents:
  - id: getCalculateVat
    intent: Calculate VAT for an amount (GET)
    question: How much VAT applies to a price in a given country?
  - id: postCalculateVat
    intent: Calculate VAT for an amount (POST)
    question: Can I send VAT calculation parameters in a JSON body?
  phrasing_ops: 2
  slug: abstract-api-calculate-api
- baseURL: https://vat.abstractapi.com/v1
  baseurl_source: contract
  conformant_ops: 1
  description: The Categories API from Abstract API — 1 operation(s) for categories.
  name: Abstract API Categories API
  phrasing_intents:
  - id: getVatCategories
    intent: List VAT rates and categories for a country
    question: What VAT rates apply in a given country?
  - id: postVatCategories
    intent: List VAT rates and categories for a country (POST)
    question: Can I POST the country code to get VAT categories?
  phrasing_ops: 2
  slug: abstract-api-categories-api
- baseURL: https://exchange-rates.abstractapi.com/v1
  baseurl_source: contract
  description: The Convert API from Abstract API — 1 operation(s) for convert.
  name: Abstract API Convert API
  phrasing_intents:
  - id: getConvertExchangeRate
    intent: Convert an amount between currencies
    question: How many US dollars is 100 euros worth today?
  - id: postConvertExchangeRate
    intent: Convert an amount between currencies (POST)
    question: Can I send a currency conversion request in a JSON body?
  phrasing_ops: 2
  slug: abstract-api-convert-api
- baseURL: https://timezone.abstractapi.com/v1
  baseurl_source: contract
  description: The Convert Time API from Abstract API — 1 operation(s) for convert time.
  name: Abstract API Convert Time API
  phrasing_intents:
  - id: getConvertTime
    intent: Convert a time between two locations (GET)
    question: What time is it in Paris right now compared with New York?
  - id: postConvertTime
    intent: Convert a time between two locations (POST)
    question: Can I post a time conversion request instead of using query parameters?
  phrasing_ops: 2
  slug: abstract-api-convert-time-api
- baseURL: https://timezone.abstractapi.com/v1
  baseurl_source: contract
  description: The Current Time API from Abstract API — 1 operation(s) for current time.
  name: Abstract API Current Time API
  phrasing_intents:
  - id: getCurrentTime
    intent: Get the current time and timezone for a location
    question: What time is it right now in a city or country?
  - id: postCurrentTime
    intent: Get the current time and timezone for a location (POST)
    question: Can I send a location in a JSON body to get its current time?
  phrasing_ops: 2
  slug: abstract-api-current-time-api
- baseURL: https://exchange-rates.abstractapi.com/v1
  baseurl_source: contract
  description: The Historical API from Abstract API — 1 operation(s) for historical.
  name: Abstract API Historical API
  phrasing_intents:
  - id: getHistoricalExchangeRates
    intent: Get historical exchange rates for a base currency
    question: What were the exchange rates for USD on a past date?
  - id: postHistoricalExchangeRates
    intent: Get historical exchange rates via POST
    question: Can I send a historical rate request in a JSON body?
  phrasing_ops: 2
  slug: abstract-api-historical-api
- baseURL: https://exchange-rates.abstractapi.com/v1
  baseurl_source: contract
  description: The Live API from Abstract API — 1 operation(s) for live.
  name: Abstract API Live API
  phrasing_intents:
  - id: getLiveExchangeRates
    intent: Get live exchange rates for a base currency
    question: What is the latest exchange rate from USD to EUR?
  - id: postLiveExchangeRates
    intent: Post a base currency for live exchange rates
    question: Can I send a base currency in a JSON body to get live rates?
  phrasing_ops: 2
  slug: abstract-api-live-api
- baseURL: https://images.abstractapi.com/v1
  baseurl_source: contract
  description: The Upload API from Abstract API — 1 operation(s) for upload.
  name: Abstract API Upload API
  phrasing_intents:
  - id: getImageUploadOptions
    intent: Get image upload processing options
    question: What compression and quality options does the image upload endpoint accept?
  - id: postImageUpload
    intent: Compress, convert and resize an uploaded image
    question: How do I compress and resize an image in one upload request?
  phrasing_ops: 2
  slug: abstract-api-upload-api
- baseURL: https://images.abstractapi.com/v1
  baseurl_source: contract
  description: The Url API from Abstract API — 1 operation(s) for url.
  name: Abstract API URL API
  phrasing_intents:
  - id: getImageFromUrl
    intent: Compress and convert an image from a URL
    question: How do I compress an image hosted on a public URL?
  - id: postImageFromUrl
    intent: Resize, compress and convert an image from a URL
    question: How do I resize an image from a URL in one request?
  phrasing_ops: 2
  slug: abstract-api-url-api
- baseURL: https://vat.abstractapi.com/v1
  baseurl_source: contract
  description: The Validate API from Abstract API — 1 operation(s) for validate.
  name: Abstract API Validate API
  phrasing_intents:
  - id: getValidateVat
    intent: Validate a VAT number
    question: Is this VAT number valid?
  - id: postValidateVat
    intent: Validate a VAT number (POST)
    question: Can I send a VAT number to validate in a POST body?
  phrasing_ops: 2
  slug: abstract-api-validate-api
arazzos:
- description: Enrich a company by domain, screenshot its site, and generate a name avatar.
  name: Abstract API Company Enrichment to Screenshot and Avatar
  slug: abstract-api-company-to-screenshot-and-avatar-workflow
- description: Read the live rate, convert an amount, and compare against a historical rate.
  name: Abstract API Live Exchange Rate and Conversion
  slug: abstract-api-currency-live-and-convert-workflow
- description: Validate an email address, then enrich the company behind its domain.
  name: Abstract API Email to Company Enrichment
  slug: abstract-api-email-to-company-enrichment-workflow
- description: Validate an IBAN, then enrich the company it belongs to for a KYB check.
  name: Abstract API IBAN and Company Verification
  slug: abstract-api-iban-and-company-verification-workflow
- description: Geolocate an IP, read its local currency, then convert a price into it.
  name: Abstract API IP Geolocation to Currency Conversion
  slug: abstract-api-ip-geolocation-to-currency-conversion-workflow
- description: Geolocate an IP, get its local time, and list the country's public holidays.
  name: Abstract API IP Geolocation to Timezone and Holidays
  slug: abstract-api-ip-geolocation-to-timezone-holidays-workflow
- description: Screen an IP for VPN/proxy/Tor risk, then geolocate clean traffic.
  name: Abstract API IP Security and Geolocation
  slug: abstract-api-ip-security-and-geolocation-workflow
- description: Validate a phone number, then resolve the local time of its region.
  name: Abstract API Phone Validation to Local Time
  slug: abstract-api-phone-to-timezone-workflow
- description: Capture a website screenshot, scrape its HTML, then optimize an image asset.
  name: Abstract API Screenshot, Scrape, and Image Processing
  slug: abstract-api-screenshot-scrape-and-process-workflow
- description: Validate a VAT number, fetch its country rates, then calculate VAT on an amount.
  name: Abstract API VAT Validation to Rates and Calculation
  slug: abstract-api-vat-validation-to-rates-and-calculation-workflow
artifact_total: 230
collections:
- collection_type: postman
  name: Abstract API - Avatars API
  slug: postman-abstract-api-avatars
- collection_type: postman
  name: Abstract API - Company Enrichment API
  slug: postman-abstract-api-company-enrichment
- collection_type: postman
  name: Abstract API - Email Reputation API
  slug: postman-abstract-api-email-reputation
- collection_type: postman
  name: Abstract API - Exchange Rates API
  slug: postman-abstract-api-exchange-rates
- collection_type: postman
  name: Abstract API - IBAN Validation API
  slug: postman-abstract-api-iban-validation
- collection_type: postman
  name: Abstract API - Image Processing API
  slug: postman-abstract-api-image-processing
- collection_type: postman
  name: Abstract API - IP Geolocation API
  slug: postman-abstract-api-ip-geolocation
- collection_type: postman
  name: Abstract API - IP Intelligence API
  slug: postman-abstract-api-ip-intelligence
- collection_type: postman
  name: Abstract API - Phone Intelligence API
  slug: postman-abstract-api-phone-intelligence
- collection_type: postman
  name: Abstract API - Public Holidays API
  slug: postman-abstract-api-public-holidays
- collection_type: postman
  name: Abstract API - Timezone API
  slug: postman-abstract-api-timezones
- collection_type: postman
  name: Abstract API - VAT Validation API
  slug: postman-abstract-api-vat-validation
- collection_type: postman
  name: Abstract API - Web Scraping API
  slug: postman-abstract-api-web-scraping
- collection_type: postman
  name: Abstract API - Website Screenshot API
  slug: postman-abstract-api-website-screenshot
- collection_type: open
  name: Abstract API Avatars API
  slug: open-abstract-api-avatars-api
- collection_type: open
  name: Abstract API Avatars Company Enrichment API
  slug: open-abstract-api-company-enrichment-api
- collection_type: open
  name: Abstract API Avatars Email Reputation API
  slug: open-abstract-api-email-reputation-api
- collection_type: open
  name: Abstract API Avatars Exchange Rates API
  slug: open-abstract-api-exchange-rates-api
- collection_type: open
  name: Abstract API Avatars IBAN Validation API
  slug: open-abstract-api-iban-validation-api
- collection_type: open
  name: Abstract API Avatars Image Processing API
  slug: open-abstract-api-image-processing-api
- collection_type: open
  name: Abstract API Avatars IP Geolocation API
  slug: open-abstract-api-ip-geolocation-api
- collection_type: open
  name: Abstract API Avatars IP Intelligence API
  slug: open-abstract-api-ip-intelligence-api
- collection_type: open
  name: Abstract API Avatars Phone Intelligence API
  slug: open-abstract-api-phone-intelligence-api
- collection_type: open
  name: Abstract API Avatars Public Holidays API
  slug: open-abstract-api-public-holidays-api
- collection_type: open
  name: Abstract API Avatars Timezones API
  slug: open-abstract-api-timezones-api
- collection_type: open
  name: Abstract API Avatars VAT Validation API
  slug: open-abstract-api-vat-validation-api
- collection_type: open
  name: Abstract API Avatars Web Scraping API
  slug: open-abstract-api-web-scraping-api
- collection_type: open
  name: Abstract API Avatars Website Screenshot API
  slug: open-abstract-api-website-screenshot-api
common:
- group: other
  href: https://artifacts.apis.io/abstract-api/overlays/abstract-api-avatars-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/abstract-api-avatars-api-overlay.yaml
- group: other
  href: https://artifacts.apis.io/abstract-api/overlays/abstract-api-company-enrichment-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/abstract-api-company-enrichment-api-overlay.yaml
- group: other
  href: https://artifacts.apis.io/abstract-api/overlays/abstract-api-email-reputation-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/abstract-api-email-reputation-api-overlay.yaml
- group: other
  href: https://artifacts.apis.io/abstract-api/overlays/abstract-api-exchange-rates-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/abstract-api-exchange-rates-api-overlay.yaml
- group: other
  href: https://artifacts.apis.io/abstract-api/overlays/abstract-api-iban-validation-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/abstract-api-iban-validation-api-overlay.yaml
- group: other
  href: https://artifacts.apis.io/abstract-api/overlays/abstract-api-image-processing-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/abstract-api-image-processing-api-overlay.yaml
- group: other
  href: https://artifacts.apis.io/abstract-api/overlays/abstract-api-ip-geolocation-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/abstract-api-ip-geolocation-api-overlay.yaml
- group: other
  href: https://artifacts.apis.io/abstract-api/overlays/abstract-api-ip-intelligence-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/abstract-api-ip-intelligence-api-overlay.yaml
- group: other
  href: https://artifacts.apis.io/abstract-api/overlays/abstract-api-phone-intelligence-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/abstract-api-phone-intelligence-api-overlay.yaml
- group: other
  href: https://artifacts.apis.io/abstract-api/overlays/abstract-api-public-holidays-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/abstract-api-public-holidays-api-overlay.yaml
- group: other
  href: https://artifacts.apis.io/abstract-api/overlays/abstract-api-timezones-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/abstract-api-timezones-api-overlay.yaml
- group: other
  href: https://artifacts.apis.io/abstract-api/overlays/abstract-api-web-scraping-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/abstract-api-web-scraping-api-overlay.yaml
- group: other
  href: https://artifacts.apis.io/abstract-api/overlays/abstract-api-website-screenshot-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/abstract-api-website-screenshot-api-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/abstract-api/agentic-access/abstract-api-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/abstract-api-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/abstract-api/security/abstract-api-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/abstract-api-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/abstract-api/authentication/abstract-api-authentication.yml
  title: ''
  type: Authentication
  url: authentication/abstract-api-authentication.yml
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/abstract-api/overview
- group: design
  href: https://artifacts.apis.io/abstract-api/arazzo/abstract-api-company-to-screenshot-and-avatar-workflow.yml
  title: Abstract API Company Enrichment to Screenshot and Avatar
  type: Arazzo
  url: arazzo/abstract-api-company-to-screenshot-and-avatar-workflow.yml
- group: design
  href: https://artifacts.apis.io/abstract-api/arazzo/abstract-api-currency-live-and-convert-workflow.yml
  title: Abstract API Live Exchange Rate and Conversion
  type: Arazzo
  url: arazzo/abstract-api-currency-live-and-convert-workflow.yml
- group: design
  href: https://artifacts.apis.io/abstract-api/arazzo/abstract-api-email-to-company-enrichment-workflow.yml
  title: Abstract API Email to Company Enrichment
  type: Arazzo
  url: arazzo/abstract-api-email-to-company-enrichment-workflow.yml
- group: design
  href: https://artifacts.apis.io/abstract-api/arazzo/abstract-api-iban-and-company-verification-workflow.yml
  title: Abstract API IBAN and Company Verification
  type: Arazzo
  url: arazzo/abstract-api-iban-and-company-verification-workflow.yml
- group: design
  href: https://artifacts.apis.io/abstract-api/arazzo/abstract-api-ip-geolocation-to-currency-conversion-workflow.yml
  title: Abstract API IP Geolocation to Currency Conversion
  type: Arazzo
  url: arazzo/abstract-api-ip-geolocation-to-currency-conversion-workflow.yml
- group: design
  href: https://artifacts.apis.io/abstract-api/arazzo/abstract-api-ip-geolocation-to-timezone-holidays-workflow.yml
  title: Abstract API IP Geolocation to Timezone and Holidays
  type: Arazzo
  url: arazzo/abstract-api-ip-geolocation-to-timezone-holidays-workflow.yml
- group: design
  href: https://artifacts.apis.io/abstract-api/arazzo/abstract-api-ip-security-and-geolocation-workflow.yml
  title: Abstract API IP Security and Geolocation
  type: Arazzo
  url: arazzo/abstract-api-ip-security-and-geolocation-workflow.yml
- group: design
  href: https://artifacts.apis.io/abstract-api/arazzo/abstract-api-phone-to-timezone-workflow.yml
  title: Abstract API Phone Validation to Local Time
  type: Arazzo
  url: arazzo/abstract-api-phone-to-timezone-workflow.yml
- group: design
  href: https://artifacts.apis.io/abstract-api/arazzo/abstract-api-screenshot-scrape-and-process-workflow.yml
  title: Abstract API Screenshot, Scrape, and Image Processing
  type: Arazzo
  url: arazzo/abstract-api-screenshot-scrape-and-process-workflow.yml
- group: design
  href: https://artifacts.apis.io/abstract-api/arazzo/abstract-api-vat-validation-to-rates-and-calculation-workflow.yml
  title: Abstract API VAT Validation to Rates and Calculation
  type: Arazzo
  url: arazzo/abstract-api-vat-validation-to-rates-and-calculation-workflow.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/abstractapi
- group: company
  title: ''
  type: Website
  url: https://www.abstractapi.com/
- group: start
  title: ''
  type: Portal
  url: https://app.abstractapi.com/
- group: start
  title: ''
  type: SignUp
  url: https://app.abstractapi.com/users/signup
- group: start
  title: ''
  type: Login
  url: https://app.abstractapi.com/users/login
- group: docs
  title: ''
  type: Documentation
  url: https://docs.abstractapi.com/
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.abstractapi.com/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/abstractapi
- group: auth
  title: ''
  type: Authentication
  url: https://docs.abstractapi.com/
- group: design
  href: https://artifacts.apis.io/abstract-api/rules/abstract-api-spectral-rules.yml
  title: ''
  type: SpectralRules
  url: rules/abstract-api-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/abstract-api/vocabulary/abstract-api-vocabulary.yaml
  title: ''
  type: Vocabulary
  url: vocabulary/abstract-api-vocabulary.yaml
- group: build
  title: ''
  type: Integrations
  url: https://www.abstractapi.com/integrations
- group: other
  href: https://artifacts.apis.io/abstract-api/a2a/abstract-api-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/abstract-api-a2a.yml
- group: agent
  href: https://artifacts.apis.io/abstract-api/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/abstract-api/mcp/abstract-api-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/abstract-api-mcp.yml
- group: build
  href: https://artifacts.apis.io/abstract-api/mcp/abstract-api-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/abstract-api-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/abstract-api/llms/abstract-api-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/abstract-api-llms.txt
- group: agent
  href: https://artifacts.apis.io/abstract-api/well-known/abstract-api-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/abstract-api-well-known.yml
- group: build
  href: https://artifacts.apis.io/abstract-api/packages/abstract-api-packages.yml
  title: ''
  type: Packages
  url: packages/abstract-api-packages.yml
- group: build
  href: https://artifacts.apis.io/abstract-api/packages/abstract-api-packages.yml
  title: ''
  type: SDKs
  url: packages/abstract-api-packages.yml
- group: design
  href: https://artifacts.apis.io/abstract-api/conventions/abstract-api-conventions.yml
  title: ''
  type: Conventions
  url: conventions/abstract-api-conventions.yml
- group: design
  href: https://artifacts.apis.io/abstract-api/errors/abstract-api-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/abstract-api-problem-types.yml
- group: design
  href: https://artifacts.apis.io/abstract-api/lifecycle/abstract-api-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/abstract-api-lifecycle.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.abstractapi.com/
- group: design
  href: https://artifacts.apis.io/abstract-api/conformance/abstract-api-conformance.yml
  title: ''
  type: Conformance
  url: conformance/abstract-api-conformance.yml
- group: auth
  href: https://artifacts.apis.io/abstract-api/conformance/abstract-api-conformance.yml
  title: ''
  type: Compliance
  url: conformance/abstract-api-conformance.yml
- group: design
  href: https://artifacts.apis.io/abstract-api/data-model/abstract-api-data-model.yml
  title: ''
  type: DataModel
  url: data-model/abstract-api-data-model.yml
- group: commercial
  href: https://artifacts.apis.io/abstract-api/plans/abstract-api-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/abstract-api-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/abstract-api/rate-limits/abstract-api-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/abstract-api-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/abstract-api/finops/abstract-api-finops.yml
  title: ''
  type: FinOps
  url: finops/abstract-api-finops.yml
- group: build
  title: ''
  type: SourceCode
  url: https://github.com/abstractapi/openapi-specs
- group: docs
  title: ''
  type: APIReference
  url: https://docs.abstractapi.com/api
- group: operate
  title: ''
  type: Support
  url: https://www.abstractapi.com/contact-us
- group: company
  title: ''
  type: Blog
  url: https://www.abstractapi.com/guides
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.abstractapi.com/legal/legal
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.abstractapi.com/legal/legal
- group: commercial
  title: ''
  type: Pricing
  url: https://www.abstractapi.com/api/email-verification-validation-api
- group: operate
  title: ''
  type: Contact
  url: mailto:team@abstractapi.com
- group: commercial
  href: https://artifacts.apis.io/abstract-api/terms/abstract-api-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/abstract-api-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/abstract-api/privacy/abstract-api-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/abstract-api-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/abstract-api/eligibility/abstract-api-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/abstract-api-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/abstract-api/ai-preferences/abstract-api-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/abstract-api-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/abstract-api/data-license/abstract-api-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/abstract-api-data-license.yml
created: '2025-02-24'
description: Abstract API is a platform that offers a wide range of API services for developers to easily integrate various functionalities into their applications. Services include IP geolocation, IP intelligence, email validation, phone validation, currency exchange, website screenshots, image processing, web scraping, company enrichment, public holidays, timezone lookup, VAT validation, IBAN validation, and user avatar generation. Abstract API provides a seamless way for developers to access powerful features without having to build them from scratch.
examples:
- key_count: 6
  name: Abstract API Calculatevat Example
  slug: abstract-api-calculatevat-example
- key_count: 6
  name: Abstract API Convertcurrency Example
  slug: abstract-api-convertcurrency-example
- key_count: 6
  name: Abstract API Converttime Example
  slug: abstract-api-converttime-example
- key_count: 6
  name: Abstract API Getcompanyenrichment Example
  slug: abstract-api-getcompanyenrichment-example
- key_count: 6
  name: Abstract API Getcurrenttime Example
  slug: abstract-api-getcurrenttime-example
- key_count: 6
  name: Abstract API Getemailreputation Example
  slug: abstract-api-getemailreputation-example
- key_count: 6
  name: Abstract API Gethistoricalexchangerates Example
  slug: abstract-api-gethistoricalexchangerates-example
- key_count: 6
  name: Abstract API Getipgeolocation Example
  slug: abstract-api-getipgeolocation-example
- key_count: 6
  name: Abstract API Getipintelligence Example
  slug: abstract-api-getipintelligence-example
- key_count: 6
  name: Abstract API Getliveexchangerates Example
  slug: abstract-api-getliveexchangerates-example
- key_count: 6
  name: Abstract API Getphoneintelligence Example
  slug: abstract-api-getphoneintelligence-example
- key_count: 6
  name: Abstract API Getpublicholidays Example
  slug: abstract-api-getpublicholidays-example
- key_count: 6
  name: Abstract API Getvatrates Example
  slug: abstract-api-getvatrates-example
- key_count: 6
  name: Abstract API Processimagebyurl Example
  slug: abstract-api-processimagebyurl-example
- key_count: 6
  name: Abstract API Scrapewebpage Example
  slug: abstract-api-scrapewebpage-example
- key_count: 6
  name: Abstract API Validateiban Example
  slug: abstract-api-validateiban-example
- key_count: 6
  name: Abstract API Validatevatnumber Example
  slug: abstract-api-validatevatnumber-example
- key_count: 11
  name: Company Enrichment Company Enrichment Response Example
  slug: company-enrichment-company-enrichment-response-example
- key_count: 4
  name: Email Reputation Breach Info Example
  slug: email-reputation-breach-info-example
- key_count: 6
  name: Email Reputation Deliverability Example
  slug: email-reputation-deliverability-example
- key_count: 9
  name: Email Reputation Domain Info Example
  slug: email-reputation-domain-info-example
- key_count: 10
  name: Email Reputation Email Quality Example
  slug: email-reputation-email-quality-example
- key_count: 7
  name: Email Reputation Email Reputation Response Example
  slug: email-reputation-email-reputation-response-example
- key_count: 2
  name: Email Reputation Risk Info Example
  slug: email-reputation-risk-info-example
- key_count: 5
  name: Email Reputation Sender Info Example
  slug: email-reputation-sender-info-example
- key_count: 4
  name: Exchange Rates Convert Response Example
  slug: exchange-rates-convert-response-example
- key_count: 3
  name: Exchange Rates Historical Rates Response Example
  slug: exchange-rates-historical-rates-response-example
- key_count: 3
  name: Exchange Rates Live Rates Response Example
  slug: exchange-rates-live-rates-response-example
- key_count: 7
  name: Iban Validation Iban Validation Response Example
  slug: iban-validation-iban-validation-response-example
- key_count: 5
  name: Image Processing Image Processing Response Example
  slug: image-processing-image-processing-response-example
- key_count: 2
  name: Ip Geolocation Currency Info Example
  slug: ip-geolocation-currency-info-example
- key_count: 4
  name: Ip Geolocation Flag Info Example
  slug: ip-geolocation-flag-info-example
- key_count: 20
  name: Ip Geolocation Ip Geolocation Response Example
  slug: ip-geolocation-ip-geolocation-response-example
- key_count: 1
  name: Ip Geolocation Security Info Example
  slug: ip-geolocation-security-info-example
- key_count: 5
  name: Ip Geolocation Timezone Info Example
  slug: ip-geolocation-timezone-info-example
- key_count: 4
  name: Ip Intelligence Asn Info Example
  slug: ip-intelligence-asn-info-example
- key_count: 3
  name: Ip Intelligence Company Basic Example
  slug: ip-intelligence-company-basic-example
- key_count: 3
  name: Ip Intelligence Currency Info Example
  slug: ip-intelligence-currency-info-example
- key_count: 4
  name: Ip Intelligence Flag Info Example
  slug: ip-intelligence-flag-info-example
- key_count: 9
  name: Ip Intelligence Ip Intelligence Response Example
  slug: ip-intelligence-ip-intelligence-response-example
- key_count: 7
  name: Ip Intelligence Ip Security Flags Example
  slug: ip-intelligence-ip-security-flags-example
- key_count: 6
  name: Ip Intelligence Location Info Example
  slug: ip-intelligence-location-info-example
- key_count: 5
  name: Ip Intelligence Timezone Info Example
  slug: ip-intelligence-timezone-info-example
- key_count: 3
  name: Phone Intelligence Phone Country Example
  slug: phone-intelligence-phone-country-example
- key_count: 8
  name: Phone Intelligence Phone Intelligence Response Example
  slug: phone-intelligence-phone-intelligence-response-example
- key_count: 12
  name: Public Holidays Holiday Example
  slug: public-holidays-holiday-example
- key_count: 10
  name: Timezones Convert Time Response Example
  slug: timezones-convert-time-response-example
- key_count: 9
  name: Timezones Current Time Response Example
  slug: timezones-current-time-response-example
- key_count: 7
  name: Vat Validation Vat Calculate Response Example
  slug: vat-validation-vat-calculate-response-example
- key_count: 6
  name: Vat Validation Vat Rates Response Example
  slug: vat-validation-vat-rates-response-example
- key_count: 4
  name: Vat Validation Vat Validation Response Example
  slug: vat-validation-vat-validation-response-example
- key_count: 3
  name: Web Scraping Web Scraping Response Example
  slug: web-scraping-web-scraping-response-example
finops:
- has_sources: true
  method: derived
  name: Abstract API Finops
  primary_unit: requests
  service_category: ''
  slug: abstract-api-finops
  template: false
image: /assets/icons/abstract-api.png
json_schemas:
- name: ASNInfo
  property_count: 4
  slug: abstract-api-asninfo
- name: BreachInfo
  property_count: 4
  slug: abstract-api-breachinfo
- name: CompanyBasic
  property_count: 3
  slug: abstract-api-companybasic
- name: CompanyEnrichmentResponse
  property_count: 11
  slug: abstract-api-companyenrichmentresponse
- name: ConvertResponse
  property_count: 4
  slug: abstract-api-convertresponse
- name: ConvertTimeResponse
  property_count: 10
  slug: abstract-api-converttimeresponse
- name: CurrencyInfo
  property_count: 2
  slug: abstract-api-currencyinfo
- name: CurrentTimeResponse
  property_count: 9
  slug: abstract-api-currenttimeresponse
- name: Deliverability
  property_count: 6
  slug: abstract-api-deliverability
- name: DomainInfo
  property_count: 9
  slug: abstract-api-domaininfo
- name: EmailQuality
  property_count: 10
  slug: abstract-api-emailquality
- name: EmailReputationResponse
  property_count: 7
  slug: abstract-api-emailreputationresponse
- name: ErrorResponse
  property_count: 2
  slug: abstract-api-errorresponse
- name: FlagInfo
  property_count: 4
  slug: abstract-api-flaginfo
- name: HistoricalRatesResponse
  property_count: 3
  slug: abstract-api-historicalratesresponse
- name: Holiday
  property_count: 12
  slug: abstract-api-holiday
- name: IBANValidationResponse
  property_count: 7
  slug: abstract-api-ibanvalidationresponse
- name: ImageProcessingResponse
  property_count: 5
  slug: abstract-api-imageprocessingresponse
- name: IPGeolocationResponse
  property_count: 20
  slug: abstract-api-ipgeolocationresponse
- name: IPIntelligenceResponse
  property_count: 9
  slug: abstract-api-ipintelligenceresponse
- name: IPSecurityFlags
  property_count: 7
  slug: abstract-api-ipsecurityflags
- name: LiveRatesResponse
  property_count: 3
  slug: abstract-api-liveratesresponse
- name: LocationInfo
  property_count: 6
  slug: abstract-api-locationinfo
- name: PhoneCountry
  property_count: 3
  slug: abstract-api-phonecountry
- name: PhoneIntelligenceResponse
  property_count: 8
  slug: abstract-api-phoneintelligenceresponse
- name: RiskInfo
  property_count: 2
  slug: abstract-api-riskinfo
- name: SecurityInfo
  property_count: 1
  slug: abstract-api-securityinfo
- name: SenderInfo
  property_count: 5
  slug: abstract-api-senderinfo
- name: TimezoneInfo
  property_count: 5
  slug: abstract-api-timezoneinfo
- name: VATCalculateResponse
  property_count: 7
  slug: abstract-api-vatcalculateresponse
- name: VATRatesResponse
  property_count: 6
  slug: abstract-api-vatratesresponse
- name: VATValidationResponse
  property_count: 4
  slug: abstract-api-vatvalidationresponse
- name: WebScrapingResponse
  property_count: 3
  slug: abstract-api-webscrapingresponse
- name: CompanyEnrichmentResponse
  property_count: 11
  slug: company-enrichment-company-enrichment-response
- name: BreachInfo
  property_count: 4
  slug: email-reputation-breach-info
- name: Deliverability
  property_count: 6
  slug: email-reputation-deliverability
- name: DomainInfo
  property_count: 9
  slug: email-reputation-domain-info
- name: EmailQuality
  property_count: 10
  slug: email-reputation-email-quality
- name: EmailReputationResponse
  property_count: 7
  slug: email-reputation-email-reputation-response
- name: RiskInfo
  property_count: 2
  slug: email-reputation-risk-info
- name: SenderInfo
  property_count: 5
  slug: email-reputation-sender-info
- name: ConvertResponse
  property_count: 4
  slug: exchange-rates-convert-response
- name: HistoricalRatesResponse
  property_count: 3
  slug: exchange-rates-historical-rates-response
- name: LiveRatesResponse
  property_count: 3
  slug: exchange-rates-live-rates-response
- name: IBANValidationResponse
  property_count: 7
  slug: iban-validation-iban-validation-response
- name: ImageProcessingResponse
  property_count: 5
  slug: image-processing-image-processing-response
- name: CurrencyInfo
  property_count: 2
  slug: ip-geolocation-currency-info
- name: FlagInfo
  property_count: 4
  slug: ip-geolocation-flag-info
- name: IPGeolocationResponse
  property_count: 20
  slug: ip-geolocation-ip-geolocation-response
- name: SecurityInfo
  property_count: 1
  slug: ip-geolocation-security-info
- name: TimezoneInfo
  property_count: 5
  slug: ip-geolocation-timezone-info
- name: ASNInfo
  property_count: 4
  slug: ip-intelligence-asn-info
- name: CompanyBasic
  property_count: 3
  slug: ip-intelligence-company-basic
- name: CurrencyInfo
  property_count: 3
  slug: ip-intelligence-currency-info
- name: FlagInfo
  property_count: 4
  slug: ip-intelligence-flag-info
- name: IPIntelligenceResponse
  property_count: 9
  slug: ip-intelligence-ip-intelligence-response
- name: IPSecurityFlags
  property_count: 7
  slug: ip-intelligence-ip-security-flags
- name: LocationInfo
  property_count: 6
  slug: ip-intelligence-location-info
- name: TimezoneInfo
  property_count: 5
  slug: ip-intelligence-timezone-info
- name: PhoneCountry
  property_count: 3
  slug: phone-intelligence-phone-country
- name: PhoneIntelligenceResponse
  property_count: 8
  slug: phone-intelligence-phone-intelligence-response
- name: Holiday
  property_count: 12
  slug: public-holidays-holiday
- name: ConvertTimeResponse
  property_count: 10
  slug: timezones-convert-time-response
- name: CurrentTimeResponse
  property_count: 9
  slug: timezones-current-time-response
- name: VATCalculateResponse
  property_count: 7
  slug: vat-validation-vat-calculate-response
- name: VATRatesResponse
  property_count: 6
  slug: vat-validation-vat-rates-response
- name: VATValidationResponse
  property_count: 4
  slug: vat-validation-vat-validation-response
- name: WebScrapingResponse
  property_count: 3
  slug: web-scraping-web-scraping-response
json_structures:
- name: Abstract API Structure
  property_count: 0
  slug: abstract-api-structure
- name: Company Enrichment Company Enrichment Response Structure
  property_count: 11
  slug: company-enrichment-company-enrichment-response-structure
- name: Email Reputation Breach Info Structure
  property_count: 4
  slug: email-reputation-breach-info-structure
- name: Email Reputation Deliverability Structure
  property_count: 6
  slug: email-reputation-deliverability-structure
- name: Email Reputation Domain Info Structure
  property_count: 9
  slug: email-reputation-domain-info-structure
- name: Email Reputation Email Quality Structure
  property_count: 10
  slug: email-reputation-email-quality-structure
- name: Email Reputation Email Reputation Response Structure
  property_count: 7
  slug: email-reputation-email-reputation-response-structure
- name: Email Reputation Risk Info Structure
  property_count: 2
  slug: email-reputation-risk-info-structure
- name: Email Reputation Sender Info Structure
  property_count: 5
  slug: email-reputation-sender-info-structure
- name: Exchange Rates Convert Response Structure
  property_count: 4
  slug: exchange-rates-convert-response-structure
- name: Exchange Rates Historical Rates Response Structure
  property_count: 3
  slug: exchange-rates-historical-rates-response-structure
- name: Exchange Rates Live Rates Response Structure
  property_count: 3
  slug: exchange-rates-live-rates-response-structure
- name: Iban Validation Iban Validation Response Structure
  property_count: 7
  slug: iban-validation-iban-validation-response-structure
- name: Image Processing Image Processing Response Structure
  property_count: 5
  slug: image-processing-image-processing-response-structure
- name: Ip Geolocation Currency Info Structure
  property_count: 2
  slug: ip-geolocation-currency-info-structure
- name: Ip Geolocation Flag Info Structure
  property_count: 4
  slug: ip-geolocation-flag-info-structure
- name: Ip Geolocation Ip Geolocation Response Structure
  property_count: 20
  slug: ip-geolocation-ip-geolocation-response-structure
- name: Ip Geolocation Security Info Structure
  property_count: 1
  slug: ip-geolocation-security-info-structure
- name: Ip Geolocation Timezone Info Structure
  property_count: 5
  slug: ip-geolocation-timezone-info-structure
- name: Ip Intelligence Asn Info Structure
  property_count: 4
  slug: ip-intelligence-asn-info-structure
- name: Ip Intelligence Company Basic Structure
  property_count: 3
  slug: ip-intelligence-company-basic-structure
- name: Ip Intelligence Currency Info Structure
  property_count: 3
  slug: ip-intelligence-currency-info-structure
- name: Ip Intelligence Flag Info Structure
  property_count: 4
  slug: ip-intelligence-flag-info-structure
- name: Ip Intelligence Ip Intelligence Response Structure
  property_count: 9
  slug: ip-intelligence-ip-intelligence-response-structure
- name: Ip Intelligence Ip Security Flags Structure
  property_count: 7
  slug: ip-intelligence-ip-security-flags-structure
- name: Ip Intelligence Location Info Structure
  property_count: 6
  slug: ip-intelligence-location-info-structure
- name: Ip Intelligence Timezone Info Structure
  property_count: 5
  slug: ip-intelligence-timezone-info-structure
- name: Phone Intelligence Phone Country Structure
  property_count: 3
  slug: phone-intelligence-phone-country-structure
- name: Phone Intelligence Phone Intelligence Response Structure
  property_count: 8
  slug: phone-intelligence-phone-intelligence-response-structure
- name: Public Holidays Holiday Structure
  property_count: 12
  slug: public-holidays-holiday-structure
- name: Timezones Convert Time Response Structure
  property_count: 10
  slug: timezones-convert-time-response-structure
- name: Timezones Current Time Response Structure
  property_count: 9
  slug: timezones-current-time-response-structure
- name: Vat Validation Vat Calculate Response Structure
  property_count: 7
  slug: vat-validation-vat-calculate-response-structure
- name: Vat Validation Vat Rates Response Structure
  property_count: 6
  slug: vat-validation-vat-rates-response-structure
- name: Vat Validation Vat Validation Response Structure
  property_count: 4
  slug: vat-validation-vat-validation-response-structure
- name: Web Scraping Web Scraping Response Structure
  property_count: 3
  slug: web-scraping-web-scraping-response-structure
jsonld:
- class_count: 1
  name: Abstract Api Company Enrichment Context
  property_count: 11
  slug: abstract-api-company-enrichment-context
- class_count: 7
  name: Abstract Api Email Reputation Context
  property_count: 42
  slug: abstract-api-email-reputation-context
- class_count: 3
  name: Abstract Api Exchange Rates Context
  property_count: 8
  slug: abstract-api-exchange-rates-context
- class_count: 1
  name: Abstract Api Iban Validation Context
  property_count: 12
  slug: abstract-api-iban-validation-context
- class_count: 1
  name: Abstract Api Image Processing Context
  property_count: 5
  slug: abstract-api-image-processing-context
- class_count: 5
  name: Abstract Api Ip Geolocation Context
  property_count: 32
  slug: abstract-api-ip-geolocation-context
- class_count: 8
  name: Abstract Api Ip Intelligence Context
  property_count: 35
  slug: abstract-api-ip-intelligence-context
- class_count: 2
  name: Abstract Api Phone Intelligence Context
  property_count: 11
  slug: abstract-api-phone-intelligence-context
- class_count: 1
  name: Abstract Api Public Holidays Context
  property_count: 12
  slug: abstract-api-public-holidays-context
- class_count: 1
  name: Abstract Api Timezones Convert Context
  property_count: 10
  slug: abstract-api-timezones-convert-context
- class_count: 1
  name: Abstract Api Timezones Current Context
  property_count: 9
  slug: abstract-api-timezones-current-context
- class_count: 3
  name: Abstract Api Vat Validation Context
  property_count: 18
  slug: abstract-api-vat-validation-context
- class_count: 1
  name: Abstract Api Web Scraping Context
  property_count: 3
  slug: abstract-api-web-scraping-context
layout: provider
mcp_servers:
- description: Remote MCP server at docs.abstractapi.com; 3 tools listed.
  name: Abstract API Documentation MCP Server
  slug: abstract-api-documentation-mcp-server
modified: '2026-08-29'
name: Abstract API
nav: Providers
network: true
overview: 'Abstract API publishes 13 API contracts, indexed on the [APIs.io](https://apis.io/) network as 12 APIs, including VAT Validation API, Abstract Avatars API, Calculate API, and 9 more. Tagged areas include Avatars, Company Enrichment, Contacts, Currency, and Email Verification.


  The Abstract API catalog on APIs.io includes 13 JSON-LD contexts and 2 Spectral governance rulesets.


  Abstract API''s developer surface includes authentication, developer portal, signup flow, documentation, getting-started guide, API reference, support, and 63 more developer resources.'
plans:
- name: Abstract API Plans Pricing
  plan_count: 5
  slug: abstract-api-plans-pricing
- name: Abstract API Price Estimates
  plan_count: 0
  slug: abstract-api-price-estimates
random_paper: 11
rate_limits:
- limit_count: 5
  name: Abstract API Rate Limits
  slug: abstract-api-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Abstract API — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 4
  slug: abstract-api-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 81
  extends:
  - spectral:oas
  name: Abstract API API Rules
  rule_count: 40
  severity_counts:
    error: 17
    hint: 0
    info: 6
    warn: 17
  slug: abstract-api-spectral-rules
score:
  band: strong
  composite: 62.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.07
      facet: regulatory
      mean: 15.1
      score: 22.2
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 61.67
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 62.03
  coverage:
    artifact_dirs: 43
    catalog_earned: 96.0
    catalog_earned_first_party: 24.0
    catalog_gap: 19.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 78.7
    contract_governance: 45.5
    contract_quality: 52.1
    developer_ergonomics: 70.9
    discoverability: 80.0
    operational_transparency: 40.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 62.0
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 15
      marker_coverage: 100.0
      total: 26
    mcp: first-party
    skills: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 22.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/abstract-api/abstract-api-2026-06-20T163436.png
security:
- kind: authentication
  name: Abstract API Authentication
  slug: abstract-api-authentication
  summary_line: apiKey/http · 1 scheme
- kind: domain-security
  name: Abstract API Domain Security
  slug: abstract-api-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 1
skills:
- name: Abstractapi
  slug: abstract-api-abstractapi
  url: https://artifacts.apis.io/abstract-api/skills/abstract-api-abstractapi.md
slug: abstract-api
tags:
- Avatars
- Company Enrichment
- Contacts
- Currency
- Email Verification
- Exchange Rates
- IBAN Validation
- Image Processing
- IP Geolocation
- IP Intelligence
- Phone Validation
- Public Holidays
- Screenshots
- Timezone
- VAT Validation
- Web Scraping
- A2A
- Data Enrichment
website: https://www.abstractapi.com/
---
