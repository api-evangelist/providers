---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: na
    dynamic_client_registration: true
    error_semantics: false
    event_surface_described: false
    idempotency: na
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 40.5
  scored_at: '2026-12-26'
api_count: 3
apis:
- description: The Developer Portal API from RateGain — 1 operation(s) for developer portal.
  name: RateGain Developer Portal API
  slug: rategain-developer-portal-api
- description: The Our Products API from RateGain — 7 operation(s) for our products.
  name: RateGain Our Products API
  slug: rategain-our-products-api
- description: The Ultradirect API from RateGain — 1 operation(s) for ultradirect.
  name: RateGain Ultradirect API
  slug: rategain-ultradirect-api
artifact_total: 9
common:
- group: other
  href: https://artifacts.apis.io/rategain/vendors/rategain-vendors.yml
  title: ''
  type: Vendors
  url: vendors/rategain-vendors.yml
- group: design
  href: https://artifacts.apis.io/rategain/rules/rategain-rules.yml
  title: ''
  type: Spectral
  url: rules/rategain-rules.yml
- group: design
  href: https://artifacts.apis.io/rategain/json-ld/rategain-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/rategain-context.jsonld
- group: design
  href: https://artifacts.apis.io/rategain/vocabulary/rategain-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/rategain-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/rategain/data-model/rategain-data-model.yml
  title: ''
  type: DataModel
  url: data-model/rategain-data-model.yml
- group: auth
  href: https://artifacts.apis.io/rategain/authentication/rategain-authentication.yml
  title: ''
  type: Authentication
  url: authentication/rategain-authentication.yml
- group: design
  href: https://artifacts.apis.io/rategain/conformance/rategain-conformance.yml
  title: ''
  type: Conformance
  url: conformance/rategain-conformance.yml
- group: agent
  href: https://artifacts.apis.io/rategain/llms/rategain-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/rategain-llms.txt
- group: auth
  href: https://artifacts.apis.io/rategain/well-known/rategain-it-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/rategain-it-security.txt
- group: agent
  href: https://artifacts.apis.io/rategain/well-known/rategain-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/rategain-well-known.yml
- group: other
  href: https://artifacts.apis.io/rategain/hosts/rategain-hosts.yml
  title: ''
  type: Hosts
  url: hosts/rategain-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://rategain.com/terms-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://rategain.com/privacy-policy
- group: commercial
  title: ''
  type: Pricing
  url: https://rategain.com/plans/
- group: start
  title: ''
  type: Login
  url: https://content.rategain.com/shares/view/room/login/690b1b479886dc4f9eced3ce
- group: start
  title: ''
  type: GettingStarted
  url: https://developer.rategain.com/our-products/channel-manager/integration-and-onboarding-flow
- group: docs
  title: ''
  type: Documentation
  url: https://developer.rategain.com/
- group: auth
  href: https://artifacts.apis.io/rategain/security/rategain-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/rategain-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://rategain.com/
- group: commercial
  href: https://artifacts.apis.io/rategain/terms/rategain-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/rategain-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/rategain/privacy/rategain-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/rategain-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/rategain/eligibility/rategain-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/rategain-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/rategain/ai-preferences/rategain-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/rategain-ai-preferences.yml
coverage:
  checked: '2026-09-23'
  detail: Documentation pages exist but no OpenAPI or other machine-readable contract is published.
  evidence:
  - status: 200
    url: https://developer.rategain.com/our-products/smart-distribution/page/smart-distribution-api.md
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-09-23'
description: RateGain provides a comprehensive suite of hospitality and travel software solutions, including channel management, rate intelligence, revenue management, and marketing tools for hotels, OTAs, airlines, and car rentals. Their platform integrates with GDS, offers AI-driven concierge services, and supports data monetization and first‑party data enrichment for travel brands.
image: https://rategain.com/wp-content/uploads/2019/09/HOME-PAGE.jpg
json_schemas:
- name: GetOurProductsChannelManagerRgBridgeReservationRetrievalPull
  property_count: 1
  slug: rategain-get-our-products-channel-manager-rg-bridge-reservation-retrieval-pull
- name: GetOurProductsChannelManagerRgBridgeSupplyPushInterfaceSpeci
  property_count: 8
  slug: rategain-get-our-products-channel-manager-rg-bridge-supply-push-interface-speci
jsonld:
- class_count: 2
  name: Rategain Context
  property_count: 9
  slug: rategain-context
layout: provider
modified: '2026-09-23'
name: RateGain
nav: Providers
network: true
overview: 'RateGain is listed with 3 APIs on the [APIs.io](https://apis.io/) network: Developer Portal API, Our Products API, and Ultradirect API. Tagged areas include Company, Hospitality, Travel Tech, Software-as-a-Service, and Revenue Management.


  The RateGain catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  RateGain''s developer surface includes authentication, pricing, getting-started guide, documentation, and 19 more developer resources.'
random_paper: 3
rules:
- authorship: generated
  effective_rule_count: 49
  extends:
  - spectral:oas
  name: RateGain API Rules
  rule_count: 8
  severity_counts:
    error: 6
    hint: 0
    info: 1
    warn: 1
  slug: rategain-rules
score:
  band: thin
  composite: 29.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.44
      facet: regulatory
      mean: 15.1
      score: 18.0
      weight: 0.15
    base: 29.04
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 29.48
  coverage:
    artifact_dirs: 22
    catalog_earned: 54.8
    catalog_earned_first_party: 0.0
    catalog_gap: 60.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 23.4
    contract_governance: 22.0
    contract_quality: 23.7
    developer_ergonomics: 32.6
    discoverability: 80.4
    operational_transparency: 9.5
  previous_composite: 29.5
  provenance:
    conformance: derived
    contracts:
      callable: 0.0
      derived: 4
      marker_coverage: 100.0
      total: 4
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 18.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/rategain/rategain-2026-10-11T113139.png
security:
- kind: authentication
  name: RateGain Authentication
  slug: rategain-authentication
  summary_line: 3 schemes
- kind: domain-security
  name: RateGain Domain Security
  slug: rategain-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: rategain
tags:
- Company
- Hospitality
- Travel Tech
- Software-as-a-Service
- Revenue Management
website: https://rategain.com/
---
