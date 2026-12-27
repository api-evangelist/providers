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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 2.5
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 3
common:
- group: other
  href: https://artifacts.apis.io/wondertx/hosts/wondertx-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/wondertx-hosts.yml
- group: auth
  href: https://artifacts.apis.io/wondertx/security/wondertx-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/wondertx-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://wondertx.ai/
- group: company
  title: ''
  type: Blog
  url: https://wondertx.ai/blog/index.html
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/wondertx/
- group: company
  title: ''
  type: X (Twitter)
  url: https://x.com/WonderTxAi
coverage:
  checked: '2026-12-24'
  detail: WonderTx is a three-person drug-discovery biotech whose site serves only an index, an about/thesis page and a blog; no docs, API host or developer page exists (api.wondertx.ai does not resolve, /docs, /developers and /api return 404).
  evidence:
  - status: 200
    url: https://wondertx.ai/about.html
  - status: 404
    url: https://wondertx.ai/docs
  - status: 404
    url: https://wondertx.ai/developers
  - status: 404
    url: https://wondertx.ai/llms.txt
  reason: not-a-software-company
  state: none
created: '2026-12-24'
description: WonderTx is a San Francisco AI-native biotech, backed by Y Combinator, working on replacing needles with pills. It builds extrapolative frontier models intended to reason beyond their training data, aimed at undruggable protein interfaces that lack a tractable chemical starting point, so that diseases treated today with injected biologics could be pursued with oral small molecules. The company publishes no public API, SDK or developer program; its site is a short thesis page and a research blog.
image: https://wondertx.ai/assets/favicon/favicon-192x192.png
layout: provider
modified: '2026-12-24'
name: WonderTx
nav: Providers
network: true
overview: 'WonderTx is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Biotechnology, Drug Discovery, Artificial Intelligence, and Machine Learning.


  WonderTx''s developer surface includes engineering blog and 5 more developer resources.'
plans:
- name: WonderTx Plans Pricing
  plan_count: 0
  slug: wondertx-plans-pricing
random_paper: 11
rate_limits:
- limit_count: 0
  name: WonderTx Rate Limits
  slug: wondertx-rate-limits
score:
  band: minimal
  composite: 3.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.95
      facet: regulatory
      mean: 15.1
      score: 2.1
      weight: 0.15
    base: 5.28
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 3.33
  coverage:
    artifact_dirs: 8
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 48.2
    operational_transparency: 0.0
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 2.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: WonderTx Domain Security
  slug: wondertx-domain-security
  summary_line: TLSv1.3 · DMARC
slug: wondertx
tags:
- Company
- Biotechnology
- Drug Discovery
- Artificial Intelligence
- Machine Learning
- Small Molecule
- Y Combinator
website: https://wondertx.ai/
---
