---
access_model:
  confidence: high
  gated: partner
  gated_source:
  - tag:No Public API
  - description
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - rate-limits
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
    auth_clarity: bearer
    cli: half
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 7.3
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: 'Not a self-serve public API - there is no published base URL, API reference, or API key signup. Once a pro or CRM partner is approved by an Angi Ads Client Success Manager, Angi Ads/Angi Leads pushes '
  name: Angi Leads Delivery (Webhook) API
  slug: angi-leads-delivery-api
- description: An OAuth-style "Sign in with Angi" account-linking flow used by a short, approved list of CRM and field-service management partners (ServiceTitan, Jobber) to connect a pro's Angi account and receive a
  name: Angi Pro Account Linking (Sign in with Angi)
  slug: angi-pro-account-linking
artifact_total: 7
common:
- group: operate
  href: https://artifacts.apis.io/angi/rate-limits/angi-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/angi-rate-limits.yml
- group: build
  href: https://artifacts.apis.io/angi/packages/angi-packages.yml
  title: ''
  type: SDKs
  url: packages/angi-packages.yml
- group: build
  href: https://artifacts.apis.io/angi/packages/angi-packages.yml
  title: ''
  type: Packages
  url: packages/angi-packages.yml
- group: auth
  href: https://artifacts.apis.io/angi/security/angi-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/angi-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/angi/authentication/angi-authentication.yml
  title: ''
  type: Authentication
  url: authentication/angi-authentication.yml
- group: auth
  href: https://artifacts.apis.io/angi/well-known/angi-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/angi-security.txt
- group: auth
  href: https://artifacts.apis.io/angi/well-known/angi-intercom-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/angi-intercom-security.txt
- group: auth
  href: https://artifacts.apis.io/angi/well-known/angi-api-intercom-help-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/angi-api-intercom-help-security.txt
- group: auth
  href: https://artifacts.apis.io/angi/well-known/angi-angi-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/angi-angi-security.txt
- group: agent
  href: https://artifacts.apis.io/angi/well-known/angi-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/angi-well-known.yml
- group: other
  href: https://artifacts.apis.io/angi/hosts/angi-hosts.yml
  title: ''
  type: Hosts
  url: hosts/angi-hosts.yml
- group: other
  href: https://artifacts.apis.io/angi/vendors/angi-vendors.yml
  title: ''
  type: Vendors
  url: vendors/angi-vendors.yml
- group: start
  title: ''
  type: SignUp
  url: https://signup.angi.com/pro
- group: start
  title: ''
  type: GettingStarted
  url: https://help.servicetitan.com/docs/pricebook-pro-setup-guide-in-servicetitan-max
- group: auth
  href: https://artifacts.apis.io/angi/security/angi-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/angi-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/angi/security/angi-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/angi-domain-security.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/angi
- group: company
  title: ''
  type: Website
  url: https://www.angi.com
- group: docs
  title: ''
  type: Documentation
  url: https://intercom.help/angi/en/collections/12900573-api-integrations
- group: commercial
  href: https://artifacts.apis.io/angi/plans/angi-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/angi-plans-pricing.yml
- group: company
  title: ''
  type: Blog
  url: https://www.angi.com/articles
coverage:
  checked: '2026-12-06'
  detail: API documentation is served as JavaScript-rendered pages on intercom.help, preventing automated spec retrieval.
  evidence:
  - status: 200
    url: https://intercom.help/angi/en/articles/10288125-setting-up-api-integration-with-angi
  reason: js-rendered-docs
  state: unreadable
created: '2026-07-03'
description: 'Angi (formerly Angie''s List, founded 1995) is a digital home services marketplace connecting homeowners with home service professionals for repair, maintenance, and improvement projects. Angie''s List merged with IAC''s HomeAdvisor in 2017 under parent ANGI Homeservices Inc.; in March 2021 the consumer brand and parent company were both renamed Angi, with HomeAdvisor continuing as the pro-facing "Angi Leads" lead-generation business. IAC fully spun off its stake in April 2025, making Angi Inc. (NASDAQ: ANGI) an independent public company. Angi does not operate a self-serve public developer portal or publish an API reference. It does offer a gated, partner-only lead-delivery mechanism: Angi Ads/Angi Leads pushes new homeowner leads as JSON to a webhook URL a pro''s CRM provides (authenticated with an X-API-KEY header), and an OAuth-style "Sign in with Angi" account-linking flow used by a short list of approved CRM/field-service partners (ServiceTitan, Jobber) to receive lead
  and booking data. Both require a direct arrangement with an Angi Ads Client Success Manager rather than self-serve API keys.'
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/angi.png
layout: provider
modified: '2026-07-03'
name: Angi
nav: Providers
network: true
overview: 'Angi is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Home Services, Marketplace, Leads, Angie''s List, and Home Advisor.


  Angi''s developer surface includes authentication, signup flow, getting-started guide, documentation, engineering blog, and 16 more developer resources.'
plans:
- name: Angi Plans Pricing
  plan_count: 3
  slug: angi-plans-pricing
random_paper: 15
rate_limits:
- limit_count: 2
  name: Angi Rate Limits
  slug: angi-rate-limits
score:
  band: emerging
  composite: 26.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.57
      facet: regulatory
      mean: 15.1
      score: 18.9
      weight: 0.15
    base: 25.53
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 26.1
  coverage:
    artifact_dirs: 15
    catalog_earned: 43.0
    catalog_earned_first_party: 8.0
    catalog_gap: 72.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 58.1
    discoverability: 67.9
    operational_transparency: 28.6
  previous_composite: 26.1
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 18.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/angi/angi-2026-08-07T161409.png
security:
- kind: authentication
  name: Angi Authentication
  slug: angi-authentication
  summary_line: 3 schemes
- kind: domain-security
  name: Angi Domain Security
  slug: angi-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Angi Vulnerability Disclosure
  slug: angi-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: angi
tags:
- Home Services
- Marketplace
- Leads
- Angie's List
- Home Advisor
- IaC
- Webhook
- Reviews
- Ratings
- Local Services
- Consumer
- Contractors
website: https://www.angi.com
---
