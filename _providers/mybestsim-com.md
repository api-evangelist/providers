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
- description: API reference not publicly documented
  name: MyBestSim API
  slug: mybestsim-api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/mybestsim-com/llms/mybestsim-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/mybestsim-com-llms.txt
- group: other
  href: https://artifacts.apis.io/mybestsim-com/hosts/mybestsim-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/mybestsim-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/mybestsim-com/vendors/mybestsim-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/mybestsim-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://mybestsim.com/fr/mentions-legales/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://mybestsim.com/en/privacy-policy/
- group: company
  title: ''
  type: Blog
  url: https://mybestsim.com/en/blog/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/MyBestSim
- group: auth
  href: https://artifacts.apis.io/mybestsim-com/security/mybestsim-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/mybestsim-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://mybestsim.com/
coverage:
  checked: '2026-11-19'
  detail: No OpenAPI, AsyncAPI, GraphQL, or other machine‑readable contract is publicly available despite the site being openly reachable.
  evidence:
  - status: 404
    url: https://api.mybestsim.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-18'
description: MyBestSim is an independent eSIM comparison platform helping travelers find and purchase the best eSIM plans for their destinations. It aggregates offers from multiple providers, offering filters by data, duration, and price, and provides guides, blogs, and resources to simplify staying connected abroad. Founded by software engineer Etienne, the service aims to make international mobile connectivity affordable and hassle‑free for over 200,000 users worldwide.
image: https://mybestsim.com/wp-content/uploads/2024/03/logo-removebg-preview-1.png
layout: provider
modified: '2026-11-18'
name: MyBestSim
nav: Providers
network: true
overview: 'MyBestSim is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, eSIM, Travel, Comparison, and Mobile.


  MyBestSim''s developer surface includes engineering blog and 8 more developer resources.'
random_paper: 33
score:
  band: minimal
  composite: 10.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.31
      facet: regulatory
      mean: 15.1
      score: 13.0
      weight: 0.15
    base: 10.91
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.6
  coverage:
    artifact_dirs: 10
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
    developer_ergonomics: 2.3
    discoverability: 64.3
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 10.6
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 13.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: MyBestSim Domain Security
  slug: mybestsim-com-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: mybestsim-com
tags:
- Company
- eSIM
- Travel
- Comparison
- Mobile
website: https://mybestsim.com/
---
