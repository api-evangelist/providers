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
- description: API for KredX platform, providing endpoints for supply chain finance operations.
  name: KredX API
  slug: kredx-api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/kredx/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/kredx/llms/kredx-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/kredx-llms.txt
- group: other
  href: https://artifacts.apis.io/kredx/hosts/kredx-hosts.yml
  title: ''
  type: Hosts
  url: hosts/kredx-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.kredx.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.kredx.com/privacy
- group: company
  title: ''
  type: Blog
  url: https://www.kredx.com/blog
- group: auth
  href: https://artifacts.apis.io/kredx/security/kredx-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/kredx-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.kredx.com/
coverage:
  checked: '2026-12-05'
  detail: API host https://api.kredx.com returns 403 for OpenAPI discovery, and no documentation host is identified.
  evidence:
  - status: 403
    url: https://api.kredx.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-05'
description: KredX is India’s largest supply chain finance platform, providing working capital solutions to large enterprises, SMEs, and banks. It automates finance processes, offers invoice discounting, and enables seamless cash flow management across the supply chain, leveraging technology to improve liquidity and reduce financing costs for its clients.
layout: provider
modified: '2026-12-05'
name: KredX
nav: Providers
network: true
overview: 'KredX is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Finance, Supply Chain, B2B, and India.


  KredX''s developer surface includes engineering blog and 7 more developer resources.'
random_paper: 22
score:
  band: minimal
  composite: 10.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.66
      facet: regulatory
      mean: 15.1
      score: 10.7
      weight: 0.15
    base: 11.19
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.53
  coverage:
    artifact_dirs: 12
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
    developer_ergonomics: 8.6
    discoverability: 60.7
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - india
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - india-south-asia
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 10.5
  provenance:
    mcp: derived
    skills: unknown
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
screenshot: https://apis.io/screenshots/kredx/kredx-2026-12-08T223453.png
security:
- kind: domain-security
  name: KredX Domain Security
  slug: kredx-domain-security
  summary_line: TLSv1.3 · DMARC
slug: kredx
tags:
- Company
- Finance
- Supply Chain
- B2B
- India
website: https://www.kredx.com/
---
