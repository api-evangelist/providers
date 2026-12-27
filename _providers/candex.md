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
artifact_total: 2
common:
- group: company
  title: ''
  type: Website
  url: https://www.candex.com/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.candex.com/Pricing
- group: operate
  title: ''
  type: HelpCenter
  url: https://help.candex.com/hc/en-001
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.candex.com/Home/TermsOfUse
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.candex.com/Home/PrivacyPolicy
- group: start
  title: ''
  type: Login
  url: https://www.candex.com/SignIn/LogOn
- group: start
  title: ''
  type: SignUp
  url: https://www.candex.com/Registration/RegistrationRequest
- group: company
  title: ''
  type: Blog
  url: https://media.candex.com/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.candex.com/
- group: design
  href: https://artifacts.apis.io/candex/lifecycle/candex-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/candex-lifecycle.yml
- group: auth
  title: ''
  type: TrustCenter
  url: https://trust.candex.com/
- group: auth
  title: ''
  type: Compliance
  url: https://trust.candex.com/
- group: auth
  href: https://artifacts.apis.io/candex/security/candex-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/candex-domain-security.yml
- group: other
  href: https://artifacts.apis.io/candex/privacy/candex-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/candex-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/candex/compliance/candex-compliance.yml
  title: ''
  type: Attestations
  url: compliance/candex-compliance.yml
created: '2026-07-17'
description: Candex is a fintech "master vendor" platform that lets large enterprises engage, track, and pay long-tail, one-time, and hard-to-onboard suppliers across more than 50 countries without setting each vendor up in their own ERP or finance systems. A buyer configures Candex once; when it needs to purchase from a small or irregular supplier, it transacts with Candex, which handles supplier onboarding, tax and banking validation, compliance scans, PO and non-PO invoicing, and cross-border payment execution, then remits to the actual supplier. By consolidating tail-spend vendors and their records, Candex reduces administrative overhead, increases spend visibility and control, and makes "No PO, No Pay" policies achievable. The company integrates with existing procurement and finance stacks via API and bulk upload, but publishes no public developer portal or API reference.
image: https://www.candex.com/apple-touch-icon-144x144.png
layout: provider
modified: '2026-07-18'
name: Candex
nav: Providers
network: true
overview: 'Candex is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Financial Services, Fintech, Payments, and Procurement.


  Candex''s developer surface includes pricing, signup flow, engineering blog, and 12 more developer resources.'
random_paper: 27
score:
  band: emerging
  composite: 18.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.7
      facet: regulatory
      mean: 19.5
      score: 14.8
      weight: 0.15
    base: 19.56
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 18.85
  coverage:
    artifact_dirs: 9
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 57.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 48.2
    operational_transparency: 14.3
  previous_composite: 18.9
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 14.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/candex/candex-2026-07-25T204335.png
security:
- kind: domain-security
  name: Candex Domain Security
  slug: candex-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Candex Trust Center
  slug: candex-trust-center
  summary_line: SOC 2 Type II, ISO 27001
slug: candex
tags:
- Company
- Financial Services
- Fintech
- Payments
- Procurement
- Procure-to-Pay
- Tail Spend
- Vendor Management
- Accounts Payable
- B2B Payments
website: https://www.candex.com/
---
