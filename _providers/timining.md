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
  href: https://artifacts.apis.io/timining/llms/timining-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/timining-llms.txt
- group: other
  href: https://artifacts.apis.io/timining/hosts/timining-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/timining-hosts.yml
- group: other
  href: https://artifacts.apis.io/timining/vendors/timining-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/timining-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.timining.com/terminos-y-condiciones/
- group: company
  title: ''
  type: Blog
  url: https://www.timining.com/blog/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/timining
- group: auth
  href: https://artifacts.apis.io/timining/security/timining-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/timining-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.timining.com
coverage:
  checked: '2026-12-23'
  detail: No public developer portal or API documentation was found on timining.com.
  evidence:
  - status: 404
    url: https://www.timining.com/developers
  reason: no-developer-program
  state: none
created: '2026-12-23'
description: Timining is a technology company focused on providing advanced software solutions for the mining industry. It offers an intelligent platform that integrates operational data, geological models, and sensor inputs to deliver real‑time decision support, improve productivity, safety, and sustainability across mining operations. The company serves multiple mines in Chile, Peru, Australia, Brazil, Mexico, the USA, Canada and Colombia, and collaborates with global mining leaders.
image: https://www.timining.com/content/uploads/timining-logos-v2.png
layout: provider
modified: '2026-12-23'
name: Timining
nav: Providers
network: true
overview: 'Timining is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Mining, Software, Real-Time, Data Integration, and Sustainability.


  Timining''s developer surface includes engineering blog and 7 more developer resources.'
random_paper: 23
score:
  band: minimal
  composite: 6.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.55
      facet: regulatory
      mean: 15.1
      score: 4.8
      weight: 0.15
    base: 8.32
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 6.78
  coverage:
    artifact_dirs: 8
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 55.4
    operational_transparency: 4.8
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
    score: 4.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Timining Domain Security
  slug: timining-domain-security
  summary_line: TLSv1.3 · DMARC
slug: timining
tags:
- Mining
- Software
- Real-Time
- Data Integration
- Sustainability
website: https://www.timining.com
---
