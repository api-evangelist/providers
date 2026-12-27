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
  href: https://artifacts.apis.io/uppthera/hosts/uppthera-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/uppthera-hosts.yml
- group: other
  title: ''
  type: Leadership
  url: https://www.uppthera.com/about-us/leadership/
- group: auth
  href: https://artifacts.apis.io/uppthera/security/uppthera-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/uppthera-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.uppthera.com/
- group: company
  title: Press Releases
  type: Blog
  url: https://www.uppthera.com/investors/pr/
- group: operate
  title: Contact Us
  type: Support
  url: https://www.uppthera.com/customer/contact-us/
- group: company
  title: ''
  type: Careers
  url: https://www.uppthera.com/careers/open-positions/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/uppthera
- group: other
  title: ''
  type: EquityZen
  url: https://equityzen.com/company/uppthera
coverage:
  checked: '2026-12-24'
  detail: UPPTHERA is a Korean targeted-protein-degradation drug developer whose WordPress site www.uppthera.com publishes no developer docs or API contract (only the stock WordPress /wp-json/ index), api.uppthera.com does not resolve, and pre-flight found no OpenAPI, AsyncAPI, GraphQL or MCP surface.
  evidence:
  - status: 200
    url: https://www.uppthera.com/
  - status: 200
    url: https://www.uppthera.com/wp-json/
  - status: 0
    url: https://api.uppthera.com/
  reason: not-a-software-company
  state: none
created: '2026-12-24'
description: UPPTHERA Inc. (UPPTHERA Co., Ltd.) is a South Korean pharmaceutical venture company, founded in 2018, developing new drugs based on targeted protein degradation (TPD). It has built a proprietary novel E3 ligase (E3L) target identification solution called UPPGRADER and a chemoproteomics-based E3L ligand screening platform called UPPBEAT, and is advancing next-generation degraders, including a PLK1-targeting TPD candidate for small cell lung cancer. The company publishes no public developer API.
image: https://www.uppthera.com/wp/wp-content/uploads/2026/01/logo-1.svg
layout: provider
modified: '2026-12-24'
name: Uppthera
nav: Providers
network: true
overview: 'Uppthera is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Biotechnology, Pharmaceuticals, Drug Discovery, and Targeted Protein Degradation.


  Uppthera''s developer surface includes engineering blog, support, and 7 more developer resources.'
random_paper: 33
score:
  band: minimal
  composite: 4.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.1
      facet: regulatory
      mean: 15.1
      score: 1.1
      weight: 0.15
    base: 6.4
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 4.3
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
    developer_ergonomics: 7.0
    discoverability: 50.0
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 1.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Uppthera Domain Security
  slug: uppthera-domain-security
  summary_line: TLSv1.2
slug: uppthera
tags:
- Company
- Biotechnology
- Pharmaceuticals
- Drug Discovery
- Targeted Protein Degradation
- Oncology
- South Korea
website: https://www.uppthera.com/
---
