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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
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
    well_known_catalog: true
  schema_version: '0.2'
  score: 18.7
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: agent
  href: https://artifacts.apis.io/oneuedu-com/llms/oneuedu-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/oneuedu-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/oneuedu-com/well-known/oneuedu-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/oneuedu-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/oneuedu-com/hosts/oneuedu-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/oneuedu-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/oneuedu-com/vendors/oneuedu-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/oneuedu-com-vendors.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.oneuedu.com/privacy-policy
- group: commercial
  title: ''
  type: Pricing
  url: https://www.oneuedu.com/agent-tools/pricing
- group: company
  title: ''
  type: Newsroom
  url: https://www.oneuedu.com/news
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/OneUEdu
- group: auth
  href: https://artifacts.apis.io/oneuedu-com/security/oneuedu-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/oneuedu-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://oneuedu.com/
- group: docs
  title: ''
  type: Documentation
  url: https://www.oneuedu.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://www.oneuedu.com/
- group: start
  title: ''
  type: GettingStarted
  url: https://www.oneuedu.com/
coverage:
  checked: '2026-11-20'
  detail: No OpenAPI, AsyncAPI, GraphQL, or other machine‑readable contract discovered despite probing known API hosts.
  evidence:
  - status: 0
    url: https://api.oneuedu.com/openapi.json
  - status: 0
    url: https://api.oneuedu.com/openapi.yaml
  - status: 301
    url: https://oneuedu.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-19'
description: 万友教育是一家专注于澳洲留学移民服务的教育机构，提供从签证办理、学校申请到后续安置的全链条支持。公司以科技为基，以人才为本，利用AI辅助工具提升咨询效率，帮助学生实现留学梦想。服务覆盖500+学生签证、485工作签证等多种类别，拥有遍布悉尼、墨尔本、昆士兰等地区的本地团队，提供一站式留学规划、语言培训、职业发展等综合服务。
image: https://www.oneuedu.com/images/og-default.png
layout: provider
modified: '2026-11-19'
name: 万友教育
nav: Providers
network: true
overview: '万友教育 is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Education, Immigration, Australia, Student Visa, and Technology.


  万友教育''s developer surface includes pricing, documentation, getting-started guide, and 10 more developer resources.'
random_paper: 1
score:
  band: emerging
  composite: 12.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.04
      facet: regulatory
      mean: 18.4
      score: 4.8
      weight: 0.15
    base: 14.88
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.84
  coverage:
    artifact_dirs: 9
    catalog_earned: 22.0
    catalog_earned_first_party: 0.0
    catalog_gap: 93.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 30.2
    discoverability: 48.2
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - australia
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - anz
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 12.8
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 4.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: 万友教育 Domain Security
  slug: oneuedu-com-domain-security
  summary_line: TLSv1.3 · DMARC
slug: oneuedu-com
tags:
- Education
- Immigration
- Australia
- Student Visa
- Technology
website: https://oneuedu.com/
---
