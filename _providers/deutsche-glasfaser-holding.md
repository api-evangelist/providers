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
api_count: 0
artifact_total: 1
common:
- group: other
  href: https://artifacts.apis.io/deutsche-glasfaser-holding/hosts/deutsche-glasfaser-holding-hosts.yml
  title: ''
  type: Hosts
  url: hosts/deutsche-glasfaser-holding-hosts.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.deutsche-glasfaser.de/datenschutz
- group: company
  title: ''
  type: Blog
  url: https://www.deutsche-glasfaser.de/blog
- group: auth
  href: https://artifacts.apis.io/deutsche-glasfaser-holding/security/deutsche-glasfaser-holding-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/deutsche-glasfaser-holding-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://deutsche-glasfaser.de
coverage:
  checked: '2026-12-13'
  detail: The provider offers fiber broadband services but does not expose any public API surface.
  evidence:
  - status: 200
    url: https://www.deutsche-glasfaser.de/
  reason: tenant-only
  state: none
created: '2026-12-13'
description: Deutsche Glasfaser Holding provides fiber-optic broadband services across Germany, offering high-speed FTTH internet to private customers, businesses, municipalities and housing associations. The company emphasizes stable, future‑proof connections with speeds up to 1 Gbps, bundled TV and router options, and a focus on expanding its network nationwide. It operates a customer portal, offers various tariff plans, and maintains a corporate presence with investor information and regulatory compliance.
image: https://www.deutsche-glasfaser.de/opengraph-image-12jlf3.png?01ba941e51744ca9
layout: provider
modified: '2026-12-13'
name: Deutsche Glasfaser Holding
nav: Providers
network: true
overview: 'Deutsche Glasfaser Holding is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Telecommunications, Fiber, Broadband, and Germany.


  Deutsche Glasfaser Holding''s developer surface includes engineering blog and 4 more developer resources.'
random_paper: 36
score:
  band: minimal
  composite: 4.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.05
      facet: regulatory
      mean: 20.4
      score: 6.7
      weight: 0.15
    base: 6.98
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 4.93
  coverage:
    artifact_dirs: 7
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 48.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - germany
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - dach
    - europe
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 4.9
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Telecommunications
    regime_id: telecommunications
    score: 6.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Deutsche Glasfaser Holding Domain Security
  slug: deutsche-glasfaser-holding-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: deutsche-glasfaser-holding
tags:
- Company
- Telecommunications
- Fiber
- Broadband
- Germany
- Infrastructure
website: https://deutsche-glasfaser.de
---
