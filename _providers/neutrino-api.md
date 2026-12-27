---
access_model:
  confidence: medium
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
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 35.4
  scored_at: '2026-12-26'
api_count: 2
apis:
- baseURL: https://neutrinoapi.net/
  baseurl_source: declared
  description: APIs for processing, cleaning and validating data
  name: Neutrino API Data Tools API
  phrasing_intents:
  - id: EmailValidate
    intent: Parse, validate and clean an email address
    question: How do I check whether an email address is valid and fix common typos?
  - id: BadWordFilter
    intent: Detect bad words and profanity in text
    question: How do I scan a message for swear words and profanity?
  - id: UALookup
    intent: Parse and get user-agent details
    question: How do I parse a browser user-agent string and get the browser and OS details?
  - id: PhoneValidate
    intent: Validate a phone number and get its location
    question: How do I validate a phone number and find out which country it is from?
  phrasing_ops: 4
  slug: neutrino-api-data-tools-api
- baseURL: https://neutrinoapi.net/
  baseurl_source: declared
  description: APIs for geolocation tasks
  name: Neutrino API Geolocation API
  phrasing_intents:
  - id: IPInfo
    intent: Look up location and reverse DNS for an IP
    question: Where is a given IP address located?
  - id: GeocodeReverse
    intent: Convert a latitude and longitude into an address
    question: What address is at a given latitude and longitude?
  - id: GeocodeAddress
    intent: Geocode an address or place name
    question: How do I turn an address like '1600 Amphitheatre Parkway' into latitude and longitude?
  phrasing_ops: 3
  slug: neutrino-api-geolocation-api
- baseURL: https://neutrinoapi.net/
  baseurl_source: declared
  description: APIs for imaging and rendering
  name: Neutrino API Imaging API
  phrasing_intents:
  - id: HTMLRender
    intent: Render HTML to PDF or image
    question: How do I turn a web page into a PDF?
  - id: ImageWatermark
    intent: Watermark an image with another image
    question: How do I stamp a logo onto a photo?
  - id: QRCode
    intent: Generate a QR code image
    question: How do I create a QR code for a URL?
  - id: ImageResize
    intent: Resize an image
    question: How do I resize a photo to a specific width?
  phrasing_ops: 4
  slug: neutrino-api-imaging-api
- baseURL: https://neutrinoapi.net/
  baseurl_source: declared
  description: APIs for security and networking tasks
  name: Neutrino API Security and Networking API
  phrasing_intents:
  - id: IPBlocklistDownload
    intent: Download the IP blocklist
    question: Where can I download the IP blocklist as CSV or TXT?
  - id: IPProbe
    intent: Probe an IP address over the network
    question: Is a given IP address reachable and responsive right now?
  - id: HostReputation
    intent: Check the reputation of an IP, domain or URL
    question: Is this IP address on any blacklists?
  - id: EmailVerify
    intent: Verify an email address by SMTP
    question: Is this email address valid and deliverable?
  - id: DomainLookup
    intent: Look up domain details and detect malicious domains
    question: What details can I get about a domain name?
  - id: IPBlocklist
    intent: Check an IP address against the blocklist
    question: Is this IP address on the malicious IP blocklist?
  phrasing_ops: 6
  slug: neutrino-api-security-and-networking-api
- baseURL: https://neutrinoapi.net/
  baseurl_source: declared
  description: APIs for live telephony
  name: Neutrino API Telephony API
  phrasing_intents:
  - id: SMSVerify
    intent: Send a one-time SMS security code
    question: How do I send a one-time code by SMS for two-factor authentication?
  - id: PhonePlayback
    intent: Call a number and play an audio message
    question: Can I call a phone and play a recorded message over the line?
  - id: HLRLookup
    intent: Check a mobile number's network status
    question: Is a given mobile number active on its network?
  - id: VerifySecurityCode
    intent: Verify an SMS or phone security code
    question: How do I check that a user's SMS code is valid?
  - id: PhoneVerify
    intent: Call a number and speak a security code
    question: Can I call a phone and read out a one-time code instead of texting it?
  phrasing_ops: 5
  slug: neutrino-api-telephony-api
