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
  - sandbox
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: documented
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: documented
    operation_distinctiveness: mostly
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 40.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 1
  human_in_the_loop: 0
  name: MobileAPI.dev Agentic Access
  operation_count: 57
  slug: mobileapi-dev-agentic-access
  summary_line: 57 operations · 1 acting
api_count: 2
apis:
- baseURL: https://api.mobileapi.dev/
  baseurl_source: declared
  description: The api-token-auth API from MobileAPI.dev — 1 operation(s) for api-token-auth.
  name: MobileAPI.dev API Token Auth API
  phrasing_intents:
  - id: api-token-auth_create
    intent: Request an API token with username and password
    question: How do I get an API token to call the Mobile API?
  phrasing_ops: 1
  slug: mobileapi-dev-api-token-auth-api
- baseURL: https://api.mobileapi.dev/
  baseurl_source: declared
  description: The demo-x7k9m2p4 API from MobileAPI.dev — 23 operation(s) for demo-x7k9m2p4.
  name: MobileAPI.dev Demo X7k9m2p4 API
  phrasing_intents:
  - id: demo-x7k9m2p4_devices_list
    intent: List all devices
    question: How do I get every device in the catalog?
  - id: demo-x7k9m2p4_devices_ai_query
    intent: Ask a natural-language question about devices
    question: Can I ask which devices have the most RAM?
  - id: demo-x7k9m2p4_devices_autocomplete
    intent: Autocomplete device names
    question: How do I suggest device names as a user types?
  - id: demo-x7k9m2p4_devices_by_brand
    intent: List devices by brand (deprecated)
    question: Is the old by-brand endpoint still supported?
  - id: demo-x7k9m2p4_devices_by_manufacturer
    intent: List devices by manufacturer
    question: How do I list every device a manufacturer makes?
  - id: demo-x7k9m2p4_devices_by_type
    intent: List devices of a given type
    question: Which phones, tablets, laptops or wearables are in the catalog?
  - id: demo-x7k9m2p4_devices_by_year
    intent: List devices by launch year
    question: Which devices launched in a given year?
  - id: demo-x7k9m2p4_devices_search
    intent: Search a device by name or model number
    question: How do I look up a phone by its model number?
  phrasing_ops: 23
  slug: mobileapi-dev-demo-x7k9m2p4-api
- baseURL: https://api.mobileapi.dev/
  baseurl_source: declared
  description: The devices API from MobileAPI.dev — 24 operation(s) for devices.
  name: MobileAPI.dev Devices API
  phrasing_intents:
  - id: devices_list
    intent: List all devices
    question: Can I page through every device in the catalog?
  - id: devices_ai_query
    intent: Ask a natural-language question about devices
    question: Can I ask which phones have the best camera and get a ranked list back?
  - id: devices_autocomplete
    intent: Suggest device names for a search
    question: How do I get device name suggestions as a user types?
  - id: devices_by_brand
    intent: List devices by brand (deprecated)
    question: Is the old by-brand endpoint still supported?
  - id: devices_by_manufacturer
    intent: List devices by manufacturer
    question: Can I list every iPhone model in the catalog?
  - id: devices_by_type
    intent: List devices of a given type
    question: How do I find all smartphones in the device catalog?
  - id: devices_by_year
    intent: List devices launched in a year
    question: What devices came out in 2023?
  - id: devices_search
    intent: Search devices by name or model
    question: Can I look up a device by its model number instead of its name?
  phrasing_ops: 24
  slug: mobileapi-dev-devices-api
- baseURL: https://api.mobileapi.dev/
  baseurl_source: declared
  description: The images API from MobileAPI.dev — 1 operation(s) for images.
  name: MobileAPI.dev Images API
  phrasing_intents:
  - id: images_read
    intent: Serve a full-resolution device image
    question: How do I get the full-resolution image of a smartphone model?
  phrasing_ops: 1
  slug: mobileapi-dev-images-api
- baseURL: https://api.mobileapi.dev/
  baseurl_source: declared
  description: The manufacturers API from MobileAPI.dev — 2 operation(s) for manufacturers.
  name: MobileAPI.dev Manufacturers API
  phrasing_intents:
  - id: manufacturers_list
    intent: List device manufacturers
    question: Which device manufacturers are in the catalog?
  - id: manufacturers_read
    intent: Get a device manufacturer
    question: What website and logo does a particular manufacturer have?
  phrasing_ops: 2
  slug: mobileapi-dev-manufacturers-api
