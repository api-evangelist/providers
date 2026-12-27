---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - security
  - sandbox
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
artifact_total: 2
common:
- group: start
  href: https://artifacts.apis.io/bluesnap/sandbox/bluesnap-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/bluesnap-sandbox.yml
- group: auth
  href: https://artifacts.apis.io/bluesnap/authentication/bluesnap-authentication.yml
  title: ''
  type: Authentication
  url: authentication/bluesnap-authentication.yml
- group: agent
  href: https://artifacts.apis.io/bluesnap/llms/bluesnap-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/bluesnap-llms.txt
- group: agent
  href: https://artifacts.apis.io/bluesnap/well-known/bluesnap-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/bluesnap-well-known.yml
- group: other
  href: https://artifacts.apis.io/bluesnap/hosts/bluesnap-hosts.yml
  title: ''
  type: Hosts
  url: hosts/bluesnap-hosts.yml
- group: other
  href: https://artifacts.apis.io/bluesnap/vendors/bluesnap-vendors.yml
  title: ''
  type: Vendors
  url: vendors/bluesnap-vendors.yml
- group: build
  href: https://artifacts.apis.io/bluesnap/packages/bluesnap-packages.yml
  title: ''
  type: SDKs
  url: packages/bluesnap-packages.yml
- group: build
  href: https://artifacts.apis.io/bluesnap/packages/bluesnap-packages.yml
  title: ''
  type: Packages
  url: packages/bluesnap-packages.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.bluesnap.com/
- group: auth
  href: https://artifacts.apis.io/bluesnap/security/bluesnap-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/bluesnap-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.bluesnap.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developers.bluesnap.com/
- group: docs
  title: ''
  type: Documentation
  url: https://developers.bluesnap.com/llms.txt
- group: docs
  title: ''
  type: APIReference
  url: https://developers.bluesnap.com/reference
- group: start
  title: ''
  type: GettingStarted
  url: https://developers.bluesnap.com/v8976-Embedded-Payments/reference/overview
- group: operate
  title: ''
  type: Support
  url: https://support.bluesnap.com/
- group: company
  title: ''
  type: Blog
  url: https://www.bluesnap.com/blog/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.bluesnap.com/pricing/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://home.bluesnap.com/ecommerce/legal/terms_and_conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://home.bluesnap.com/ecommerce/legal/privacy-policy
- group: build
  title: ''
  type: Postman
  url: https://www.postman.com/bluesnap/workspace/bluesnap-api
- group: commercial
  href: https://artifacts.apis.io/bluesnap/terms/bluesnap-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/bluesnap-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/bluesnap/privacy/bluesnap-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/bluesnap-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/bluesnap/eligibility/bluesnap-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/bluesnap-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/bluesnap/ai-preferences/bluesnap-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/bluesnap-ai-preferences.yml
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: 401
    url: https://developers.bluesnap.com/mcp
  - status: 403
    url: https://api.bluesnap.com/mcp
  - status: 403
    url: https://cp.bluesnap.com/mcp
  - status: 403
    url: https://go.bluesnap.com/mcp
  - status: 200
    url: https://home.bluesnap.com/
  reason: partner-login
  state: gated
created: '2026-10-26'
description: BlueSnap provides a Global Payment Orchestration Platform that enables businesses to accept payments worldwide through a single integration. It supports multiple payment methods, currencies, and regions, offering tools for fraud prevention, chargeback management, and compliance. BlueSnap also offers embedded payment solutions, subscription billing, invoicing, and robust reporting APIs for developers to integrate and automate payment workflows.
image: https://www.bluesnap.com/wp-content/uploads/2024/10/bluesnap-logo-header.jpeg
layout: provider
modified: '2026-10-26'
name: BlueSnap
nav: Providers
network: true
overview: 'BlueSnap is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Payments, Fintech, and Global Payments.


  BlueSnap''s developer surface includes sandbox, authentication, documentation, API reference, getting-started guide, support, engineering blog, and 18 more developer resources.'
random_paper: 18
score:
  band: emerging
  composite: 24.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.39
      facet: regulatory
      mean: 19.5
      score: 16.9
      weight: 0.15
    base: 25.32
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 24.93
  coverage:
    artifact_dirs: 17
    catalog_earned: 22.0
    catalog_earned_first_party: 0.0
    catalog_gap: 93.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 38.3
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 55.8
    discoverability: 46.4
    operational_transparency: 14.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 24.9
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 16.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/bluesnap/bluesnap-2026-11-03T122105.png
security:
- kind: authentication
  name: BlueSnap Authentication
  slug: bluesnap-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: BlueSnap Domain Security
  slug: bluesnap-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: bluesnap
tags:
- Company
- Payments
- Fintech
- Global Payments
website: https://www.bluesnap.com/
---