- baseURL: https://neutrinoapi.net/
  baseurl_source: declared
  description: APIs for website and HTML processing
  name: Neutrino API WWW API
  phrasing_intents:
  - id: HTMLClean
    intent: Clean untrusted HTML
    question: How do I strip malicious tags out of HTML from a user?
  - id: URLInfo
    intent: Parse a URL and fetch its content
    question: What does a URL resolve to, and can I fetch its page content?
  - id: BrowserBot
    intent: Extract content from a website with a browser
    question: How do I scrape a page that loads with JavaScript?
  phrasing_ops: 3
  slug: neutrino-api-www-api
- baseURL: https://neutrinoapi.net/
  baseurl_source: declared
  description: APIs for E-commerce tasks
  name: Neutrino API Ecommerce API
  phrasing_intents:
  - id: BINListDownload
    intent: Download the BIN database
    question: Can I download the full BIN database for use on my own systems?
  - id: Convert
    intent: Convert currency or units
    question: How do I convert an amount from one currency to another?
  - id: BINLookup
    intent: Look up a BIN or IIN
    question: How do I find out which bank issued a card from its BIN?
  phrasing_ops: 3
  slug: neutrino-api-ecommerce-api
artifact_total: 32
collections:
- collection_type: open
  name: Neutrino Data Tools API
  slug: open-neutrino-api-data-tools-api
- collection_type: open
  name: Neutrino E Commerce API
  slug: open-neutrino-api-e-commerce-api
- collection_type: open
  name: Neutrino Geolocation API
  slug: open-neutrino-api-geolocation-api
- collection_type: open
  name: Neutrino Imaging API
  slug: open-neutrino-api-imaging-api
- collection_type: open
  name: Neutrino Security and Networking API
  slug: open-neutrino-api-security-and-networking-api
- collection_type: open
  name: Neutrino Telephony API
  slug: open-neutrino-api-telephony-api
- collection_type: open
  name: Neutrino WWW API
  slug: open-neutrino-api-www-api
common:
- group: commercial
  href: https://artifacts.apis.io/neutrino-api/plans/neutrino-api-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/neutrino-api-plans-pricing.yml
- group: company
  title: ''
  type: Blog
  url: https://www.neutrinoapi.com/updates/
- group: other
  href: https://artifacts.apis.io/neutrino-api/overlays/neutrino-api-openapi-3.1-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/neutrino-api-openapi-3.1-overlay.yaml
- group: auth
  href: https://artifacts.apis.io/neutrino-api/security/neutrino-api-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/neutrino-api-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/neutrino-api/authentication/neutrino-api-authentication.yml
  title: ''
  type: Authentication
  url: authentication/neutrino-api-authentication.yml
- group: build
  href: https://artifacts.apis.io/neutrino-api/packages/neutrino-api-packages.yml
  title: ''
  type: Packages
  url: packages/neutrino-api-packages.yml
- group: build
  href: https://artifacts.apis.io/neutrino-api/packages/neutrino-api-packages.yml
  title: ''
  type: SDKs
  url: packages/neutrino-api-packages.yml
- group: agent
  href: https://artifacts.apis.io/neutrino-api/well-known/neutrino-api-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/neutrino-api-well-known.yml
- group: other
  title: ''
  type: APICatalog
  url: https://www.neutrinoapi.com/.well-known/api-catalog
- group: design
  href: https://artifacts.apis.io/neutrino-api/conventions/neutrino-api-conventions.yml
  title: ''
  type: Conventions
  url: conventions/neutrino-api-conventions.yml
- group: design
  href: https://artifacts.apis.io/neutrino-api/errors/neutrino-api-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/neutrino-api-problem-types.yml
- group: design
  href: https://artifacts.apis.io/neutrino-api/conformance/neutrino-api-conformance.yml
  title: ''
  type: Conformance
  url: conformance/neutrino-api-conformance.yml
- group: auth
  title: ''
  type: Compliance
  url: https://www.neutrinoapi.com/data-processing-agreement/
- group: design
  href: https://artifacts.apis.io/neutrino-api/data-model/neutrino-api-data-model.yml
  title: ''
  type: DataModel
  url: data-model/neutrino-api-data-model.yml
- group: design
  href: https://artifacts.apis.io/neutrino-api/lifecycle/neutrino-api-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/neutrino-api-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/neutrino-api/lifecycle/neutrino-api-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/neutrino-api-lifecycle.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.neutrinoapi.com/
- group: operate
  href: https://artifacts.apis.io/neutrino-api/changelog/neutrino-api-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/neutrino-api-changelog.yml
- group: agent
  href: https://artifacts.apis.io/neutrino-api/mcp/neutrino-api-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/neutrino-api-mcp.yml
