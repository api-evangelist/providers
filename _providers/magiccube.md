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
- description: Marketing automation platform API (no public contract discovered)
  name: MagicCube API
  slug: magiccube-api
artifact_total: 2
common:
- group: other
  href: https://artifacts.apis.io/magiccube/hosts/magiccube-hosts.yml
  title: ''
  type: Hosts
  url: hosts/magiccube-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.magiccube.com/protocol/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.magiccube.com/protocol/privacy
- group: auth
  href: https://artifacts.apis.io/magiccube/security/magiccube-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/magiccube-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.magiccube.com/
coverage:
  checked: '2026-12-15'
  detail: Home page renders a JavaScript shell with no machine‑readable API spec.
  evidence:
  - status: 200
    url: https://www.magiccube.com/
  reason: js-rendered-docs
  state: unreadable
created: '2026-12-15'
description: MagicCube (超魔方) is a Chinese enterprise marketing automation platform offering a one‑stop activity marketing solution. It helps businesses digitize their marketing efforts through a comprehensive suite that includes campaign creation, multi‑channel distribution (including Douyin, Toutiao, and video platforms), template libraries, data analytics, and integration with private apps. The platform supports thousands of monthly campaigns, reaching billions of impressions, and provides tools for workflow automation, audience segmentation, and performance reporting, positioning itself as a catalyst for digital marketing transformation.
layout: provider
modified: '2026-12-15'
name: MagicCube
nav: Providers
network: true
overview: MagicCube is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Marketing, Automation, Chinese, Software-as-a-Service, and Enterprise.
random_paper: 8
score:
  band: minimal
  composite: 7.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.94
      facet: regulatory
      mean: 15.1
      score: 8.8
      weight: 0.15
    base: 8.76
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.82
  coverage:
    artifact_dirs: 6
    catalog_earned: 30.0
    catalog_earned_first_party: 0.0
    catalog_gap: 85.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 53.6
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - china
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 7.8
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 8.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: MagicCube Domain Security
  slug: magiccube-domain-security
  summary_line: TLSv1.3
slug: magiccube
tags:
- Marketing
- Automation
- Chinese
- Software-as-a-Service
- Enterprise
website: https://www.magiccube.com/
---
