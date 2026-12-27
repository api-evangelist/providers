---
access_model:
  confidence: low
  gated: none
  gated_source:
  - onboarding
  label: Self-serve signup
  onboarding: self-serve
  pricing: unknown
  public: false
  source:
  - authentication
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
    protected_resource_metadata: documented
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 16.5
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: API documentation for Hurdlr's expense and mileage tracking platform.
  name: Hurdlr API
  slug: hurdlr-api
artifact_total: 3
common:
- group: other
  href: https://artifacts.apis.io/hurdlr/a2a/hurdlr-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/hurdlr-a2a.yml
- group: auth
  href: https://artifacts.apis.io/hurdlr/authentication/hurdlr-authentication.yml
  title: ''
  type: Authentication
  url: authentication/hurdlr-authentication.yml
- group: agent
  href: https://artifacts.apis.io/hurdlr/llms/hurdlr-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/hurdlr-llms.txt
- group: auth
  href: https://artifacts.apis.io/hurdlr/well-known/hurdlr-university-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/hurdlr-university-security.txt
- group: agent
  href: https://artifacts.apis.io/hurdlr/well-known/hurdlr-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/hurdlr-well-known.yml
- group: other
  href: https://artifacts.apis.io/hurdlr/hosts/hurdlr-hosts.yml
  title: ''
  type: Hosts
  url: hosts/hurdlr-hosts.yml
- group: other
  href: https://artifacts.apis.io/hurdlr/vendors/hurdlr-vendors.yml
  title: ''
  type: Vendors
  url: vendors/hurdlr-vendors.yml
- group: company
  title: ''
  type: Newsroom
  url: https://www.hurdlr.com/press/deductr-acquisition
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.tight.com/v4.0/api-reference/invoicing/get-invoice-setup
- group: docs
  title: ''
  type: Documentation
  url: https://dev.hurdlr.com/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.tight.com/llms.txt
- group: auth
  href: https://artifacts.apis.io/hurdlr/security/hurdlr-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/hurdlr-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.hurdlr.com/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.hurdlr.com/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.hurdlr.com/terms
- group: other
  title: ''
  type: EULA
  url: https://www.hurdlr.com/eula
- group: operate
  title: ''
  type: HelpCenter
  url: https://university.hurdlr.com/
- group: company
  title: ''
  type: Blog
  url: https://www.hurdlr.com/freelancer-blog
coverage:
  checked: '2026-11-16'
  detail: Documentation site renders HTML and requires markdown requests; no machine-readable spec found.
  evidence:
  - status: 301
    url: https://docs.hurdlr.com
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-16'
description: Hurdlr provides an automatic business expense and mileage tracking platform designed for freelancers and small business owners. The service captures expenses, mileage, income streams, and tax deductions in real-time, helping users maximize deductions and simplify accounting. It offers invoicing, accounting integrations, and tax estimate tools, aiming to save users time and money while ensuring compliance with tax regulations.
image: https://cdn.prod.website-files.com/59a6e87e38c73b0001ee52f6/5e680f0f0bdde23457d9df44_OGimage.png
layout: provider
modified: '2026-11-16'
name: Hurdlr
nav: Providers
network: true
overview: 'Hurdlr is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Finance, Expense Tracking, Mileage Tracking, and Tax Automation.


  Hurdlr''s developer surface includes authentication, getting-started guide, documentation, API reference, engineering blog, and 13 more developer resources.'
random_paper: 17
score:
  band: emerging
  composite: 21.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.84
      facet: regulatory
      mean: 15.1
      score: 20.7
      weight: 0.15
    base: 20.7
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 21.54
  coverage:
    artifact_dirs: 12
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
    developer_ergonomics: 41.9
    discoverability: 76.8
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 21.5
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 20.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/hurdlr/hurdlr-2026-12-08T215509.png
security:
- kind: authentication
  name: Hurdlr Authentication
  slug: hurdlr-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Hurdlr Domain Security
  slug: hurdlr-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: hurdlr
tags:
- Company
- Finance
- Expense Tracking
- Mileage Tracking
- Tax Automation
- Invoicing
website: https://www.hurdlr.com/
---