- group: agent
  href: https://artifacts.apis.io/neutrino-api/llms/neutrino-api-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/neutrino-api-llms.txt
- group: agent
  href: https://artifacts.apis.io/neutrino-api/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: docs
  href: https://artifacts.apis.io/neutrino-api/json-schema/neutrino-api-ip-info-response.json
  title: ''
  type: JSONSchema
  url: json-schema/neutrino-api-ip-info-response.json
- group: docs
  href: https://artifacts.apis.io/neutrino-api/json-schema/neutrino-api-ip-blocklist-response.json
  title: ''
  type: JSONSchema
  url: json-schema/neutrino-api-ip-blocklist-response.json
- group: docs
  href: https://artifacts.apis.io/neutrino-api/json-schema/neutrino-api-email-verify-response.json
  title: ''
  type: JSONSchema
  url: json-schema/neutrino-api-email-verify-response.json
- group: docs
  href: https://artifacts.apis.io/neutrino-api/json-schema/neutrino-api-phone-validate-response.json
  title: ''
  type: JSONSchema
  url: json-schema/neutrino-api-phone-validate-response.json
- group: docs
  href: https://artifacts.apis.io/neutrino-api/json-schema/neutrino-api-bin-lookup-response.json
  title: ''
  type: JSONSchema
  url: json-schema/neutrino-api-bin-lookup-response.json
- group: docs
  href: https://artifacts.apis.io/neutrino-api/json-schema/neutrino-api-error.json
  title: ''
  type: JSONSchema
  url: json-schema/neutrino-api-error.json
- group: company
  title: ''
  type: Website
  url: https://www.neutrinoapi.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://www.neutrinoapi.com/api/
- group: start
  title: ''
  type: GettingStarted
  url: https://www.neutrinoapi.com/api/api-basics/
- group: build
  title: ''
  type: CodeSamples
  url: https://www.neutrinoapi.com/api/api-examples/
- group: design
  title: ''
  type: ErrorCodes
  url: https://www.neutrinoapi.com/api/api-errors/
- group: operate
  title: ''
  type: RateLimits
  url: https://www.neutrinoapi.com/plans/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.neutrinoapi.com/plans/
- group: start
  title: ''
  type: SignUp
  url: https://www.neutrinoapi.com/signup/
- group: start
  title: ''
  type: Login
  url: https://www.neutrinoapi.com/account/login/
- group: operate
  title: ''
  type: Support
  url: https://www.neutrinoapi.com/contact-us/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/NeutrinoAPI
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/neutrinoapi/neutrino-api/overview
- group: company
  title: ''
  type: LinkedIn
  url: https://nz.linkedin.com/company/neutrino-api
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.neutrinoapi.com/terms-and-conditions/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.neutrinoapi.com/privacy-policy/
- group: commercial
  title: ''
  type: DataProcessingAgreement
  url: https://www.neutrinoapi.com/data-processing-agreement/
- group: commercial
  href: https://artifacts.apis.io/neutrino-api/terms/neutrino-api-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/neutrino-api-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/neutrino-api/privacy/neutrino-api-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/neutrino-api-privacy-policy.yml
- group: commercial
  href: https://artifacts.apis.io/neutrino-api/data-license/neutrino-api-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/neutrino-api-data-license.yml
created: '2026-07-29'
description: 'Neutrino API is a general-purpose API collection that solves common but recurring software-development problems: data validation, telephony, geolocation, security and networking, e-commerce and imaging. It is a single flat REST-style HTTP API of 28 published operations — one verb path each, no resources and no stored state — accepting GET or POST and authenticated with two headers, user-id and api-key. The same operation set is served from seven hostnames: a default multicloud anycast endpoint, AWS-only and GCP-only endpoints, a backup on a separate TLD, and EU, Australia and USA geofence endpoints that guarantee in-boundary processing. Machine-readable definitions are published in eight formats from one source (OpenAPI 3.1, Swagger 2.0, RAML, WADL, WSDL, API Blueprint, Postman and Insomnia) and advertised through an RFC 9727 /.well-known/api-catalog. Bootstrapped and customer-funded, based in Auckland, New Zealand, operating since 2013 and serving more than 800 million API
  requests a day.'
finops:
- has_sources: true
  method: derived
  name: Neutrino API Finops
  primary_unit: daily quota
  service_category: ''
  slug: neutrino-api-finops
  template: false
