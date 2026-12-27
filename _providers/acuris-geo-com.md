---
access_model:
  confidence: medium
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: verified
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
    markdown_negotiation: na
    mcp_registry_listing: hosted
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: true
    well_known_catalog: false
  schema_version: '0.2'
  score: 41.4
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 5
  human_in_the_loop: 0
  name: acuris-geo-com Agentic Access
  operation_count: 23
  slug: acuris-geo-com-agentic-access
  summary_line: 23 operations · 5 acting
api_count: 1
apis:
- baseURL: https://api.acuris-geo.com
  baseurl_source: declared
  description: Key check and account-related helpers
  name: acuris-geo-com Account API
  phrasing_intents:
  - id: checkKey
    intent: Check whether my API key is active
    question: Is my API key still active and how many transactions does it have left?
  - id: accountBalances
    intent: See my account's transaction pools and trial
    question: How many lookups are left on my account's transaction pools?
  - id: meUsage
    intent: See my own API usage history
    question: How many calls has my own API key made recently?
  - id: devKey
    intent: Get a free evaluation key
    question: How do I get a free evaluation key without signing up?
  phrasing_ops: 4
  slug: acuris-geo-com-account-api
- baseURL: https://api.acuris-geo.com
  baseurl_source: declared
  description: Stripe-hosted self-serve subscription checkout
  name: acuris-geo-com Billing API
  phrasing_intents:
  - id: stripeCreateCheckoutSession
    intent: Start a Stripe Checkout subscription
    question: How do I start a Stripe Checkout session for a self-serve plan?
  phrasing_ops: 1
  slug: acuris-geo-com-billing-api
- baseURL: https://api.acuris-geo.com
  baseurl_source: declared
  conformant_ops: 0
  description: Client configuration for forms
  name: acuris-geo-com Config API
  phrasing_intents:
  - id: countryConfig
    intent: Get the address form order and examples per country
    question: In what order should address fields be presented for a given country?
  phrasing_ops: 1
  slug: acuris-geo-com-config-api
- baseURL: https://api.acuris-geo.com
  baseurl_source: declared
  conformant_ops: 2
  description: Rooftop / reference-database geocoding
  name: acuris-geo-com Geocoding API
  phrasing_intents:
  - id: geocode
    intent: Geocode an address in any supported country
    question: How do I turn a free-text address into coordinates anywhere in the world?
  - id: geocodeUsa
    intent: Geocode a US address
    question: How do I geocode a US address with a house number, city and state?
  - id: reverseGeocode
    intent: Find the address nearest a coordinate
    question: What is the nearest address to a given latitude and longitude?
  - id: geocodeCredits
    intent: Check geocoding credits
    question: How many geocoding credits do I have left?
  - id: geocodeUk
    intent: Geocode a UK address
    question: How do I geocode a UK address and get its Royal Mail PAF UDPRN?
  phrasing_ops: 5
  slug: acuris-geo-com-geocoding-api
- baseURL: https://api.acuris-geo.com
  baseurl_source: declared
  description: UK postcode → all addresses (Royal Mail PAF)
  name: acuris-geo-com Postcode lookup API
  phrasing_intents:
  - id: postcodeLookup
    intent: List every address at a UK postcode
    question: How do I get every Royal Mail delivery point for a UK postcode?
  phrasing_ops: 1
  slug: acuris-geo-com-postcode-lookup-api
- baseURL: https://api.acuris-geo.com
  baseurl_source: declared
  description: Autocomplete-style suggestions
  name: acuris-geo-com Suggest API
  phrasing_intents:
  - id: suggest
    intent: Suggest addresses for autocomplete
    question: How do I build an address autocomplete that works in the USA?
  - id: widgetToken
    intent: Mint a widget token for the address widget
    question: How does the on-page address widget get authenticated?
  phrasing_ops: 2
  slug: acuris-geo-com-suggest-api
- baseURL: https://api.acuris-geo.com
  baseurl_source: declared
  conformant_ops: 1
  description: Address validation and free-tier transactions
  name: acuris-geo-com Validation API
  phrasing_intents:
  - id: validateAddress
    intent: Validate a single address
    question: How do I check whether a single address is valid in a given country?
  - id: validateCredits
    intent: Check free validations remaining
    question: How many free address validations can I still run today?
  - id: validateAddressBatch
    intent: Validate up to 200 addresses at once
    question: Can I validate a batch of addresses in one request?
  - id: validateAddressCreateJob
    intent: Submit a large async address-validation job
    question: How do I validate a list of more than 200 addresses?
  - id: validateAddressGetJob
    intent: Get the results of an async validation job
    question: Where do I get the results of a large address-validation job?
  phrasing_ops: 5
  slug: acuris-geo-com-validation-api
