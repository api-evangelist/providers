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
- group: agent
  href: https://artifacts.apis.io/goloop-com-br/llms/goloop-com-br-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/goloop-com-br-llms.txt
- group: other
  href: https://artifacts.apis.io/goloop-com-br/hosts/goloop-com-br-hosts.yml
  title: ''
  type: Hosts
  url: hosts/goloop-com-br-hosts.yml
- group: auth
  href: https://artifacts.apis.io/goloop-com-br/security/goloop-com-br-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/goloop-com-br-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://goloop.com.br/
- group: company
  title: ''
  type: Blog
  url: https://goloop.com.br/blog
coverage:
  checked: '2026-11-10'
  detail: The provider's documentation page https://goloop.com.br/docs returns a 404 and no machine‑readable API spec is available.
  evidence:
  - status: 404
    url: https://goloop.com.br/docs
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-10'
description: GoLoop provides visitor journey tracking and analysis tools, helping businesses understand where visitors come from, what actions they take, and where conversions happen. The platform offers real‑time insights, audience segmentation, and AI‑driven recommendations to optimize funnels and campaigns.
layout: provider
modified: '2026-11-10'
name: GoLoop
nav: Providers
network: true
overview: 'GoLoop is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Analytics, Marketing, Visitor Tracking, Artificial Intelligence, and Brazil.


  GoLoop''s developer surface includes engineering blog and 4 more developer resources.'
random_paper: 37
score:
  band: minimal
  composite: 3.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.95
      facet: regulatory
      mean: 15.1
      score: 2.1
      weight: 0.15
    base: 5.64
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 3.69
  coverage:
    artifact_dirs: 10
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
    developer_ergonomics: 2.3
    discoverability: 51.8
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - brazil
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - latin-america
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 3.7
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
screenshot: https://apis.io/screenshots/goloop-com-br/goloop-com-br-2026-12-08T212825.png
security:
- kind: domain-security
  name: GoLoop Domain Security
  slug: goloop-com-br-domain-security
  summary_line: TLSv1.3 · DNSSEC
slug: goloop-com-br
tags:
- Analytics
- Marketing
- Visitor Tracking
- Artificial Intelligence
- Brazil
website: https://goloop.com.br/
---