- baseURL: https://api.mobileapi.dev/
  baseurl_source: declared
  description: The me API from MobileAPI.dev — 1 operation(s) for me.
  name: MobileAPI.dev Me API
  phrasing_intents:
  - id: me_list
    intent: List my device specifications
    question: Which devices are in my device specifications catalog?
  phrasing_ops: 1
  slug: mobileapi-dev-me-api
- baseURL: https://api.mobileapi.dev/
  baseurl_source: declared
  description: The payment_successful API from MobileAPI.dev — 2 operation(s) for payment_successful.
  name: MobileAPI.dev Payment Successful API
  phrasing_intents:
  - id: payment_successful_list
    intent: List successful payments
    question: Which payments have gone through successfully?
  - id: getPaymentSuccessful
    intent: Get a successful payment
    question: How do I look up one successful payment?
  phrasing_ops: 2
  slug: mobileapi-dev-payment-successful-api
- baseURL: https://api.mobileapi.dev/
  baseurl_source: declared
  conformant_ops: 0
  description: The status API from MobileAPI.dev — 1 operation(s) for status.
  name: MobileAPI.dev Status API
  phrasing_intents:
  - id: status_list
    intent: Check the server status
    question: Is the server up and responding?
  phrasing_ops: 1
  slug: mobileapi-dev-status-api
- baseURL: https://api.mobileapi.dev/
  baseurl_source: declared
  description: The Firewall API from MobileAPI.dev — 2 operation(s) for firewall.
  name: MobileAPI.dev Firewall API
  phrasing_intents:
  - id: api_firewall_list
    intent: List firewall log entries
    question: What firewall log entries have been recorded?
  - id: api_firewall_read
    intent: View one firewall log entry
    question: Can I read a single firewall log entry by its ID?
  phrasing_ops: 2
  slug: mobileapi-dev-firewall-api
- baseURL: http://api.mobileapi.dev/
  baseurl_source: declared
  description: The demo-sz2ZKOvBxfTXFArUQOVJvt5WTeZ7Vd API from MobileAPI.dev, for demo-sz2zkovbxftxfaruqovjvt5wtez7vd.
  name: MobileAPI.dev Demo Sz2 ZK Ov Bxf TXF Ar UQOV Jvt5 W Te Z7Vd API
  slug: mobileapi-dev-demo-sz2zkovbxftxfaruqovjvt5wtez7vd-api
arazzos:
- description: Confirm the account, run a natural-language device query, and load the top result's detail.
  name: MobileAPI AI Query with Account Check
  slug: mobileapi-dev-ai-query-with-account-check-workflow
- description: Resolve a device by name and gather its display, main camera, and battery specifications.
  name: MobileAPI Assemble Device Spec Sheet
  slug: mobileapi-dev-assemble-spec-sheet-workflow
- description: Turn a partial typeahead string into a confirmed device record.
  name: MobileAPI Autocomplete and Resolve Device
  slug: mobileapi-dev-autocomplete-resolve-device-workflow
- description: Look up a manufacturer in the directory, read its profile, then list its devices.
  name: MobileAPI Browse a Manufacturer Catalog
  slug: mobileapi-dev-browse-manufacturer-catalog-workflow
- description: List devices of a given type, then narrow to a launch year, branching when a slice is empty.
  name: MobileAPI Browse Devices by Type and Year
  slug: mobileapi-dev-browse-type-year-workflow
- description: Search the catalog by device name, then load the full record and gallery images for the best match.
  name: MobileAPI Search Device and Load Full Detail
  slug: mobileapi-dev-search-device-detail-workflow
artifact_total: 111
collections:
- collection_type: postman
  name: MobileAPI
  slug: postman-mobileapi
- collection_type: open
  name: Mobile api API
  slug: open-mobileapi-dev-api-api
- collection_type: open
  name: Mobile api api-token-auth API
  slug: open-mobileapi-dev-api-token-auth-api
- collection_type: open
  name: Mobile api demo-x7k9m2p4 API
  slug: open-mobileapi-dev-demo-x7k9m2p4-api
- collection_type: open
  name: Mobile api devices API
  slug: open-mobileapi-dev-devices-api
- collection_type: open
  name: Mobile api images API
  slug: open-mobileapi-dev-images-api
- collection_type: open
  name: Mobile api manufacturers API
  slug: open-mobileapi-dev-manufacturers-api
