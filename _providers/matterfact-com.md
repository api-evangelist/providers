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
- description: Matterfact provides an autonomous AI research platform for investment teams. The developer portal is at https://dev.matterfact.com/.
  name: Matterfact API
  slug: matterfact-api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/matterfact-com/llms/matterfact-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/matterfact-com-llms.txt
- group: other
  href: https://artifacts.apis.io/matterfact-com/hosts/matterfact-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/matterfact-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/matterfact-com/vendors/matterfact-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/matterfact-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.matterfact.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.matterfact.com/privacy
- group: company
  title: ''
  type: Newsroom
  url: https://www.matterfact.com/news
- group: start
  title: ''
  type: Login
  url: https://app.matterfact.com/auth/sign-in
- group: other
  title: ''
  type: Leadership
  url: https://www.matterfact.com/team
- group: start
  title: ''
  type: DeveloperPortal
  url: https://dev.matterfact.com/
- group: company
  title: ''
  type: Blog
  url: https://www.matterfact.com/blog
- group: auth
  href: https://artifacts.apis.io/matterfact-com/security/matterfact-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/matterfact-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://matterfact.com/
- group: docs
  title: ''
  type: Documentation
  url: https://www.matterfact.com/security
created: '2026-11-18'
description: Matterfact provides an autonomous AI research platform for investment teams, offering agent swarms, frontier language models, and integrated data sources to deliver real‑time analysis, dashboards, and research workflows. The service is enterprise‑focused, single‑tenant, SOC 2 Type II audited, and connects to data warehouses like Snowflake, S3, and BigQuery, while sourcing licensed financial data from FactSet, S&P Capital IQ, Quartr, MT Newswire, and SEC EDGAR.
image: https://www.matterfact.com/og/default-5363a4adc0.jpg
layout: provider
modified: '2026-11-18'
name: Matterfact
nav: Providers
network: true
overview: 'Matterfact is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Finance, Artificial Intelligence, Data, Enterprise, and Investment.


  Matterfact''s developer surface includes engineering blog, documentation, and 11 more developer resources.'
random_paper: 31
score:
  band: emerging
  composite: 15.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.91
      facet: regulatory
      mean: 15.1
      score: 9.0
      weight: 0.15
    base: 16.51
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 15.6
  coverage:
    artifact_dirs: 11
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 20.9
    discoverability: 67.9
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 15.6
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 9.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/matterfact-com/matterfact-com-2026-12-08T230343.png
security:
- kind: domain-security
  name: Matterfact Domain Security
  slug: matterfact-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: matterfact-com
tags:
- Finance
- Artificial Intelligence
- Data
- Enterprise
- Investment
website: https://matterfact.com/
---
