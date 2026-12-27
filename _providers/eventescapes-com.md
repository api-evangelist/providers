---
access_model:
  confidence: low
  gated: none
  gated_source:
  - onboarding
  label: Open access
  onboarding: open
  pricing: unknown
  public: true
  source:
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: false
    cli: false
    consent_identity: false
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
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 24.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 1
  human_in_the_loop: 0
  name: Event Escapes Agentic Access
  operation_count: 6
  slug: eventescapes-com-agentic-access
  summary_line: 6 operations · 1 acting
api_count: 1
apis:
- baseURL: https://eventescapes.com
  baseurl_source: declared
  conformant_ops: 0
  description: The Events API from Event Escapes — 3 operation(s) for events.
  name: Event Escapes Events API
  slug: eventescapes-com-events-api
- baseURL: https://eventescapes.com
  baseurl_source: declared
  description: The Experiences API from Event Escapes — 1 operation(s) for experiences.
  name: Event Escapes Experiences API
  slug: eventescapes-com-experiences-api
- baseURL: https://eventescapes.com
  baseurl_source: declared
  conformant_ops: 0
  description: The Packages API from Event Escapes — 1 operation(s) for packages.
  name: Event Escapes Packages API
  slug: eventescapes-com-packages-api
- baseURL: https://eventescapes.com
  baseurl_source: declared
  description: The Payment Links API from Event Escapes — 1 operation(s) for payment links.
  name: Event Escapes Payment Links API
  slug: eventescapes-com-payment-links-api
artifact_total: 18
common:
- group: other
  href: https://artifacts.apis.io/eventescapes-com/capabilities/eventescapes-com-capability-edges.yml
  title: Event Escapes Business Capability Map
  type: CapabilityMap
  url: capabilities/eventescapes-com-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/eventescapes-com/agentic-access/eventescapes-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/eventescapes-com-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/eventescapes-com/rules/eventescapes-com-rules.yml
  title: ''
  type: Spectral
  url: rules/eventescapes-com-rules.yml
- group: design
  href: https://artifacts.apis.io/eventescapes-com/json-ld/eventescapes-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/eventescapes-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/eventescapes-com/vocabulary/eventescapes-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/eventescapes-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/eventescapes-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/eventescapes-com/data-model/eventescapes-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/eventescapes-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/eventescapes-com/errors/eventescapes-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/eventescapes-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/eventescapes-com/conformance/eventescapes-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/eventescapes-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/eventescapes-com/llms/eventescapes-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/eventescapes-com-llms.txt
- group: other
  href: https://artifacts.apis.io/eventescapes-com/hosts/eventescapes-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/eventescapes-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/eventescapes-com/vendors/eventescapes-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/eventescapes-com-vendors.yml
- group: company
  title: ''
  type: Newsroom
  url: https://eventescapes.com/press
- group: docs
  title: ''
  type: Documentation
  url: https://eventescapes.com/guides
- group: docs
  title: ''
  type: APIReference
  url: https://eventescapes.com/llms.txt
- group: auth
  href: https://artifacts.apis.io/eventescapes-com/security/eventescapes-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/eventescapes-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://eventescapes.com/
- group: operate
  title: ''
  type: Support
  url: https://eventescapes.com/help
- group: commercial
  title: ''
  type: TermsOfService
  url: https://eventescapes.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://eventescapes.com/privacy
- group: start
  title: ''
  type: SignUp
  url: https://eventescapes.com/signup
- group: start
  title: ''
  type: Login
  url: https://eventescapes.com/login
- group: commercial
  href: https://artifacts.apis.io/eventescapes-com/terms/eventescapes-com-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/eventescapes-com-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/eventescapes-com/privacy/eventescapes-com-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/eventescapes-com-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/eventescapes-com/eligibility/eventescapes-com-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/eventescapes-com-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/eventescapes-com/ai-preferences/eventescapes-com-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/eventescapes-com-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/eventescapes-com/data-license/eventescapes-com-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/eventescapes-com-data-license.yml
created: '2026-11-07'
description: Event Escapes is a travel agency that bundles premium event tickets with nearby hotel accommodations and curated experiences. Offering packages for Formula 1, Premier League, World Cup, NFL, concerts and trade fairs across the UK, US, Europe and the Middle East, they guarantee delivery or a full refund, providing a seamless one‑stop solution for event‑focused travelers.
image: https://eventescapes.com/logo.png
json_schemas:
- name: PaymentLinkRequest
  property_count: 15
  slug: eventescapes-com-payment-link-request
jsonld:
- class_count: 3
  name: Eventescapes Com Context
  property_count: 34
  slug: eventescapes-com-context
layout: provider
modified: '2026-11-07'
name: Event Escapes
nav: Providers
network: true
overview: 'Event Escapes publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 4 APIs, including Events API, Experiences API, Packages API, and 1 more. Tagged areas include Travel, Event, Ticketing, Hotels, and Sports.


  The Event Escapes catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Event Escapes'' developer surface includes documentation, API reference, support, signup flow, and 23 more developer resources.'
plans:
- name: Event Escapes Plans Pricing
  plan_count: 0
  slug: eventescapes-com-plans-pricing
random_paper: 10
rate_limits:
- limit_count: 0
  name: Event Escapes Rate Limits
  slug: eventescapes-com-rate-limits
rules:
- authorship: generated
  effective_rule_count: 93
  extends:
  - spectral:oas
  name: Event Escapes API Rules
  rule_count: 52
  severity_counts:
    error: 49
    hint: 0
    info: 1
    warn: 2
  slug: eventescapes-com-rules
score:
  band: thin
  composite: 38.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.21
      facet: regulatory
      mean: 15.1
      score: 16.5
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 39.18
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 38.68
  coverage:
    artifact_dirs: 38
    catalog_earned: 56.2
    catalog_earned_first_party: 0.0
    catalog_gap: 58.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 22.0
    contract_quality: 60.3
    developer_ergonomics: 27.2
    discoverability: 75.0
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 38.7
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 4
    mcp: derived
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 16.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Event Escapes Authentication
  slug: eventescapes-com-authentication
  summary_line: 0 schemes
- kind: domain-security
  name: Event Escapes Domain Security
  slug: eventescapes-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 6
skills:
- name: create-payment-link
  slug: eventescapes-com-create-payment-link
  url: https://artifacts.apis.io/eventescapes-com/skills/eventescapes-com-create-payment-link.md
- name: get-event-details
  slug: eventescapes-com-get-event-details
  url: https://artifacts.apis.io/eventescapes-com/skills/eventescapes-com-get-event-details.md
- name: search-events
  slug: eventescapes-com-search-events
  url: https://artifacts.apis.io/eventescapes-com/skills/eventescapes-com-search-events.md
- name: search-experiences
  slug: eventescapes-com-search-experiences
  url: https://artifacts.apis.io/eventescapes-com/skills/eventescapes-com-search-experiences.md
- name: search-hotels-near-event
  slug: eventescapes-com-search-hotels-near-event
  url: https://artifacts.apis.io/eventescapes-com/skills/eventescapes-com-search-hotels-near-event.md
- name: search-packages
  slug: eventescapes-com-search-packages
  url: https://artifacts.apis.io/eventescapes-com/skills/eventescapes-com-search-packages.md
slug: eventescapes-com
tags:
- Travel
- Event
- Ticketing
- Hotels
- Sports
website: https://eventescapes.com/
---