- collection_type: open
  name: Mobile api me API
  slug: open-mobileapi-dev-me-api
- collection_type: open
  name: Mobile api payment_successful API
  slug: open-mobileapi-dev-payment-successful-api
- collection_type: open
  name: Mobile api status API
  slug: open-mobileapi-dev-status-api
- collection_type: open
  name: MobileAPI
  slug: open-mobileapi
common:
- group: design
  href: https://artifacts.apis.io/mobileapi-dev/rules/mobileapi-rules.yml
  title: ''
  type: Spectral
  url: rules/mobileapi-rules.yml
- group: design
  href: https://artifacts.apis.io/mobileapi-dev/rules/mobileapi-dev-rules.yml
  title: ''
  type: Spectral
  url: rules/mobileapi-dev-rules.yml
- group: design
  href: https://artifacts.apis.io/mobileapi-dev/rules/mobileapi-dev-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/mobileapi-dev-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/mobileapi-dev/vocabulary/mobileapi-dev-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/mobileapi-dev-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/mobileapi-dev/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/mobileapi-dev/data-model/mobileapi-dev-data-model.yml
  title: ''
  type: DataModel
  url: data-model/mobileapi-dev-data-model.yml
- group: design
  href: https://artifacts.apis.io/mobileapi-dev/conventions/mobileapi-dev-conventions.yml
  title: ''
  type: Conventions
  url: conventions/mobileapi-dev-conventions.yml
- group: start
  href: https://artifacts.apis.io/mobileapi-dev/sandbox/mobileapi-dev-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/mobileapi-dev-sandbox.yml
- group: auth
  title: ''
  type: Security
  url: https://app.getterms.io/view/AG2Np/terms-of-service/en-us
- group: design
  href: https://artifacts.apis.io/mobileapi-dev/lifecycle/mobileapi-dev-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/mobileapi-dev-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/mobileapi-dev/errors/mobileapi-dev-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/mobileapi-dev-problem-types.yml
- group: design
  href: https://artifacts.apis.io/mobileapi-dev/conformance/mobileapi-dev-conformance.yml
  title: ''
  type: Conformance
  url: conformance/mobileapi-dev-conformance.yml
- group: other
  href: https://artifacts.apis.io/mobileapi-dev/overlays/mobileapi-dev-api-token-auth-api-phrasing-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/mobileapi-dev-api-token-auth-api-phrasing-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/mobileapi-dev/llms/mobileapi-dev-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/mobileapi-dev-llms.txt
- group: auth
  href: https://artifacts.apis.io/mobileapi-dev/well-known/mobileapi-dev-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/mobileapi-dev-security.txt
- group: auth
  href: https://artifacts.apis.io/mobileapi-dev/well-known/mobileapi-dev-api-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/mobileapi-dev-api-security.txt
- group: agent
  href: https://artifacts.apis.io/mobileapi-dev/well-known/mobileapi-dev-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/mobileapi-dev-well-known.yml
- group: other
  href: https://artifacts.apis.io/mobileapi-dev/hosts/mobileapi-dev-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/mobileapi-dev-hosts.yml
- group: other
  href: https://artifacts.apis.io/mobileapi-dev/vendors/mobileapi-dev-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/mobileapi-dev-vendors.yml
- group: build
  href: https://artifacts.apis.io/mobileapi-dev/packages/mobileapi-dev-packages.yml
  title: ''
  type: SDKs
  url: packages/mobileapi-dev-packages.yml
- group: build
  href: https://artifacts.apis.io/mobileapi-dev/packages/mobileapi-dev-packages.yml
  title: ''
  type: Packages
  url: packages/mobileapi-dev-packages.yml
- group: other
  href: https://artifacts.apis.io/mobileapi-dev/capabilities/mobileapi-dev-capability-edges.yml
  title: MobileAPI.dev Business Capability Map
  type: X-CapabilityMap
  url: capabilities/mobileapi-dev-capability-edges.yml
- group: company
  title: ''
  type: Website
  url: https://www.mobileapi.dev/
