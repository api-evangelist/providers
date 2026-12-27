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
- description: Provides seat rating data accessed via the RowHint website.
  name: RowHint API
  slug: rowhint-api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/rowhint-com/llms/rowhint-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/rowhint-com-llms.txt
- group: other
  href: https://artifacts.apis.io/rowhint-com/hosts/rowhint-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/rowhint-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/rowhint-com/vendors/rowhint-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/rowhint-com-vendors.yml
- group: docs
  title: ''
  type: Documentation
  url: https://rowhint.com/guides
- group: auth
  href: https://artifacts.apis.io/rowhint-com/security/rowhint-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/rowhint-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://rowhint.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://rowhint.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://rowhint.com/privacy
- group: operate
  title: ''
  type: Contact
  url: https://rowhint.com/contact
coverage:
  checked: '2026-11-23'
  detail: Documentation pages exist but no OpenAPI or other machine‑readable contract was found.
  evidence:
  - status: 200
    url: https://rowhint.com/guides
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-23'
description: RowHint provides detailed seat ratings for airline passengers, covering economy, premium economy, business, and first class across a wide range of aircraft. Founded in 2025 after SeatGuru shut down, the solo‑operated service independently rates each seat using aircraft configuration data, manufacturer specs, and airline disclosures. Travelers can search by airline, flight number, or aircraft type to see seat maps, ratings, and reviews, helping them choose the best seat and avoid undesirable ones. RowHint aims to fill the gap left by former seat‑guide services with transparent, data‑driven evaluations.
image: https://rowhint.com/og-image.png
layout: provider
modified: '2026-11-23'
name: RowHint
nav: Providers
network: true
overview: 'RowHint is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Airlines, Travel, Seat Ratings, Data, and Aviation.


  RowHint''s developer surface includes documentation and 8 more developer resources.'
random_paper: 23
score:
  band: minimal
  composite: 10.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.83
      facet: regulatory
      mean: 15.1
      score: 9.6
      weight: 0.15
    base: 11.69
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.87
  coverage:
    artifact_dirs: 8
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 9.3
    discoverability: 64.3
    operational_transparency: 0.0
  previous_composite: 10.9
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 9.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: RowHint Domain Security
  slug: rowhint-com-domain-security
  summary_line: TLSv1.3 · HSTS
slug: rowhint-com
tags:
- Airlines
- Travel
- Seat Ratings
- Data
- Aviation
website: https://rowhint.com/
---
