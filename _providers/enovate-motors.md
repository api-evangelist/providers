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
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 1.1
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Developer documentation placeholder; no machine-readable spec discovered.
  name: Enovate Motors API
  slug: enovate-motors-api
artifact_total: 3
common:
- group: auth
  title: ''
  type: Security
  url: https://clarity.com/vdp
- group: other
  href: https://artifacts.apis.io/enovate-motors/hosts/enovate-motors-hosts.yml
  title: ''
  type: Hosts
  url: hosts/enovate-motors-hosts.yml
- group: auth
  href: https://artifacts.apis.io/enovate-motors/security/enovate-motors-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/enovate-motors-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/enovate-motors/security/enovate-motors-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/enovate-motors-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://enovatemotors.com
coverage:
  checked: '2026-12-01'
  detail: Docs page returns a JavaScript shell with no machine‑readable spec.
  evidence:
  - status: 200
    url: https://enovatemotors.com/docs
  reason: js-rendered-docs
  state: unreadable
created: '2026-12-01'
description: Enovate Motors (天际汽车) is a Chinese electric vehicle manufacturer founded in 2015, focusing on smart, connected EVs and autonomous driving technologies. The company offers a range of models such as the ME5, ME7 and ME‑S, and provides services including vehicle reservation, test‑drive booking, and after‑sales support through its official website and mobile app. Enovate aims to accelerate sustainable mobility with innovative design and digital integration.
layout: provider
modified: '2026-12-01'
name: Enovate Motors
nav: Providers
network: true
overview: Enovate Motors is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company.
random_paper: 35
score:
  band: minimal
  composite: 5.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.44
      facet: regulatory
      mean: 15.1
      score: 12.2
      weight: 0.15
    base: 5.7
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 5.26
  coverage:
    artifact_dirs: 6
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 44.6
    operational_transparency: 9.5
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - china
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  previous_composite: 5.3
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 12.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Enovate Motors Domain Security
  slug: enovate-motors-domain-security
  summary_line: TLSv1.2
- kind: vulnerability-disclosure
  name: Enovate Motors Vulnerability Disclosure
  slug: enovate-motors-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: enovate-motors
tags:
- Company
website: https://enovatemotors.com
---
