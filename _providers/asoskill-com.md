---
access_model:
  confidence: high
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: half
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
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
    protected_resource_metadata: verified
    rate_limit_signal: verified
    ratelimit_headers_declared: full
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: true
    well_known_catalog: false
  schema_version: '0.2'
  score: 52.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 7
  human_in_the_loop: 1
  name: asoskill-com Agentic Access
  operation_count: 13
  slug: asoskill-com-agentic-access
  summary_line: 13 operations · 7 acting · 1 human-in-the-loop
api_count: 1
apis:
- baseURL: https://api.asoskill.com
  baseurl_source: declared
  description: Browser-assisted agent login and credential lifecycle
  name: asoskill-com Authentication API
  phrasing_intents:
  - id: startDeviceAuthorization
    intent: Start a browser-assisted agent login
    question: How does an agent log in to a user's account from a browser?
  - id: exchangeDeviceAuthorization
    intent: Exchange a device login for an API key
    question: How does an agent get an API key after the user approves the login?
  - id: revokeCurrentCredential
    intent: Revoke the current API key
    question: How do I revoke the API key I'm currently calling with?
  phrasing_ops: 3
  slug: asoskill-com-authentication-api
- baseURL: https://api.asoskill.com
  baseurl_source: declared
  conformant_ops: 1
  description: Credit-pack discovery and Polar Checkout
  name: asoskill-com Billing API
  phrasing_intents:
  - id: billingPacks
    intent: List prepaid credit packs
    question: Which prepaid credit packs are available to buy?
  - id: checkout
    intent: Buy a prepaid credit pack
    question: How do I purchase a credit pack?
  phrasing_ops: 2
  slug: asoskill-com-billing-api
- baseURL: https://api.asoskill.com
  baseurl_source: declared
  description: API-key credit balance and usage
  name: asoskill-com Credits API
  phrasing_intents:
  - id: credits
    intent: Check my credit balance
    question: How many credits do I have left on my account?
  phrasing_ops: 1
  slug: asoskill-com-credits-api
- baseURL: https://api.asoskill.com
  baseurl_source: declared
  description: Metered App Store keyword and app data endpoints
  name: asoskill-com Data API
  phrasing_intents:
  - id: search
    intent: Search the App Store and score keyword difficulty
    question: How hard is it to rank for a given App Store keyword?
  - id: autocomplete
    intent: Get App Store keyword autocomplete suggestions
    question: What does the App Store suggest when I type a keyword?
  - id: popularity
    intent: Score a keyword's popularity
    question: How popular is a particular App Store keyword?
  - id: lookupApps
    intent: Look up App Store metadata for apps
    question: How do I get detailed metadata for several App Store apps at once?
  phrasing_ops: 4
  slug: asoskill-com-data-api
- baseURL: https://api.asoskill.com
  baseurl_source: declared
  description: OAuth-protected Model Context Protocol endpoint for AI clients
  name: asoskill-com MCP API
  phrasing_intents:
  - id: mcp
    intent: Call the hosted ASO Skill MCP server
    question: How do I send a streamable MCP request to the ASO Skill server?
  phrasing_ops: 1
  slug: asoskill-com-mcp-api
- baseURL: https://api.asoskill.com
  baseurl_source: declared
  conformant_ops: 2
  description: Unauthenticated service availability
  name: asoskill-com Operations API
  phrasing_intents:
  - id: discoverApi
    intent: Browse the public ASO Skill API
    question: Where are the developer guide and OpenAPI contract for ASO Skill?
  - id: health
    intent: Check public API availability
    question: Is the public ASO Skill API up?
  phrasing_ops: 2
  slug: asoskill-com-operations-api
artifact_total: 27
common:
- group: other
  href: https://artifacts.apis.io/asoskill-com/capabilities/asoskill-com-capability-edges.yml
  title: asoskill-com Business Capability Map
  type: CapabilityMap
  url: capabilities/asoskill-com-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/asoskill-com/agentic-access/asoskill-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/asoskill-com-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/asoskill-com/plans/asoskill-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/asoskill-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/asoskill-com/rules/asoskill-com-rules.yml
  title: ''
  type: Spectral
  url: rules/asoskill-com-rules.yml
- group: design
  href: https://artifacts.apis.io/asoskill-com/json-ld/asoskill-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/asoskill-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/asoskill-com/vocabulary/asoskill-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/asoskill-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/asoskill-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/asoskill-com/data-model/asoskill-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/asoskill-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/asoskill-com/errors/asoskill-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/asoskill-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/asoskill-com/conformance/asoskill-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/asoskill-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/asoskill-com/llms/asoskill-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/asoskill-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/asoskill-com/well-known/asoskill-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/asoskill-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/asoskill-com/hosts/asoskill-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/asoskill-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/asoskill-com/vendors/asoskill-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/asoskill-com-vendors.yml
- group: start
  title: ''
  type: Login
  url: https://www.asoskill.com/api/auth/login
- group: auth
  href: https://artifacts.apis.io/asoskill-com/scopes/asoskill-com-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/asoskill-com-scopes.yml