- group: agent
  href: https://artifacts.apis.io/mobileapi-dev/agentic-access/mobileapi-dev-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/mobileapi-dev-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/mobileapi-dev/security/mobileapi-dev-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/mobileapi-dev-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/mobileapi-dev/security/mobileapi-dev-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/mobileapi-dev-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/mobileapi-dev/authentication/mobileapi-dev-authentication.yml
  title: ''
  type: Authentication
  url: authentication/mobileapi-dev-authentication.yml
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/mobileapidev/overview
- group: design
  href: https://artifacts.apis.io/mobileapi-dev/arazzo/mobileapi-dev-ai-query-with-account-check-workflow.yml
  title: MobileAPI AI Query with Account Check
  type: Arazzo
  url: arazzo/mobileapi-dev-ai-query-with-account-check-workflow.yml
- group: design
  href: https://artifacts.apis.io/mobileapi-dev/arazzo/mobileapi-dev-assemble-spec-sheet-workflow.yml
  title: MobileAPI Assemble Device Spec Sheet
  type: Arazzo
  url: arazzo/mobileapi-dev-assemble-spec-sheet-workflow.yml
- group: design
  href: https://artifacts.apis.io/mobileapi-dev/arazzo/mobileapi-dev-autocomplete-resolve-device-workflow.yml
  title: MobileAPI Autocomplete and Resolve Device
  type: Arazzo
  url: arazzo/mobileapi-dev-autocomplete-resolve-device-workflow.yml
- group: design
  href: https://artifacts.apis.io/mobileapi-dev/arazzo/mobileapi-dev-browse-manufacturer-catalog-workflow.yml
  title: MobileAPI Browse a Manufacturer Catalog
  type: Arazzo
  url: arazzo/mobileapi-dev-browse-manufacturer-catalog-workflow.yml
- group: design
  href: https://artifacts.apis.io/mobileapi-dev/arazzo/mobileapi-dev-browse-type-year-workflow.yml
  title: MobileAPI Browse Devices by Type and Year
  type: Arazzo
  url: arazzo/mobileapi-dev-browse-type-year-workflow.yml
- group: design
  href: https://artifacts.apis.io/mobileapi-dev/arazzo/mobileapi-dev-search-device-detail-workflow.yml
  title: MobileAPI Search Device and Load Full Detail
  type: Arazzo
  url: arazzo/mobileapi-dev-search-device-detail-workflow.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/mobileapidev
- group: start
  title: ''
  type: Portal
  url: https://mobileapi.dev/
- group: docs
  title: ''
  type: Documentation
  url: https://mobileapi.dev/docs/
- group: commercial
  title: ''
  type: Pricing
  url: https://mobileapi.dev/#pricing
- group: commercial
  title: ''
  type: Plans
  url: https://mobileapi.dev/#pricing
- group: start
  title: ''
  type: Signup
  url: https://mobileapi.dev/signup/
- group: start
  title: ''
  type: Login
  url: https://mobileapi.dev/signin/
- group: company
  title: ''
  type: Blog
  url: https://mobileapi.dev/blog/
- group: operate
  title: ''
  type: Support
  url: mailto:support@mobileapi.dev
- group: operate
  title: ''
  type: Contact
  url: mailto:support@mobileapi.dev
- group: operate
  title: ''
  type: StatusPage
  url: https://mobileapi.cronitorstatus.com/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/MobileAPI-dev
- group: build
  title: ''
  type: GitHubRepository
  url: https://github.com/MobileAPI-dev/mobileapi-examples
- group: build
  title: ''
  type: CodeExamples
  url: https://github.com/MobileAPI-dev/mobileapi-examples
- group: commercial
  title: ''
  type: TermsOfService
  url: https://mobileapi.dev/legal/terms-of-service/
- group: company
  title: ''
  type: Twitter
  url: https://twitter.com/mobileapidev
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/@MobileAPIdev
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://app.getterms.io/view/AG2Np/privacy/en-us
- group: commercial
  title: ''
  type: Plans
  url: ''
- group: operate
  title: ''
  type: RateLimits
  url: ''
- group: design
  href: https://artifacts.apis.io/mobileapi-dev/rules/mobileapi-rules.yml
  title: ''
  type: SpectralRules
  url: rules/mobileapi-rules.yml
- group: commercial
  href: https://artifacts.apis.io/mobileapi-dev/plans/mobileapi-dev-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/mobileapi-dev-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/mobileapi-dev/rate-limits/mobileapi-dev-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/mobileapi-dev-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/mobileapi-dev/finops/mobileapi-dev-finops.yml
  title: ''
  type: FinOps
  url: finops/mobileapi-dev-finops.yml
- group: agent
  title: ''
  type: LlmsText
  url: https://mobileapi.dev/llms.txt
