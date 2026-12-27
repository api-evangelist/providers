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
  href: https://artifacts.apis.io/findingsteel-com/llms/findingsteel-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/findingsteel-com-llms.txt
- group: other
  href: https://artifacts.apis.io/findingsteel-com/hosts/findingsteel-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/findingsteel-com-hosts.yml
- group: company
  title: ''
  type: Newsroom
  url: https://www.findingsteel.com/news/
- group: auth
  href: https://artifacts.apis.io/findingsteel-com/security/findingsteel-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/findingsteel-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.findingsteel.com/
coverage:
  detail: the company publishes no developer documentation host and no machine-readable contract on its own domain
  evidence:
  - status: 200
    url: https://findingsteel.com/
  reason: no-developer-program
  state: none
created: '2026-11-08'
description: FindingSteel (广东匠心智造钢构有限公司) is a Chinese steel structure design, manufacturing, and installation company based in Foshan, Guangdong. It offers comprehensive services including deep design, fabrication, domestic and overseas project delivery, and on‑site installation support. Contact via phone +86 137 2676 6667 or email meetusomeday@163.com for quotations and project inquiries.
image: https://www.findingsteel.com/og-home.png
layout: provider
modified: '2026-11-08'
name: FindingSteel
nav: Providers
network: true
overview: FindingSteel is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Steel, Manufacturing, Construction, Engineering, and China.
random_paper: 0
score:
  band: minimal
  composite: 3.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.77
      facet: regulatory
      mean: 15.1
      score: 3.3
      weight: 0.15
    base: 5.71
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 3.94
  coverage:
    artifact_dirs: 8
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
    - china
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - greater-china
  previous_composite: 3.9
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 3.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: FindingSteel Domain Security
  slug: findingsteel-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: findingsteel-com
tags:
- Steel
- Manufacturing
- Construction
- Engineering
- China
website: https://www.findingsteel.com/
---
