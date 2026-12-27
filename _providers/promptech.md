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
    markdown_negotiation: true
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
  score: 0.7
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Promptech AI provides AI workshop and consulting services; API surface not publicly documented.
  name: Promptech AI API
  slug: promptech-ai-api
artifact_total: 2
common:
- group: other
  href: https://artifacts.apis.io/promptech/hosts/promptech-hosts.yml
  title: ''
  type: Hosts
  url: hosts/promptech-hosts.yml
- group: auth
  href: https://artifacts.apis.io/promptech/security/promptech-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/promptech-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://promptech.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://promptech.ai/
- group: start
  title: ''
  type: GettingStarted
  url: https://promptech.ai/about
- group: operate
  title: ''
  type: Contact
  url: https://promptech.ai/contact
created: '2026-10-18'
description: Promptech AI empowers businesses across New Zealand, Australia and globally to adopt and leverage artificial intelligence through hands‑on workshops, hackathons, and consulting. Their team delivers practical AI training, champion programs, and tailored solutions to bridge the gap between emerging technology and real‑world challenges, helping organisations transform and innovate.
image: https://framerusercontent.com/images/lUMazBSHK7fiKxmG5UVoj8KbA.svg
layout: provider
modified: '2026-10-18'
name: Promptech AI
nav: Providers
network: true
overview: 'Promptech AI is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Workshops, Consulting, and New Zealand.


  Promptech AI''s developer surface includes documentation, getting-started guide, and 4 more developer resources.'
random_paper: 18
score:
  band: minimal
  composite: 7.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.95
      facet: regulatory
      mean: 15.1
      score: 2.1
      weight: 0.15
    base: 9.89
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.94
  coverage:
    artifact_dirs: 7
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 20.9
    discoverability: 57.1
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - new-zealand
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - anz
  previous_composite: 7.9
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 2.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/promptech/promptech-2026-11-03T141553.png
security:
- kind: domain-security
  name: Promptech AI Domain Security
  slug: promptech-domain-security
  summary_line: TLSv1.3 · HSTS
slug: promptech
tags:
- Company
- Artificial Intelligence
- Workshops
- Consulting
- New Zealand
website: https://promptech.ai/
---
