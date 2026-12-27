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
    mcp_server: verified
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
  score: 26.8
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: company
  title: ''
  type: Website
  url: https://pemo.io
- group: commercial
  title: ''
  type: Pricing
  url: https://pemo.io/pricing
- group: company
  title: ''
  type: Blog
  url: https://pemo.io/blog
- group: operate
  title: ''
  type: Support
  url: https://help.pemo.io/en/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://pemo.io/terms-and-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://pemo.io/privacy-policy
- group: start
  title: ''
  type: SignUp
  url: https://app.pemo.io/signup
- group: start
  title: ''
  type: Login
  url: https://app.pemo.io/login
- group: auth
  href: https://artifacts.apis.io/pemo/security/pemo-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/pemo-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/pemo/terms/pemo-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/pemo-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/pemo/privacy/pemo-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/pemo-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/pemo/eligibility/pemo-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/pemo-eligibility.yml
created: '2026-07-17'
description: Pemo is a UAE-based fintech offering smart corporate cards and an all-in-one spend management platform for businesses across the United Arab Emirates and Saudi Arabia. The product combines physical and virtual corporate cards with expense management, automated receipt capture, invoice management, and accounting automation, giving finance teams real-time control and visibility over company spending. Pemo serves more than 10,000 companies and is backed by investors including Speedinvest. Pemo does not currently publish a public developer API or documentation portal; this profile tracks the company's identity and public web surface in the API Evangelist network.
image: https://pemo.io/favicon.ico
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.pemo.io over HTTP.
  name: Pemo MCP Server
  slug: pemo
modified: '2026-07-20'
name: Pemo
nav: Providers
network: true
overview: 'Pemo is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Fintech, Corporate Cards, Spend Management, and Expense Management.


  Pemo''s developer surface includes pricing, engineering blog, support, signup flow, and 8 more developer resources.'
random_paper: 33
score:
  band: emerging
  composite: 15.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.45
      facet: regulatory
      mean: 19.5
      score: 9.8
      weight: 0.15
    base: 16.59
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 15.14
  coverage:
    artifact_dirs: 11
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 46.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 58.3
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - saudi-arabia
    - united-arab-emirates
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - mena
    - middle-east
  previous_composite: 15.1
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 9.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/pemo/pemo-2026-09-02T150958.png
security:
- kind: domain-security
  name: Pemo Domain Security
  slug: pemo-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: pemo
tags:
- Company
- Fintech
- Corporate Cards
- Spend Management
- Expense Management
- Accounting Automation
- Invoice Management
- United Arab Emirates
- Saudi Arabia
- Payments
website: https://pemo.io
---
