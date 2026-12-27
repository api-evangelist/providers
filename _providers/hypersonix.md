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
- description: Hypersonix provides aerospace propulsion services but does not expose a public developer API.
  name: Hypersonix API
  slug: hypersonix-api
artifact_total: 2
common:
- group: other
  href: https://artifacts.apis.io/hypersonix/hosts/hypersonix-hosts.yml
  title: ''
  type: Hosts
  url: hosts/hypersonix-hosts.yml
- group: other
  href: https://artifacts.apis.io/hypersonix/vendors/hypersonix-vendors.yml
  title: ''
  type: Vendors
  url: vendors/hypersonix-vendors.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://hypersonix.com/privacy
- group: company
  title: ''
  type: Newsroom
  url: https://hypersonix.com/resources/news
- group: auth
  href: https://artifacts.apis.io/hypersonix/security/hypersonix-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/hypersonix-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://hypersonix.com/
coverage:
  checked: '2026-12-04'
  detail: Hypersonix does not provide a public developer API or documentation.
  evidence:
  - status: 200
    url: https://hypersonix.com/
  reason: no-developer-program
  state: none
created: '2026-12-03'
description: Hypersonix Launch Systems develops hydrogen‑powered scramjet engines and reusable hypersonic aircraft to provide low‑cost, high‑cadence access to space. The company enables rapid hypersonic flight testing, earth observation, and satellite deployment for aerospace and responsive‑launch markets, emphasizing sustainable propulsion and advanced digital services.
image: https://cdn.prod.website-files.com/65e981dc024bd0b8770de5af/6611b6b699840044b1a7091f_hypersonix-opengraph.jpg
layout: provider
modified: '2026-12-03'
name: Hypersonix
nav: Providers
network: true
overview: Hypersonix is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Aerospace, Hypersonic, Propulsion, Space, and Engineering.
random_paper: 33
score:
  band: minimal
  composite: 6.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.05
      facet: regulatory
      mean: 15.1
      score: 8.1
      weight: 0.15
    base: 7.59
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 6.54
  coverage:
    artifact_dirs: 9
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 58.9
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 6.5
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 8.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/hypersonix/hypersonix-2026-12-08T215646.png
security:
- kind: domain-security
  name: Hypersonix Domain Security
  slug: hypersonix-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: hypersonix
tags:
- Aerospace
- Hypersonic
- Propulsion
- Space
- Engineering
website: https://hypersonix.com/
---
