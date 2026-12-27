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
  href: https://artifacts.apis.io/shaperon4712/llms/shaperon4712-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/shaperon4712-llms.txt
- group: other
  href: https://artifacts.apis.io/shaperon4712/hosts/shaperon4712-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/shaperon4712-hosts.yml
- group: other
  href: https://artifacts.apis.io/shaperon4712/vendors/shaperon4712-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/shaperon4712-vendors.yml
- group: auth
  href: https://artifacts.apis.io/shaperon4712/security/shaperon4712-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/shaperon4712-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.shaperon.com/en/main/main
- group: company
  title: ''
  type: Newsroom
  url: https://www.shaperon.com/en/sub/news
- group: other
  title: ''
  type: Leadership
  url: https://www.shaperon.com/en/sub/our_team
- group: company
  title: ''
  type: InvestorRelations
  url: https://www.shaperon.com/en/sub/disclosure
- group: company
  title: ''
  type: Careers
  url: https://www.shaperon.com/en/sub/recruitment
- group: operate
  title: ''
  type: Contact
  url: https://www.shaperon.com/en/sub/contact
- group: operate
  title: ''
  type: Support
  url: https://help.shaperon.com/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/shaperon/
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/@Shaperonofficial
coverage:
  checked: '2026-12-24'
  detail: Shaperon is a KOSDAQ-listed immunotherapy biotech; shaperon.com is a corporate site and help.shaperon.com is only a remote-support (원격 지원) page, and contract discovery on api.shaperon.com, shaperon.com, www.shaperon.com and help.shaperon.com found no OpenAPI, AsyncAPI, GraphQL or MCP surface.
  evidence:
  - status: 200
    url: https://shaperon.com
  - status: 200
    url: https://help.shaperon.com/
  reason: not-a-software-company
  state: none
created: '2026-12-21'
description: 'Shaperon Inc. (주식회사 샤페론, KOSDAQ: 378800) is a South Korean biotech company, founded in 2008, that develops next-generation immunotherapies. Its work centres on inflammasome inhibitors, NanoMab nanobody antibodies and an AI drug-design platform, and its pipeline includes Nugel, Nucerin and Ovizumab candidates. Its corporate site (shaperon.com) publishes company news, disclosures and careers; no developer API is linked from the site.'
image: https://www.shaperon.com/en/img/logo/ful_logo.png
layout: provider
modified: '2026-12-24'
name: Shaperon
nav: Providers
network: true
overview: 'Shaperon is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Biotechnology, Immunotherapy, Drug Discovery, and Antibodies.


  Shaperon''s developer surface includes support, YouTube channel, and 11 more developer resources.'
random_paper: 30
score:
  band: minimal
  composite: 4.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.1
      facet: regulatory
      mean: 15.1
      score: 1.1
      weight: 0.15
    base: 6.83
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 4.73
  coverage:
    artifact_dirs: 9
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 4.7
    discoverability: 58.9
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    mcp: derived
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
  name: Shaperon Domain Security
  slug: shaperon4712-domain-security
  summary_line: TLSv1.3 · DMARC
slug: shaperon4712
tags:
- Company
- Biotechnology
- Immunotherapy
- Drug Discovery
- Antibodies
- Pharmaceuticals
- South Korea
- KOSDAQ
website: https://www.shaperon.com/en/main/main
---
