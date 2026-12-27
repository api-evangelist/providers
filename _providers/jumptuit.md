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
    consent_identity: signal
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 4.6
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: agent
  href: https://artifacts.apis.io/jumptuit/llms/jumptuit-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/jumptuit-llms.txt
- group: agent
  href: https://artifacts.apis.io/jumptuit/well-known/jumptuit-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/jumptuit-well-known.yml
- group: other
  href: https://artifacts.apis.io/jumptuit/hosts/jumptuit-hosts.yml
  title: ''
  type: Hosts
  url: hosts/jumptuit-hosts.yml
- group: other
  href: https://artifacts.apis.io/jumptuit/vendors/jumptuit-vendors.yml
  title: ''
  type: Vendors
  url: vendors/jumptuit-vendors.yml
- group: company
  title: ''
  type: Newsroom
  url: https://www.jumptuit.co/news
- group: auth
  href: https://artifacts.apis.io/jumptuit/security/jumptuit-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/jumptuit-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.jumptuit.co
coverage:
  checked: '2026-12-05'
  detail: The main website is a Wix site with JavaScript‑rendered content and no machine‑readable API documentation or spec links.
  evidence:
  - status: 200
    url: https://www.jumptuit.co
  reason: js-rendered-docs
  state: unreadable
created: '2026-12-04'
description: Jumptuit Group, founded in 2017 by Donald Leka and based in New York, builds physical‑world AI that forecasts health, environmental and geopolitical risks before they emerge. The company creates interdisciplinary AI models that observe, analyze, and predict complex real‑world phenomena across biotechnology, climate, and security domains, aiming to accelerate scientific breakthroughs and improve stakeholder outcomes through anticipatory intelligence.
image: https://static.wixstatic.com/media/452947_00540798833347cabd76fddab517ba7f~mv2.png/v1/fill/w_1200,h_630,al_c/452947_00540798833347cabd76fddab517ba7f~mv2.png
layout: provider
modified: '2026-12-04'
name: Jumptuit
nav: Providers
network: true
overview: Jumptuit is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Physical World Intelligence, Biotechnology, and Climate.
random_paper: 18
score:
  band: minimal
  composite: 3.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.11
      facet: regulatory
      mean: 15.1
      score: 1.0
      weight: 0.15
    base: 5.71
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 3.6
  coverage:
    artifact_dirs: 9
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 57.1
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 3.6
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 1.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/jumptuit/jumptuit-2026-12-08T222121.png
security:
- kind: domain-security
  name: Jumptuit Domain Security
  slug: jumptuit-domain-security
  summary_line: TLSv1.3 · HSTS
slug: jumptuit
tags:
- Company
- Artificial Intelligence
- Physical World Intelligence
- Biotechnology
- Climate
website: https://www.jumptuit.co
---