- group: commercial
  href: https://artifacts.apis.io/mobileapi-dev/terms/mobileapi-dev-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/mobileapi-dev-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/mobileapi-dev/privacy/mobileapi-dev-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/mobileapi-dev-privacy-policy.yml
- group: commercial
  href: https://artifacts.apis.io/mobileapi-dev/data-license/mobileapi-dev-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/mobileapi-dev-data-license.yml
created: '2026-05-06'
description: MobileAPI.dev is a commercial REST API that provides structured device specifications, product images, and metadata for smartphones, tablets, smartwatches, and laptops across hundreds of brands. It exposes normalized spec categories per device (Network, Body, Display, Platform, Memory, Main Camera, Selfie Camera, Sound, Comms, Features, Battery, Misc), fuzzy search, autocomplete, manufacturer indices, and a natural-language AI query endpoint, replacing in-house scraping of GSMArena-style sources for device-catalog, comparison, e-commerce, trade-in, repair, and insurance applications.
examples:
- key_count: 3
  name: Mobileapi Ai Query Example
  slug: mobileapi-ai-query-example
- key_count: 29
  name: Mobileapi Device Example
  slug: mobileapi-device-example
- key_count: 4
  name: Mobileapi Devicelist Example
  slug: mobileapi-devicelist-example
- key_count: 4
  name: Mobileapi Manufacturer Example
  slug: mobileapi-manufacturer-example
features:
- description: 31,500+ smartphones, tablets, smartwatches, and laptops across 200+ brands including Apple, Samsung, Google, OnePlus, Xiaomi, Huawei, Realme, and Infinix.
  name: Comprehensive Device Database
- description: Each device returns structured data across Network, Body, Display, Platform, Memory, Main Camera, Selfie Camera, Sound, Comms, Features, Battery, and Misc with dedicated per-category endpoints.
  name: Twelve Normalized Spec Categories
- description: Multiple official product images per device, returned as base64-encoded payloads plus 100x100 thumbnails, eliminating the need to host an image CDN.
  name: Embedded Product Images
- description: Manufacturer-aware search tolerates typos, partial names, and model number variations; a separate autocomplete endpoint powers search-as-you-type UIs.
  name: Fuzzy Search and Autocomplete
- description: A /devices/ai-query/ endpoint translates plain-English questions like 'phones with 8GB+ RAM under 200g' or 'best camera phones from 2024' into structured device results (paid plans only).
  name: AI Natural-Language Query
- description: Dedicated endpoints to list devices by manufacturer, launch year, or device type for building brand pages, new releases feeds, or category navigation.
  name: Browse-By Indices
- description: API keys can be supplied via Authorization Token, Authorization Bearer, or a key= query parameter fallback; both header formats are equivalent.
  name: Token or Bearer Authentication
- description: Every response includes X-RateLimit-Limit, X-RateLimit-Remaining, and X-RateLimit-Reset so clients can self-throttle; quota exceedance returns HTTP 429.
  name: Rate-Limit Headers
- description: A /demo-x7k9m2p4/devices/ mirror of the authenticated tree allows zero-key evaluation of every endpoint shape before signing up.
  name: Demo Endpoints (No Key Required)
- description: GET /me/ returns plan, quota, and usage metadata for the authenticated key.
  name: Account Introspection
- description: Real-time Cronitor-hosted status page with 99.9% uptime guarantee on Business and Enterprise tiers.
  name: Status Page and Uptime
finops:
- has_sources: true
  method: derived
  name: MobileAPI.dev Finops
  primary_unit: subscription
  service_category: ''
  slug: mobileapi-dev-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/mobileapi-dev.png
integrations:
- description: Documented cURL recipes for /devices/search/ and other endpoints with Content-Type application/json and query-parameter API keys.
  name: cURL
- description: Documented fetch-based examples for browser and Node.js integrations.
  name: JavaScript / Fetch
- description: Documented Python requests snippets for device search and retrieval.
  name: Python / Requests
- description: Documented PHP file_get_contents plus http_build_query examples.
  name: PHP
- description: Stripe-hosted checkout flow handles plan upgrades and recurring billing (referenced in CSP allowlist and /payment_successful callback).
  name: Stripe
- description: In-app support widget powered by Help Scout for paid-plan ticketing.
  name: Help Scout Beacon
- description: Public uptime and incident history hosted on Cronitor at mobileapi.cronitorstatus.com.
  name: Cronitor Status Page