- baseURL: https://api.acuris-geo.com
  baseurl_source: declared
  description: Stable `/v1/*` mirrors of the core endpoints. Behaviour is identical to the unversioned routes above — same engine, same response schema — but the path is guaranteed not to change, so prefer these for
  name: acuris-geo-com Versioned aliases (v1) API
  phrasing_intents:
  - id: validateAddressV1
    intent: Validate an address
    question: How do I check whether an address is valid in a given country?
  - id: validateAddressBatchV1
    intent: Validate up to 200 addresses at once
    question: Can I validate a batch of addresses in a single request?
  - id: geocodeV1
    intent: Geocode an address
    question: How do I turn an address into latitude and longitude?
  - id: reverseGeocodeV1
    intent: Find addresses near a coordinate
    question: Which addresses are near a given latitude and longitude?
  phrasing_ops: 4
  slug: acuris-geo-com-versioned-aliases-v1-api
artifact_total: 28
common:
- group: other
  href: https://artifacts.apis.io/acuris-geo-com/capabilities/acuris-geo-com-capability-edges.yml
  title: acuris-geo-com Business Capability Map
  type: CapabilityMap
  url: capabilities/acuris-geo-com-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/acuris-geo-com/agentic-access/acuris-geo-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/acuris-geo-com-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/acuris-geo-com/plans/acuris-geo-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/acuris-geo-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/acuris-geo-com/rules/acuris-geo-com-rules.yml
  title: ''
  type: Spectral
  url: rules/acuris-geo-com-rules.yml
- group: design
  href: https://artifacts.apis.io/acuris-geo-com/json-ld/acuris-geo-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/acuris-geo-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/acuris-geo-com/vocabulary/acuris-geo-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/acuris-geo-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/acuris-geo-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/acuris-geo-com/data-model/acuris-geo-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/acuris-geo-com-data-model.yml
- group: auth
  href: https://artifacts.apis.io/acuris-geo-com/authentication/acuris-geo-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/acuris-geo-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/acuris-geo-com/errors/acuris-geo-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/acuris-geo-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/acuris-geo-com/conformance/acuris-geo-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/acuris-geo-com-conformance.yml
- group: build
  href: https://artifacts.apis.io/acuris-geo-com/mcp/acuris-geo-com-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/acuris-geo-com-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/acuris-geo-com/mcp/acuris-geo-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/acuris-geo-com-mcp.yml
- group: other
  href: https://artifacts.apis.io/acuris-geo-com/hosts/acuris-geo-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/acuris-geo-com-hosts.yml
- group: build
  href: https://artifacts.apis.io/acuris-geo-com/packages/acuris-geo-com-packages.yml
  title: ''
  type: SDKs
  url: packages/acuris-geo-com-packages.yml
- group: build
  href: https://artifacts.apis.io/acuris-geo-com/packages/acuris-geo-com-packages.yml
  title: ''
  type: Packages
  url: packages/acuris-geo-com-packages.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.acuris-geo.com/terms/
- group: operate
  title: ''
  type: Support
  url: https://api.acuris-geo.com/support
- group: operate
  title: ''
  type: StatusPage
  url: https://api.acuris-geo.com/status
- group: start
  title: ''
  type: Sandbox
  url: https://api.acuris-geo.com/console
- group: start
  title: ''
  type: Login
  url: https://api.acuris-geo.com/login
- group: other
  title: ''
  type: Leadership
  url: https://www.acuris-geo.com/team/
- group: auth
  href: https://artifacts.apis.io/acuris-geo-com/security/acuris-geo-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/acuris-geo-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://acuris-geo.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://api.acuris-geo.com/docs
- group: docs
  title: ''
  type: APIReference
  url: https://api.acuris-geo.com/docs
- group: start
  title: ''
  type: GettingStarted
  url: https://api.acuris-geo.com/docs
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Acuris-GmbH
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.acuris-geo.com/privacy-policy/
- group: commercial
  href: https://artifacts.apis.io/acuris-geo-com/terms/acuris-geo-com-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/acuris-geo-com-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/acuris-geo-com/privacy/acuris-geo-com-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/acuris-geo-com-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/acuris-geo-com/eligibility/acuris-geo-com-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/acuris-geo-com-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/acuris-geo-com/ai-preferences/acuris-geo-com-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/acuris-geo-com-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/acuris-geo-com/data-license/acuris-geo-com-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/acuris-geo-com-data-license.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/acuris-gmbh/acuris-agent-context
