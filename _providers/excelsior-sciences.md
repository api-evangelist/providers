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
    consent_identity: false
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 18.3
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: agent
  href: https://artifacts.apis.io/excelsior-sciences/well-known/excelsior-sciences-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/excelsior-sciences-well-known.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://excelsiorsci.com/terms-of-use/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://excelsiorsci.com/privacy-policy/
- group: company
  title: ''
  type: Newsroom
  url: https://excelsiorsci.com/category/news/
- group: company
  title: ''
  type: Blog
  url: https://excelsiorsci.com/category/blog/
- group: other
  href: https://artifacts.apis.io/excelsior-sciences/hosts/excelsior-sciences-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/excelsior-sciences-hosts.yml
- group: auth
  href: https://artifacts.apis.io/excelsior-sciences/security/excelsior-sciences-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/excelsior-sciences-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://excelsiorsci.com
coverage:
  checked: '2026-12-22'
  detail: No public API documentation or machine‑readable contract was found on the provider’s website or API subdomains.
  evidence:
  - status: 0
    url: https://api.excelsiorsci.com/openapi.json
  reason: not-a-software-company
  state: none
created: '2026-12-01'
description: Excelsior Sciences is a biotechnology and research company focused on developing advanced scientific solutions and services. The company aims to accelerate innovation in life sciences through cutting‑edge platforms, data analytics, and collaborative research initiatives. While detailed public information is limited, the organization positions itself as a partner for academic, pharmaceutical, and industrial stakeholders seeking to advance scientific discovery and translate research into practical applications.
image: https://excelsiorsci.com/wp-content/uploads/2025/12/facebook_image-scaled.jpg
layout: provider
modified: '2026-12-01'
name: Excelsior Sciences
nav: Providers
network: true
overview: 'Excelsior Sciences is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Biotechnology, Research, Life Sciences, Data Analytics, and Collaboration.


  Excelsior Sciences'' developer surface includes engineering blog and 7 more developer resources.'
random_paper: 24
score:
  band: minimal
  composite: 9.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.15
      facet: regulatory
      mean: 12.1
      score: 13.1
      weight: 0.15
    base: 8.86
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.01
  coverage:
    artifact_dirs: 7
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 5.9
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 50.0
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 3.1
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 13.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: rising
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Excelsior Sciences Domain Security
  slug: excelsior-sciences-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: excelsior-sciences
tags:
- Biotechnology
- Research
- Life Sciences
- Data Analytics
- Collaboration
website: https://excelsiorsci.com
---