- description: Terms of Service and Privacy Policy hosted on GetTerms.io.
  name: GetTerms.io
json_schemas:
- name: Battery
  property_count: 3
  slug: mobileapi-battery
- name: Body
  property_count: 6
  slug: mobileapi-body
- name: Comms
  property_count: 7
  slug: mobileapi-comms
- name: AuthToken
  property_count: 3
  slug: mobileapi-dev-auth-token
- name: FirewallAPILog
  property_count: 7
  slug: mobileapi-dev-firewall-apilog
- name: ManufacturerList
  property_count: 3
  slug: mobileapi-dev-manufacturer-list
- name: Device
  property_count: 29
  slug: mobileapi-device
- name: DeviceList
  property_count: 16
  slug: mobileapi-devicelist
- name: Display
  property_count: 6
  slug: mobileapi-display
- name: Features
  property_count: 3
  slug: mobileapi-features
- name: Image
  property_count: 5
  slug: mobileapi-image
- name: MainCamera
  property_count: 4
  slug: mobileapi-maincamera
- name: Manufacturer
  property_count: 4
  slug: mobileapi-manufacturer
- name: Memory
  property_count: 4
  slug: mobileapi-memory
- name: Misc
  property_count: 5
  slug: mobileapi-misc
- name: Network
  property_count: 7
  slug: mobileapi-network
- name: Platform
  property_count: 5
  slug: mobileapi-platform
- name: SelfieCamera
  property_count: 4
  slug: mobileapi-selfiecamera
- name: Sound
  property_count: 3
  slug: mobileapi-sound
json_structures:
- name: Mobileapi Battery Structure
  property_count: 0
  slug: mobileapi-battery-structure
- name: Mobileapi Body Structure
  property_count: 0
  slug: mobileapi-body-structure
- name: Mobileapi Comms Structure
  property_count: 0
  slug: mobileapi-comms-structure
- name: Mobileapi Device Structure
  property_count: 0
  slug: mobileapi-device-structure
- name: Mobileapi Devicelist Structure
  property_count: 0
  slug: mobileapi-devicelist-structure
- name: Mobileapi Display Structure
  property_count: 0
  slug: mobileapi-display-structure
- name: Mobileapi Features Structure
  property_count: 0
  slug: mobileapi-features-structure
- name: Mobileapi Image Structure
  property_count: 0
  slug: mobileapi-image-structure
- name: Mobileapi Maincamera Structure
  property_count: 0
  slug: mobileapi-maincamera-structure
- name: Mobileapi Manufacturer Structure
  property_count: 0
  slug: mobileapi-manufacturer-structure
- name: Mobileapi Memory Structure
  property_count: 0
  slug: mobileapi-memory-structure
- name: Mobileapi Misc Structure
  property_count: 0
  slug: mobileapi-misc-structure
- name: Mobileapi Network Structure
  property_count: 0
  slug: mobileapi-network-structure
- name: Mobileapi Platform Structure
  property_count: 0
  slug: mobileapi-platform-structure
- name: Mobileapi Selfiecamera Structure
  property_count: 0
  slug: mobileapi-selfiecamera-structure
- name: Mobileapi Sound Structure
  property_count: 0
  slug: mobileapi-sound-structure
jsonld:
- class_count: 43
  name: Mobileapi Dev Context
  property_count: 7
  slug: mobileapi-dev-context
layout: provider
modified: '2026-12-24'
name: MobileAPI.dev
nav: Providers
network: true
overview: 'MobileAPI.dev publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 10 APIs, including API Token Auth API, Demo X7k9m2p4 API, Devices API, and 7 more. Tagged areas include Data API, Developer Tools, Device Specifications, Mobile Data, and Phone Specs.


  The MobileAPI.dev catalog on APIs.io includes 1 JSON-LD context and 3 Spectral governance rulesets.


  MobileAPI.dev''s developer surface includes sandbox, authentication, developer portal, documentation, pricing, signup flow, engineering blog, and 53 more developer resources.'
plans:
- name: MobileAPI.dev Plans Pricing
  plan_count: 3
  slug: mobileapi-dev-plans-pricing
- name: MobileAPI.dev Price Estimates
  plan_count: 0
  slug: mobileapi-dev-price-estimates