- group: auth
  href: https://artifacts.apis.io/asoskill-com/authentication/asoskill-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/asoskill-com-authentication.yml
- group: auth
  href: https://artifacts.apis.io/asoskill-com/security/asoskill-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/asoskill-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://asoskill.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://www.asoskill.com/developers
- group: docs
  title: ''
  type: APIReference
  url: https://www.asoskill.com/openapi.yaml
- group: start
  title: ''
  type: GettingStarted
  url: https://www.asoskill.com/skill
- group: operate
  title: ''
  type: Support
  url: https://www.asoskill.com/support
- group: commercial
  title: ''
  type: Pricing
  url: https://www.asoskill.com/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.asoskill.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.asoskill.com/privacy
- group: commercial
  href: https://artifacts.apis.io/asoskill-com/terms/asoskill-com-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/asoskill-com-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/asoskill-com/privacy/asoskill-com-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/asoskill-com-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/asoskill-com/eligibility/asoskill-com-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/asoskill-com-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/asoskill-com/data-license/asoskill-com-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/asoskill-com-data-license.yml
created: '2026-10-30'
description: ASO Skill provides a compact, typed HTTP API for current App Store search results, autocomplete suggestions, keyword difficulty, popularity, and app metadata. Operated by Hesselbom Tech AB in Sweden, the service offers predictable JSON, explicit caching, credit‑based usage, and a public OpenAPI contract for integration with AI agents and scripts.
finops:
- has_sources: true
  method: derived
  name: asoskill-com Finops
  primary_unit: subscription
  service_category: ''
  slug: asoskill-com-finops
  template: false
image: https://www.asoskill.com/og-image-v2.png
json_schemas:
- name: ApiDiscoveryResponse
  property_count: 12
  slug: asoskill-com-api-discovery-response
- name: AutocompleteResponse
  property_count: 8
  slug: asoskill-com-autocomplete-response
- name: BillingPacksResponse
  property_count: 6
  slug: asoskill-com-billing-packs-response
- name: CheckoutRequest
  property_count: 1
  slug: asoskill-com-checkout-request
- name: CheckoutResponse
  property_count: 3
  slug: asoskill-com-checkout-response
- name: CreditsResponse
  property_count: 3
  slug: asoskill-com-credits-response
- name: DeviceAuthorizationResponse
  property_count: 6
  slug: asoskill-com-device-authorization-response
- name: DeviceTokenResponse
  property_count: 3
  slug: asoskill-com-device-token-response
- name: PopularityResponse
  property_count: 10
  slug: asoskill-com-popularity-response
- name: SearchResponse
  property_count: 9
  slug: asoskill-com-search-response
jsonld:
- class_count: 36
  name: Asoskill Com Context
  property_count: 105
  slug: asoskill-com-context
layout: provider
modified: '2026-10-30'
name: asoskill-com
nav: Providers
network: true
overview: 'asoskill-com publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 6 APIs, including Authentication API, Billing API, Credits API, and 3 more. Tagged areas include Company, ASO, App Store, and Data.


  The asoskill-com catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  asoskill-com''s developer surface includes authentication, API reference, getting-started guide, support, pricing, and 25 more developer resources.'
plans:
- name: asoskill-com Plans Pricing
  plan_count: 4
  slug: asoskill-com-plans-pricing
random_paper: 30
rate_limits:
- limit_count: 1
  name: asoskill-com Rate Limits
  slug: asoskill-com-rate-limits
rules:
- authorship: generated
  effective_rule_count: 59
  extends:
  - spectral:oas
  name: asoskill-com API Rules
  rule_count: 18
  severity_counts:
    error: 16
    hint: 0
    info: 1
    warn: 1
  slug: asoskill-com-rules
scopes:
- name: asoskill-com Scopes
  scope_count: 2
  slug: asoskill-com-scopes
  summary_line: 2 scopes · authorizationCode
score:
  band: strong
  composite: 60.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.94
      facet: regulatory
      mean: 15.1
      score: 28.0
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 58.96
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 60.18
  coverage:
    artifact_dirs: 40
    catalog_earned: 80.8
    catalog_earned_first_party: 20.0
    catalog_gap: 34.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 80.9
    contract_governance: 22.0
    contract_quality: 77.1
    developer_ergonomics: 59.8
    discoverability: 64.3
    operational_transparency: 19.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 60.2
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 7
    mcp: derived
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 28.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/asoskill-com/asoskill-com-2026-11-03T121208.png
security:
- kind: authentication
  name: asoskill-com Authentication
  slug: asoskill-com-authentication
  summary_line: http/oauth2 · 2 schemes
- kind: domain-security
  name: asoskill-com Domain Security
  slug: asoskill-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 2
skills:
- name: discover-skill
  slug: asoskill-com-discover-skill
  url: https://artifacts.apis.io/asoskill-com/skills/asoskill-com-discover-skill.md
- name: aso-skill-search
  slug: asoskill-com-search-skill
  url: https://artifacts.apis.io/asoskill-com/skills/asoskill-com-search-skill.md
slug: asoskill-com
tags:
- Company
- ASO
- App Store
- Data
website: https://asoskill.com/
---