image: https://www.neutrinoapi.com/favicon192.png
json_schemas:
- name: BINLookupResponse
  property_count: 23
  slug: neutrino-api-bin-lookup-response
- name: EmailVerifyResponse
  property_count: 17
  slug: neutrino-api-email-verify-response
- name: APIError
  property_count: 2
  slug: neutrino-api-error
- name: IPBlocklistResponse
  property_count: 18
  slug: neutrino-api-ip-blocklist-response
- name: IPInfoResponse
  property_count: 19
  slug: neutrino-api-ip-info-response
- name: PhoneValidateResponse
  property_count: 12
  slug: neutrino-api-phone-validate-response
layout: provider
modified: '2026-10-06'
name: Neutrino API
nav: Providers
network: true
overview: 'Neutrino API publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 7 APIs, including Data Tools API, Geolocation API, Imaging API, and 4 more. Tagged areas include Data Validation, Data Tools, Telephony, Communications, and SMS.


  The Neutrino API catalog on APIs.io includes 1 Spectral governance ruleset.


  Neutrino API''s developer surface includes engineering blog, authentication, changelog, getting-started guide, pricing, signup flow, support, and 39 more developer resources.'
plans:
- name: Neutrino API Plans Pricing
  plan_count: 7
  slug: neutrino-api-plans-pricing
- name: Neutrino API Price Estimates
  plan_count: 0
  slug: neutrino-api-price-estimates
random_paper: 3
rules:
- authorship: generated
  effective_rule_count: 118
  extends:
  - spectral:oas
  name: Neutrino API API Rules
  rule_count: 77
  severity_counts:
    error: 74
    hint: 0
    info: 1
    warn: 2
  slug: neutrino-api-rules
score:
  band: strong
  composite: 65.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.09
      facet: regulatory
      mean: 20.4
      score: 21.0
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 65.58
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 64.97
  coverage:
    artifact_dirs: 35
    catalog_earned: 56.5
    catalog_earned_first_party: 12.0
    catalog_gap: 58.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 85.1
    contract_governance: 31.8
    contract_quality: 69.0
    developer_ergonomics: 69.2
    discoverability: 83.9
    operational_transparency: 40.5
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - new-zealand
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - anz
  previous_composite: 65.0
  provenance:
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 7
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    - jurisdiction: UK
      standard: uk-gdpr
    jurisdictions_satisfied: 2
    matched_via: tags
    regime: Telecommunications
    regime_id: telecommunications
    score: 21.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/neutrino-api/neutrino-api-2026-08-17T081114.png
security:
- kind: authentication
  name: Neutrino API Authentication
  slug: neutrino-api-authentication
  summary_line: apiKey · 2 schemes
- kind: domain-security
  name: Neutrino API Domain Security
  slug: neutrino-api-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 6
skills:
- name: Check a card BIN at checkout
  slug: neutrino-api-check-a-card-bin-at-checkout
  url: https://artifacts.apis.io/neutrino-api/skills/neutrino-api-check-a-card-bin-at-checkout.md
- name: Moderate and sanitize user-submitted content
  slug: neutrino-api-moderate-user-content
  url: https://artifacts.apis.io/neutrino-api/skills/neutrino-api-moderate-user-content.md
- name: Render a document to PDF or image
  slug: neutrino-api-render-a-document-to-pdf
  url: https://artifacts.apis.io/neutrino-api/skills/neutrino-api-render-a-document-to-pdf.md
- name: Screen an IP address for fraud and abuse
  slug: neutrino-api-screen-an-ip-for-fraud
  url: https://artifacts.apis.io/neutrino-api/skills/neutrino-api-screen-an-ip-for-fraud.md
- name: Validate a signup email address
  slug: neutrino-api-validate-a-signup-email
  url: https://artifacts.apis.io/neutrino-api/skills/neutrino-api-validate-a-signup-email.md
- name: Verify a phone number with a one-time code
  slug: neutrino-api-verify-a-phone-number
  url: https://artifacts.apis.io/neutrino-api/skills/neutrino-api-verify-a-phone-number.md
slug: neutrino-api
tags:
- Data Validation
- Data Tools
- Telephony
- Communications
- SMS
- Voice
- Geolocation
- IP Intelligence
- Security
- Networking
- Fraud Prevention
- E-Commerce
- Payments
- Imaging
- Rendering
- Currency
- Foreign Exchange
website: https://www.neutrinoapi.com/
---