random_paper: 30
rate_limits:
- limit_count: 6
  name: MobileAPI.dev Rate Limits
  slug: mobileapi-dev-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: MobileAPI.dev — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 4
  slug: mobileapi-dev-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 100
  extends:
  - spectral:oas
  name: MobileAPI.dev API Rules
  rule_count: 59
  severity_counts:
    error: 54
    hint: 0
    info: 1
    warn: 4
  slug: mobileapi-dev-rules
- authorship: unmarked
  effective_rule_count: 52
  extends:
  - spectral:oas
  name: MobileAPI.dev — mobileapi rules
  rule_count: 11
  severity_counts:
    error: 3
    hint: 0
    info: 4
    warn: 4
  slug: mobileapi-rules
score:
  band: exemplar
  composite: 68.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.53
      facet: regulatory
      mean: 15.1
      score: 32.0
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 66.95
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 68.78
  coverage:
    artifact_dirs: 46
    catalog_earned: 86.8
    catalog_earned_first_party: 24.0
    catalog_gap: 28.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 10.5
  facets:
    access_clarity: 74.5
    contract_governance: 35.6
    contract_quality: 69.7
    developer_ergonomics: 72.7
    discoverability: 83.9
    operational_transparency: 57.1
  previous_composite: 58.3
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 90.0
      total: 10
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 32.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: rising
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/mobileapi-dev/mobileapi-dev-2026-06-20T185631.png
security:
- kind: authentication
  name: MobileAPI.dev Authentication
  slug: mobileapi-dev-authentication
  summary_line: apiKey · 3 schemes
- kind: domain-security
  name: MobileAPI.dev Domain Security
  slug: mobileapi-dev-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: MobileAPI.dev Vulnerability Disclosure
  slug: mobileapi-dev-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 6
skills:
- name: mobileapi-dev-ai-query
  slug: mobileapi-dev-ai-query
  url: https://artifacts.apis.io/mobileapi-dev/skills/mobileapi-dev-ai-query.md
- name: mobileapi-dev-assemble-spec-sheet
  slug: mobileapi-dev-assemble-spec-sheet
  url: https://artifacts.apis.io/mobileapi-dev/skills/mobileapi-dev-assemble-spec-sheet.md
- name: mobileapi-dev-autocomplete-resolve-device
  slug: mobileapi-dev-autocomplete-resolve-device
  url: https://artifacts.apis.io/mobileapi-dev/skills/mobileapi-dev-autocomplete-resolve-device.md
- name: mobileapi-dev-browse-manufacturer-catalog
  slug: mobileapi-dev-browse-manufacturer-catalog
  url: https://artifacts.apis.io/mobileapi-dev/skills/mobileapi-dev-browse-manufacturer-catalog.md
- name: mobileapi-dev-browse-type-year
  slug: mobileapi-dev-browse-type-year
  url: https://artifacts.apis.io/mobileapi-dev/skills/mobileapi-dev-browse-type-year.md
- name: mobileapi-dev-search-device-detail
  slug: mobileapi-dev-search-device-detail
  url: https://artifacts.apis.io/mobileapi-dev/skills/mobileapi-dev-search-device-detail.md
slug: mobileapi-dev
tags:
- Data API
- Developer Tools
- Device Specifications
- Mobile Data
- Phone Specs
- REST API
- Software-as-a-Service
use_cases:
- description: Power product catalog and side-by-side spec comparison pages with up-to-date specs and images for current and historical devices.
  name: Device Catalog and Comparison Sites
- description: Identify a device by name, model number, or autocomplete suggestion and pull structured specs for valuation and resale workflows.
  name: Trade-In and Buyback Platforms
- description: Look up displays, batteries, cameras, and connectivity details to drive parts selection and pricing in repair-shop applications.
  name: Repair and Service Workflows
- description: Resolve user-supplied device names to canonical models and risk-tier specs for handset insurance and warranty premium calculations.
  name: Insurance and Warranty Quoting
- description: Auto-fill product detail pages with normalized specs and base64 images for marketplace listings, retail sites, and affiliate stores.
  name: E-commerce Product Pages
- description: Use the AI natural-language query endpoint to power conversational device recommendations grounded in real specifications.
  name: AI Assistants and Recommender Bots
- description: Match the network bands (2G/3G/4G/5G) of a customer's device against carrier coverage to drive bring-your-own-device flows.
  name: Carrier and MVNO Compatibility Tools
- description: Embed structured spec sheets in reviews and news posts without scraping or maintaining an in-house spec database.
  name: Reviews and Tech Editorial Sites
website: https://www.mobileapi.dev/
---
