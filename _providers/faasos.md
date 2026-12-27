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
    agent_skills: documented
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
  score: 1.3
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Public API not documented; no machine-readable contract discovered.
  name: Faasos API
  slug: faasos-api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/faasos/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/faasos/llms/faasos-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/faasos-llms.txt
- group: other
  href: https://artifacts.apis.io/faasos/hosts/faasos-hosts.yml
  title: ''
  type: Hosts
  url: hosts/faasos-hosts.yml
- group: other
  href: https://artifacts.apis.io/faasos/vendors/faasos-vendors.yml
  title: ''
  type: Vendors
  url: vendors/faasos-vendors.yml
- group: auth
  href: https://artifacts.apis.io/faasos/security/faasos-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/faasos-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://faasos.com
- group: company
  title: ''
  type: Blog
  url: https://faasos.com/blog
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://faasos.com/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://faasos.com/terms
- group: operate
  title: ''
  type: Contact
  url: https://faasos.com/contact
coverage:
  detail: No OpenAPI, AsyncAPI, GraphQL, or other contract found on discovered hosts.
  evidence:
  - status: 200
    url: https://faasos.com
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-01'
description: Faasos is an Indian cloud kitchen and food delivery brand that offers a variety of wraps, meals, and snacks through its network of over 400 kitchens across the country. Founded in 2004, the company focuses on fast, convenient, and flavorful meals designed for on‑the‑go consumers, leveraging a digital ordering platform and extensive delivery network. It serves more than 100 million orders annually and continues to expand its menu and locations, emphasizing quality, speed, and bold flavours.
image: https://faasos.com/assets/l5e/abc568d7-d6fc-404b-883b-de18123abac9/DSC00408.jpg
layout: provider
modified: '2026-12-01'
name: Faasos
nav: Providers
network: true
overview: 'Faasos is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Food, Delivery, Cloud Kitchen, Indian Food, and Wraps.


  Faasos'' developer surface includes engineering blog and 9 more developer resources.'
random_paper: 37
score:
  band: minimal
  composite: 10.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.83
      facet: regulatory
      mean: 15.1
      score: 9.6
      weight: 0.15
    base: 11.55
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.73
  coverage:
    artifact_dirs: 11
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
    developer_ergonomics: 8.6
    discoverability: 64.3
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - india
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  previous_composite: 10.7
  provenance:
    mcp: unknown
    skills: unknown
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
  name: Faasos Domain Security
  slug: faasos-domain-security
  summary_line: TLSv1.3 · DMARC
slug: faasos
tags:
- Food
- Delivery
- Cloud Kitchen
- Indian Food
- Wraps
website: https://faasos.com
---