created: '2026-10-30'
description: Acuris Geo provides developer APIs for global address validation and geocoding across more than 240 countries, delivering point-coordinate precision, forward and reverse geocoding, UK Royal Mail PAF data (UDPRN/UPRN), and eIDAS 2.0 EUDI Wallet verification. The service offers real-time responses and includes an open-source MCP server for AI assistants such as Claude, Cursor, and Copilot. It serves worldwide customers seeking reliable location data and compliance-ready address services.
finops:
- has_sources: true
  method: derived
  name: acuris-geo-com Finops
  primary_unit: subscription
  service_category: ''
  slug: acuris-geo-com-finops
  template: false
image: https://www.acuris-geo.com/wp-content/uploads/2026/05/acuris-mark.png
json_schemas:
- name: DevKeyResponse
  property_count: 14
  slug: acuris-geo-com-dev-key-response
- name: ForwardGeocodeResponse
  property_count: 27
  slug: acuris-geo-com-forward-geocode-response
- name: GeocodeResponse
  property_count: 27
  slug: acuris-geo-com-geocode-response
- name: PostcodeAddress
  property_count: 20
  slug: acuris-geo-com-postcode-address
- name: ReverseResponse
  property_count: 20
  slug: acuris-geo-com-reverse-response
- name: SuggestItem
  property_count: 47
  slug: acuris-geo-com-suggest-item
- name: ValidateResponse
  property_count: 70
  slug: acuris-geo-com-validate-response
jsonld:
- class_count: 28
  name: Acuris Geo Com Context
  property_count: 193
  slug: acuris-geo-com-context
layout: provider
mcp_servers:
- description: Remote MCP server at api.acuris-geo.com requiring an API key.
  name: acuris-geo-com MCP Server
  slug: acuris-geo-com-mcp-yml
modified: '2026-10-30'
name: acuris-geo-com
nav: Providers
network: true
overview: 'acuris-geo-com publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 8 APIs, including Account API, Billing API, Config API, and 5 more. Tagged areas include Company, Geocoding, Address Validation, and Location Data.


  The acuris-geo-com catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  acuris-geo-com''s developer surface includes authentication, support, sandbox, API reference, getting-started guide, and 30 more developer resources.'
plans:
- name: acuris-geo-com Plans Pricing
  plan_count: 1
  slug: acuris-geo-com-plans-pricing
random_paper: 11
rate_limits:
- limit_count: 0
  name: acuris-geo-com Rate Limits
  slug: acuris-geo-com-rate-limits
rules:
- authorship: generated
  effective_rule_count: 56
  extends:
  - spectral:oas
  name: acuris-geo-com API Rules
  rule_count: 15
  severity_counts:
    error: 14
    hint: 0
    info: 1
    warn: 0
  slug: acuris-geo-com-rules
score:
  band: strong
  composite: 56.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.54
      facet: regulatory
      mean: 15.1
      score: 18.7
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 56.24
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 56.08
  coverage:
    artifact_dirs: 41
    catalog_earned: 68.0
    catalog_earned_first_party: 8.0
    catalog_gap: 47.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 66.0
    contract_governance: 33.3
    contract_quality: 70.1
    developer_ergonomics: 64.4
    discoverability: 61.7
    operational_transparency: 19.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 56.1
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 8
    mcp: first-party
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 18.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/acuris-geo-com/acuris-geo-com-2026-11-03T120226.png
security:
- kind: authentication
  name: acuris-geo-com Authentication
  slug: acuris-geo-com-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: acuris-geo-com Domain Security
  slug: acuris-geo-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 4
skills:
- name: geocode-address
  slug: acuris-geo-com-geocode_address
  url: https://artifacts.apis.io/acuris-geo-com/skills/acuris-geo-com-geocode_address.md
- name: reverse-geocode
  slug: acuris-geo-com-reverse_geocode
  url: https://artifacts.apis.io/acuris-geo-com/skills/acuris-geo-com-reverse_geocode.md
- name: suggest-addresses
  slug: acuris-geo-com-suggest
  url: https://artifacts.apis.io/acuris-geo-com/skills/acuris-geo-com-suggest.md
- name: validate-address
  slug: acuris-geo-com-validate_address
  url: https://artifacts.apis.io/acuris-geo-com/skills/acuris-geo-com-validate_address.md
slug: acuris-geo-com
tags:
- Company
- Geocoding
- Address Validation
- Location Data
website: https://acuris-geo.com/
---
