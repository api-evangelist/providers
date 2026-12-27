---
access_model:
  confidence: medium
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: false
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
    idempotency: documented
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: true
    well_known_catalog: true
  schema_version: '0.2'
  score: 34.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 7
  human_in_the_loop: 1
  name: VistaLink Agentic Access
  operation_count: 15
  slug: vistalink-com-agentic-access
  summary_line: 15 operations · 7 acting · 1 human-in-the-loop
api_count: 1
apis:
- baseURL: https://api.vistalink.com
  baseurl_source: declared
  description: The Account API from VistaLink, for account.
  name: VistaLink Account API
  slug: vistalink-com-account-api
- baseURL: https://api.vistalink.com
  baseurl_source: declared
  description: The Guests API from VistaLink, for guests.
  name: VistaLink Guests API
  slug: vistalink-com-guests-api
- baseURL: https://api.vistalink.com
  baseurl_source: declared
  description: The Hotels API from VistaLink, for hotels.
  name: VistaLink Hotels API
  slug: vistalink-com-hotels-api
- baseURL: https://api.vistalink.com
  baseurl_source: declared
  description: The Sessions API from VistaLink, for sessions.
  name: VistaLink Sessions API
  slug: vistalink-com-sessions-api
artifact_total: 21
common:
- group: other
  href: https://artifacts.apis.io/vistalink-com/capabilities/vistalink-com-capability-edges.yml
  title: VistaLink Business Capability Map
  type: CapabilityMap
  url: capabilities/vistalink-com-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/vistalink-com/agentic-access/vistalink-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/vistalink-com-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/vistalink-com/plans/vistalink-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/vistalink-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/vistalink-com/rules/vistalink-com-rules.yml
  title: ''
  type: Spectral
  url: rules/vistalink-com-rules.yml
- group: design
  href: https://artifacts.apis.io/vistalink-com/json-ld/vistalink-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/vistalink-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/vistalink-com/vocabulary/vistalink-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/vistalink-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/vistalink-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/vistalink-com/data-model/vistalink-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/vistalink-com-data-model.yml
- group: operate
  href: https://artifacts.apis.io/vistalink-com/changelog/vistalink-com-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/vistalink-com-changelog.yml
- group: design
  href: https://artifacts.apis.io/vistalink-com/conventions/vistalink-com-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/vistalink-com-conventions.yml
- group: design
  href: https://artifacts.apis.io/vistalink-com/conventions/vistalink-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/vistalink-com-conventions.yml
- group: auth
  href: https://artifacts.apis.io/vistalink-com/security/vistalink-com-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/vistalink-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/vistalink-com/authentication/vistalink-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/vistalink-com-authentication.yml
- group: operate
  title: ''
  type: Deprecation
  url: https://vistalink.com/developers/docs/changelog
- group: design
  href: https://artifacts.apis.io/vistalink-com/lifecycle/vistalink-com-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/vistalink-com-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/vistalink-com/errors/vistalink-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/vistalink-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/vistalink-com/conformance/vistalink-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/vistalink-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/vistalink-com/llms/vistalink-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/vistalink-com-llms.txt
- group: auth
  href: https://artifacts.apis.io/vistalink-com/well-known/vistalink-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/vistalink-com-security.txt
- group: auth
  href: https://artifacts.apis.io/vistalink-com/well-known/vistalink-com-extranet-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/vistalink-com-extranet-security.txt
- group: agent
  href: https://artifacts.apis.io/vistalink-com/well-known/vistalink-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/vistalink-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/vistalink-com/hosts/vistalink-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/vistalink-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/vistalink-com/vendors/vistalink-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/vistalink-com-vendors.yml
- group: start
  title: ''
  type: Login
  url: https://extranet.vistalink.com/auth/sign-in
- group: operate
  title: ''
  type: ChangeLog
  url: https://vistalink.com/developers/docs/changelog
- group: auth
  href: https://artifacts.apis.io/vistalink-com/security/vistalink-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/vistalink-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/vistalink-com/security/vistalink-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/vistalink-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://vistalink.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://vistalink.com/developers
- group: docs
  title: ''
  type: Documentation
  url: https://vistalink.com/developers/docs
