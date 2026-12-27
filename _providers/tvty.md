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
- group: auth
  href: https://artifacts.apis.io/tvty/security/tvty-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/tvty-domain-security.yml
- group: company
  title: ''
  type: Website
  url: http://tvty.tv/
coverage:
  checked: '2026-08-12'
  detail: TVTY was acquired by Nielsen in July 2021 and absorbed into its TV attribution business; tvty.tv still resolves and is renewed through MarkMonitor, but nothing listens on port 80 or 443, no www/api/docs/developer subdomain resolves, and the Internet Archive's last successful capture is 2023-06-08 before the host began 301-redirecting to an unrelated domain.
  evidence:
  - status: 0
    url: https://tvty.tv/
  - status: 0
    url: https://tvty.tv/.well-known/agent-card.json
  - status: 0
    url: https://tvty.tv/openapi.json
  - status: 200
    url: https://web.archive.org/cdx/search/cdx?url=tvty.tv&output=json&from=20230601
  reason: defunct
  state: none
created: '2026-07-17'
description: TVTY is an advertising technology company that bridges television and digital advertising through its Moment Marketing platform. Its TV Ad Alert technology detects when a brand or competitor TV spot airs and synchronizes digital media campaigns — search, social, display and marketplace advertising — to those moments so advertisers reach audiences at the point of highest attention. TVTY was a Partech portfolio company serving global brands and media agencies. The company, headquartered in Paris, was acquired by Nielsen in July 2021 and folded into Nielsen's TV attribution and ad intelligence business; the tvty.tv site stopped serving after mid-2023 and the host no longer responds, so TVTY has no independent developer surface today.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/tvty.png
layout: provider
modified: '2026-08-12'
name: TVTY
nav: Providers
network: true
overview: TVTY is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Advertising, AdTech, Marketing, and Television.
random_paper: 31
score:
  band: minimal
  composite: 2.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.05
      facet: regulatory
      mean: 15.1
      score: 1.4
      weight: 0.15
    base: 4.82
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 2.77
  coverage:
    artifact_dirs: 4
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
    discoverability: 48.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - france
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - france-iberia
  previous_composite: 2.8
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 1.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: TVTY Domain Security
  slug: tvty-domain-security
  summary_line: DMARC
slug: tvty
tags:
- Company
- Advertising
- AdTech
- Marketing
- Television
- Moment Marketing
website: http://tvty.tv/
---
