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
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: true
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
    operation_distinctiveness: false
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: verified
    ratelimit_headers_declared: full
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: true
    well_known_catalog: false
  schema_version: '0.2'
  score: 33.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 39
  human_in_the_loop: 1
  name: Temsor Agentic Access
  operation_count: 87
  slug: temsor-com-agentic-access
  summary_line: 87 operations · 39 acting · 1 human-in-the-loop
api_count: 1
apis:
- baseURL: https://api.temsor.com
  baseurl_source: declared
  description: The Account API from Temsor — 1 operation(s) for account.
  name: Temsor Account API
  slug: temsor-com-account-api
- baseURL: https://api.temsor.com
  baseurl_source: declared
  description: The Address API from Temsor — 1 operation(s) for address.
  name: Temsor Address API
  slug: temsor-com-address-api
- baseURL: https://api.temsor.com
  baseurl_source: declared
  description: The Calendar API from Temsor — 1 operation(s) for calendar.
  name: Temsor Calendar API
  slug: temsor-com-calendar-api
- baseURL: https://api.temsor.com
  baseurl_source: declared
  description: The Finance API from Temsor — 5 operation(s) for finance.
  name: Temsor Finance API
  slug: temsor-com-finance-api
- baseURL: https://api.temsor.com
  baseurl_source: declared
  description: The PBX Search API from Temsor — 28 operation(s) for pbx search.
  name: Temsor PBX Search API
  slug: temsor-com-pbx-search-api
- baseURL: https://api.temsor.com
  baseurl_source: declared
  description: The Turkey API from Temsor — 3 operation(s) for turkey.
  name: Temsor Turkey API
  slug: temsor-com-turkey-api
- baseURL: https://api.temsor.com
  baseurl_source: declared
  description: The Validation API from Temsor — 5 operation(s) for validation.
  name: Temsor Validation API
  slug: temsor-com-validation-api
artifact_total: 13
common:
- group: other
  href: https://artifacts.apis.io/temsor-com/capabilities/temsor-com-capability-edges.yml
  title: Temsor Business Capability Map
  type: CapabilityMap
  url: capabilities/temsor-com-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/temsor-com/agentic-access/temsor-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/temsor-com-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/temsor-com/plans/temsor-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/temsor-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/temsor-com/rules/temsor-com-rules.yml
  title: ''
  type: Spectral
  url: rules/temsor-com-rules.yml
- group: design
  href: https://artifacts.apis.io/temsor-com/vocabulary/temsor-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/temsor-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/temsor-com/errors/temsor-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/temsor-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/temsor-com/conformance/temsor-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/temsor-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/temsor-com/llms/temsor-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/temsor-com-llms.txt
- group: other
  href: https://artifacts.apis.io/temsor-com/hosts/temsor-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/temsor-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/temsor-com/vendors/temsor-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/temsor-com-vendors.yml
- group: auth
  title: ''
  type: Security
  url: https://temsor.com/security/
- group: auth
  href: https://artifacts.apis.io/temsor-com/authentication/temsor-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/temsor-com-authentication.yml
- group: auth
  href: https://artifacts.apis.io/temsor-com/security/temsor-com-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/temsor-com-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/temsor-com/security/temsor-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/temsor-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://temsor.com/
- group: docs
  title: ''
  type: Documentation
  url: https://temsor.com/docs/
- group: docs
  title: ''
  type: APIReference
  url: https://temsor.com/api-catalog/
- group: commercial
  title: ''
  type: Pricing
  url: https://temsor.com/pricing/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://temsor.com/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://temsor.com/privacy/
- group: operate
  title: ''
  type: StatusPage
  url: https://temsor.com/status/
created: '2026-11-26'
description: Temsor provides an AI voice agent platform that answers inbound calls in multiple languages, handling appointments, queries, and handoffs to human staff. It offers pay‑per‑minute pricing with no monthly fees, supports businesses like hotels, law firms, and clinics, and ensures data separation and AI disclosure. The service is available in the US, Canada, Australia, New Zealand, and Turkey.
layout: provider
modified: '2026-11-26'
name: Temsor
nav: Providers
network: true
overview: 'Temsor publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 7 APIs, including Account API, Address API, Calendar API, and 4 more. Tagged areas include Artificial Intelligence, Voice, Communications, Software-as-a-Service, and Telephony.


  The Temsor catalog on APIs.io includes 1 Spectral governance ruleset.


  Temsor''s developer surface includes authentication, documentation, API reference, pricing, and 17 more developer resources.'
plans:
- name: Temsor Plans Pricing
  plan_count: 3
  slug: temsor-com-plans-pricing
random_paper: 30
rules:
- authorship: generated
  effective_rule_count: 93
  extends:
  - spectral:oas
  name: Temsor API Rules
  rule_count: 52
  severity_counts:
    error: 45
    hint: 0
    info: 2
    warn: 5
  slug: temsor-com-rules
score:
  band: developing
  composite: 51.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.19
      facet: regulatory
      mean: 15.1
      score: 29.7
      weight: 0.15
    - against: peer mean
      contribution: 5.4
      facet: upsert
      mean: 7.06
      score: 61.1
      weight: 0.1
    base: 43.58
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 51.17
  coverage:
    artifact_dirs: 18
    catalog_earned: 52.8
    catalog_earned_first_party: 12.0
    catalog_gap: 62.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 57.4
    contract_governance: 22.0
    contract_quality: 55.3
    developer_ergonomics: 27.9
    discoverability: 69.6
    operational_transparency: 23.8
  previous_composite: 51.2
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 7
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 29.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 61.1
security:
- kind: authentication
  name: Temsor Authentication
  slug: temsor-com-authentication
  summary_line: apiKey/http · 2 schemes
- kind: domain-security
  name: Temsor Domain Security
  slug: temsor-com-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: trust-center
  name: Temsor Trust Center
  slug: temsor-com-trust-center
  summary_line: trust center published
slug: temsor-com
tags:
- Artificial Intelligence
- Voice
- Communications
- Software-as-a-Service
- Telephony
website: https://temsor.com/
---
