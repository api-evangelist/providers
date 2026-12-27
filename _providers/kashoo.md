---
access_model:
  confidence: low
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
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
    markdown_negotiation: true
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
  score: 19.2
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Kashoo provides an accounting API documented at the Help Center. No machine‑readable OpenAPI, GraphQL, AsyncAPI, gRPC or WSDL contracts were found.
  name: Kashoo API
  slug: kashoo-api
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/kashoo/plans/kashoo-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/kashoo-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/kashoo/llms/kashoo-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/kashoo-llms.txt
- group: auth
  href: https://artifacts.apis.io/kashoo/well-known/kashoo-help-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/kashoo-help-security.txt
- group: agent
  href: https://artifacts.apis.io/kashoo/well-known/kashoo-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/kashoo-well-known.yml
- group: other
  href: https://artifacts.apis.io/kashoo/hosts/kashoo-hosts.yml
  title: ''
  type: Hosts
  url: hosts/kashoo-hosts.yml
- group: other
  href: https://artifacts.apis.io/kashoo/vendors/kashoo-vendors.yml
  title: ''
  type: Vendors
  url: vendors/kashoo-vendors.yml
- group: build
  href: https://artifacts.apis.io/kashoo/packages/kashoo-packages.yml
  title: ''
  type: SDKs
  url: packages/kashoo-packages.yml
- group: build
  href: https://artifacts.apis.io/kashoo/packages/kashoo-packages.yml
  title: ''
  type: Packages
  url: packages/kashoo-packages.yml
- group: company
  title: ''
  type: Newsroom
  url: https://kashoo.com/press/
- group: start
  title: ''
  type: Login
  url: https://app.kashoo.com/signin
- group: company
  title: ''
  type: Blog
  url: https://www.kashoo.com/blog
- group: start
  title: ''
  type: GettingStarted
  url: https://app.kashoo.com/setup/user
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Kashoo
- group: auth
  href: https://artifacts.apis.io/kashoo/security/kashoo-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/kashoo-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://kashoo.com
- group: docs
  title: ''
  type: Documentation
  url: https://help.kashoo.com
- group: commercial
  title: ''
  type: Pricing
  url: https://kashoo.com/pricing/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://assets.kashoo.com/termsofservice.html
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://assets.kashoo.com/privacypolicy.html
- group: operate
  title: ''
  type: Support
  url: https://help.kashoo.com
coverage:
  checked: '2026-12-05'
  detail: Help Center pages are rendered via JavaScript, preventing machine‑readable spec discovery.
  evidence:
  - status: 200
    url: https://help.kashoo.com
  reason: js-rendered-docs
  state: unreadable
created: '2026-12-04'
description: Kashoo provides simple online accounting software for small businesses, offering invoicing, bank feed syncing, expense tracking, multi-currency support, and payroll integrations. Based in Vancouver, Canada, the company serves over 180 countries with a focus on ease of use, double‑entry bookkeeping, and robust security features like two‑factor authentication. It offers a single plan with unlimited users and a 14‑day free trial, emphasizing transparency and customer support through its help center and community resources.
image: https://kashoo.com/wp-content/uploads/2026/09/Kashoo-Home-V5.svg
layout: provider
modified: '2026-12-04'
name: Kashoo
nav: Providers
network: true
overview: 'Kashoo is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Accounting, Small Business, Software-as-a-Service, Invoicing, and Multi-Currency.


  Kashoo''s developer surface includes engineering blog, getting-started guide, documentation, pricing, support, and 15 more developer resources.'
plans:
- name: Kashoo Plans Pricing
  plan_count: 1
  slug: kashoo-plans-pricing
random_paper: 5
score:
  band: thin
  composite: 28.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.84
      facet: regulatory
      mean: 15.1
      score: 20.7
      weight: 0.15
    base: 27.16
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 28.0
  coverage:
    artifact_dirs: 13
    catalog_earned: 40.0
    catalog_earned_first_party: 8.0
    catalog_gap: 75.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 53.2
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 34.9
    discoverability: 76.8
    operational_transparency: 14.3
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - canada
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 28.0
  provenance:
    mcp: derived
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
screenshot: https://apis.io/screenshots/kashoo/kashoo-2026-12-08T222504.png
security:
- kind: domain-security
  name: Kashoo Domain Security
  slug: kashoo-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: kashoo
tags:
- Accounting
- Small Business
- Software-as-a-Service
- Invoicing
- Multi-Currency
website: https://kashoo.com
---