- group: docs
  title: ''
  type: APIReference
  url: https://vistalink.com/developers/docs
- group: start
  title: ''
  type: GettingStarted
  url: https://vistalink.com/developers/docs/quick-start
- group: commercial
  title: ''
  type: Pricing
  url: https://vistalink.com/developers/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://vistalink.com/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://vistalink.com/privacy-policy
created: '2026-11-28'
description: VistaLink provides an AI-native infrastructure platform enabling developers to search, retrieve rates, and book hotels across a network of 800,000 properties. The service offers a unified API for hotel search, rate retrieval, booking, and related data, supporting semantic queries, image analysis, and review aggregation. It targets AI travel platforms, OTAs, and developers building hospitality solutions, delivering real-time pricing, availability, and booking capabilities with flexible pricing models and enterprise features.
image: https://vistalink.com/opengraph-image?87aac38cfd01ce99
json_schemas:
- name: ChatRequest
  property_count: 9
  slug: vistalink-com-chat-request
- name: ChatResponse
  property_count: 10
  slug: vistalink-com-chat-response
- name: CreateKeyRequest
  property_count: 5
  slug: vistalink-com-create-key-request
- name: HotelDetail
  property_count: 23
  slug: vistalink-com-hotel-detail
- name: SearchRequest
  property_count: 20
  slug: vistalink-com-search-request
- name: SearchResponse
  property_count: 7
  slug: vistalink-com-search-response
jsonld:
- class_count: 41
  name: Vistalink Com Context
  property_count: 160
  slug: vistalink-com-context
layout: provider
modified: '2026-11-28'
name: VistaLink
nav: Providers
network: true
overview: 'VistaLink publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 4 APIs, including Account API, Guests API, Hotels API, and 1 more. Tagged areas include Artificial Intelligence, Hospitality, Travel, Hotel Search, and Booking.


  The VistaLink catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  VistaLink''s developer surface includes changelog, authentication, documentation, API reference, getting-started guide, pricing, and 29 more developer resources.'
plans:
- name: VistaLink Plans Pricing
  plan_count: 2
  slug: vistalink-com-plans-pricing
random_paper: 25
rules:
- authorship: generated
  effective_rule_count: 98
  extends:
  - spectral:oas
  name: VistaLink API Rules
  rule_count: 57
  severity_counts:
    error: 54
    hint: 0
    info: 1
    warn: 2
  slug: vistalink-com-rules
score:
  band: strong
  composite: 55.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.74
      facet: regulatory
      mean: 15.1
      score: 26.7
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 54.72
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 55.75
  coverage:
    artifact_dirs: 26
    catalog_earned: 70.8
    catalog_earned_first_party: 8.0
    catalog_gap: 44.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 53.2
    contract_governance: 22.0
    contract_quality: 75.6
    developer_ergonomics: 50.6
    discoverability: 83.9
    operational_transparency: 31.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 55.8
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 4
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 26.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: VistaLink Authentication
  slug: vistalink-com-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: VistaLink Domain Security
  slug: vistalink-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: VistaLink Vulnerability Disclosure
  slug: vistalink-com-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 4
skills:
- name: vistalink-com-guest-lifecycle
  slug: vistalink-com-guest-lifecycle
  url: https://artifacts.apis.io/vistalink-com/skills/vistalink-com-guest-lifecycle.md
- name: vistalink-com-hotel-search-and-detail
  slug: vistalink-com-hotel-search-and-detail
  url: https://artifacts.apis.io/vistalink-com/skills/vistalink-com-hotel-search-and-detail.md
- name: vistalink-com-hotel-search-detail
  slug: vistalink-com-hotel-search-detail
  url: https://artifacts.apis.io/vistalink-com/skills/vistalink-com-hotel-search-detail.md
- name: vistalink-com-manage-guest
  slug: vistalink-com-manage-guest
  url: https://artifacts.apis.io/vistalink-com/skills/vistalink-com-manage-guest.md
slug: vistalink-com
tags:
- Artificial Intelligence
- Hospitality
- Travel
- Hotel Search
- Booking
website: https://vistalink.com/
---
