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
- description: Sonovate offers a funding and payments platform with APIs for recruitment agencies, staffing platforms and consultancies.
  name: Sonovate API
  slug: sonovate-api
artifact_total: 2
common:
- group: other
  href: https://artifacts.apis.io/sonovate-com/vendors/sonovate-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/sonovate-com-vendors.yml
- group: agent
  href: https://artifacts.apis.io/sonovate-com/llms/sonovate-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/sonovate-com-llms.txt
- group: other
  href: https://artifacts.apis.io/sonovate-com/hosts/sonovate-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/sonovate-com-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.sonovate.com/terms-and-conditions/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.sonovate.com/privacy/
- group: company
  title: ''
  type: Newsroom
  url: https://www.sonovate.com/company/newsroom/
- group: start
  title: ''
  type: Login
  url: https://www.sonovate.com/sign-in/
- group: company
  title: ''
  type: Blog
  url: https://www.sonovate.com/blog/
- group: start
  title: ''
  type: GettingStarted
  url: https://www.sonovate.com/blog/four-reasons-recruiters-cant-close-on-their-first-call/
- group: docs
  title: ''
  type: Documentation
  url: https://help.sonovate.com/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Sonovate
- group: auth
  href: https://artifacts.apis.io/sonovate-com/security/sonovate-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/sonovate-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://sonovate.com
- group: docs
  title: ''
  type: APIReference
  url: https://www.sonovate.com/products/api
coverage:
  checked: '2026-12-14'
  detail: No OpenAPI, AsyncAPI, GraphQL, gRPC or WSDL spec found on Sonovate's documented API page.
  evidence:
  - status: 200
    url: https://www.sonovate.com/products/api/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-14'
description: Sonovate provides a funding and payments platform for recruitment agencies, staffing platforms and consultancies. Founded in 2011, it helps modern workforce businesses manage cash flow, pay workers, and automate back‑office operations across 40+ countries, supporting over 3,300 customers with £9bn+ funded since 2014.
image: https://www.sonovate.com/wp-content/uploads/2026/09/Sonovate-Open-Graph.jpg
layout: provider
modified: '2026-12-14'
name: Sonovate
nav: Providers
network: true
overview: 'Sonovate is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Funding, Payments, Recruiting, Staffing Platforms, and Consultancies.


  Sonovate''s developer surface includes engineering blog, getting-started guide, documentation, API reference, and 10 more developer resources.'
random_paper: 3
score:
  band: emerging
  composite: 17.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.53
      facet: regulatory
      mean: 19.5
      score: 9.3
      weight: 0.15
    base: 18.81
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 17.28
  coverage:
    artifact_dirs: 9
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 1.4
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 30.2
    discoverability: 66.1
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 15.9
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 9.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Sonovate Domain Security
  slug: sonovate-com-domain-security
  summary_line: TLSv1.3 · DMARC
slug: sonovate-com
tags:
- Funding
- Payments
- Recruiting
- Staffing Platforms
- Consultancies
- Back Office Automation
- Fintech
- Workforce
website: https://sonovate.com
---
