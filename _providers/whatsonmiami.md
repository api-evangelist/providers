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
  band: human-only
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: false
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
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
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 0.0
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Provides a free JSON feed of upcoming Miami events with typical hotel pricing per night.
  name: Events JSON API
  slug: events-json-api
artifact_total: 2
common:
- group: operate
  href: https://artifacts.apis.io/whatsonmiami/changelog/whatsonmiami-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/whatsonmiami-changelog.yml
- group: agent
  href: https://artifacts.apis.io/whatsonmiami/llms/whatsonmiami-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/whatsonmiami-llms.txt
- group: other
  href: https://artifacts.apis.io/whatsonmiami/hosts/whatsonmiami-hosts.yml
  title: ''
  type: Hosts
  url: hosts/whatsonmiami-hosts.yml
- group: other
  href: https://artifacts.apis.io/whatsonmiami/vendors/whatsonmiami-vendors.yml
  title: ''
  type: Vendors
  url: vendors/whatsonmiami-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://whatsonmiami.com/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://whatsonmiami.com/privacy/
- group: company
  title: ''
  type: Newsroom
  url: https://whatsonmiami.com/press/
- group: operate
  title: ''
  type: ChangeLog
  url: https://whatsonmiami.com/changelog/
- group: auth
  href: https://artifacts.apis.io/whatsonmiami/security/whatsonmiami-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/whatsonmiami-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://whatsonmiami.com
- group: docs
  title: ''
  type: Documentation
  url: https://whatsonmiami.com/open-data/
coverage:
  checked: '2026-12-05'
  detail: No OpenAPI or other machine‑readable contract is available; only a static JSON feed is documented.
  evidence:
  - status: 404
    url: https://whatsonmiami.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-05'
description: What's On (What's On Miami and What's On Vegas) provides free JSON data combining Miami and Vegas events with nightly hotel pricing, offering a live 3D map, event listings like Art Basel, Boat Show, Ultra, F1, and club details, plus price comparisons for quiet nights versus busy periods, delivering comprehensive tourism and nightlife insights.
image: https://whatsonmiami.com/map/s/img/b00fbc049860df8c.jpg
layout: provider
modified: '2026-12-05'
name: What's On (What's On Miami and What's On Vegas)
nav: Providers
network: true
overview: 'What''s On (What''s On Miami and What''s On Vegas) is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Event, Hospitality, Travel, Nightlife, and Data.


  What''s On (What''s On Miami and What''s On Vegas)''s developer surface includes changelog, documentation, and 9 more developer resources.'
random_paper: 17
score:
  band: emerging
  composite: 14.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.66
      facet: regulatory
      mean: 15.1
      score: 10.7
      weight: 0.15
    base: 14.62
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.96
  coverage:
    artifact_dirs: 10
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 9.3
    discoverability: 75.0
    operational_transparency: 14.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 14.0
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: What's On (What's On Miami and What's On Vegas) Domain Security
  slug: whatsonmiami-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: whatsonmiami
tags:
- Event
- Hospitality
- Travel
- Nightlife
- Data
website: https://whatsonmiami.com
---
