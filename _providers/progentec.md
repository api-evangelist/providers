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
  href: https://artifacts.apis.io/progentec/hosts/progentec-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/progentec-hosts.yml
- group: other
  href: https://artifacts.apis.io/progentec/vendors/progentec-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/progentec-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.progentec.com/terms-conditions
- group: company
  title: ''
  type: Newsroom
  url: https://www.progentec.com/news
- group: other
  title: ''
  type: Leadership
  url: https://www.progentec.com/team
- group: company
  title: ''
  type: Blog
  url: https://www.progentec.com/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Progentec
- group: auth
  href: https://artifacts.apis.io/progentec/security/progentec-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/progentec-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.progentec.com/
coverage:
  detail: the company publishes no developer documentation host and no machine-readable contract on its own domain
  evidence:
  - status: 200
    url: https://www.progentec.com/
  - status: 200
    url: https://www.nasdaqprivatemarket.com/
  reason: no-developer-program
  state: none
created: '2026-12-20'
description: Progentec Diagnostics, Inc. develops proactive care solutions leveraging proteomics and digital health technologies for autoimmune diseases such as systemic lupus erythematosus and multiple sclerosis. The company focuses on innovative diagnostic tools and risk indices, aiming to improve early detection and management of chronic conditions through advanced biomarker analysis and data-driven health insights.
image: http://static1.squarespace.com/static/5cacb3efb7c92c4d24f8ed9f/t/5ee28cab2ca3bd794397e96a/1591905454933/progentec-logo-1200w-R.png?format=1500w
layout: provider
modified: '2026-12-20'
name: Progentec
nav: Providers
network: true
overview: 'Progentec is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Diagnostics, Proteomics, Digital Health, and Autoimmune.


  Progentec''s developer surface includes engineering blog and 8 more developer resources.'
random_paper: 7
score:
  band: minimal
  composite: 7.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.96
      facet: regulatory
      mean: 12.1
      score: 5.7
      weight: 0.15
    base: 7.96
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.0
  coverage:
    artifact_dirs: 7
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
    discoverability: 51.8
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
    matched_via: tags
    regime: Health
    regime_id: health
    score: 5.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Progentec Domain Security
  slug: progentec-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: progentec
tags:
- Company
- Diagnostics
- Proteomics
- Digital Health
- Autoimmune
website: https://www.progentec.com/
---
