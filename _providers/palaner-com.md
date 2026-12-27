---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 19.4
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: design
  href: https://artifacts.apis.io/palaner-com/conformance/palaner-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/palaner-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/palaner-com/llms/palaner-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/palaner-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/palaner-com/well-known/palaner-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/palaner-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/palaner-com/hosts/palaner-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/palaner-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/palaner-com/vendors/palaner-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/palaner-com-vendors.yml
- group: start
  title: ''
  type: SignUp
  url: https://app.palaner.com/signup
- group: commercial
  title: ''
  type: Pricing
  url: https://palaner.com/plans
- group: company
  title: ''
  type: Newsroom
  url: https://palaner.com/press
- group: docs
  title: ''
  type: Documentation
  url: https://palaner.com/guides
- group: auth
  href: https://artifacts.apis.io/palaner-com/security/palaner-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/palaner-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://palaner.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://palaner.com/tos
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://palaner.com/privacy
- group: operate
  title: ''
  type: Support
  url: https://palaner.com/support
- group: operate
  title: ''
  type: Contact
  url: https://palaner.com/contact
coverage:
  checked: '2026-11-20'
  detail: Provider docs are rendered HTML with no machine‑readable spec discovered.
  evidence:
  - status: 200
    url: https://palaner.com/guides
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-20'
description: Palaner is a web‑based event discovery platform that aggregates over 90 sources of listings, tickets and newsletters across more than 100 cities worldwide. It uses personal preferences, budget, distance and social connections to surface the most relevant events, providing match scores and price details. The service is available as a browser app and native iOS/Android applications, offering free access without sign‑up.
image: https://palaner.com/icons/icon-512.png
layout: provider
modified: '2026-11-20'
name: Palaner
nav: Providers
network: true
overview: 'Palaner is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Event, Discovery, Planner, Web App, and Mobile.


  Palaner''s developer surface includes signup flow, pricing, documentation, support, and 11 more developer resources.'
random_paper: 23
score:
  band: emerging
  composite: 18.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.54
      facet: regulatory
      mean: 15.1
      score: 18.7
      weight: 0.15
    base: 17.93
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 18.47
  coverage:
    artifact_dirs: 10
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 36.2
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 14.0
    discoverability: 57.1
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 18.5
  provenance:
    conformance: first-party
    mcp: unknown
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 18.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Palaner Domain Security
  slug: palaner-com-domain-security
  summary_line: TLSv1.3 · DMARC
slug: palaner-com
tags:
- Event
- Discovery
- Planner
- Web App
- Mobile
website: https://palaner.com/
---
