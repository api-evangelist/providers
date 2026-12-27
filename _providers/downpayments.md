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
- description: API for Downpayments platform providing access to real estate financing services.
  name: Downpayments API
  slug: downpayments-api
artifact_total: 2
common:
- group: other
  href: https://artifacts.apis.io/downpayments/hosts/downpayments-hosts.yml
  title: ''
  type: Hosts
  url: hosts/downpayments-hosts.yml
- group: other
  href: https://artifacts.apis.io/downpayments/vendors/downpayments-vendors.yml
  title: ''
  type: Vendors
  url: vendors/downpayments-vendors.yml
- group: auth
  href: https://artifacts.apis.io/downpayments/security/downpayments-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/downpayments-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://downpayments.com/
- group: docs
  title: ''
  type: Documentation
  url: https://downpayments.com/about-us
- group: docs
  title: ''
  type: APIReference
  url: https://downpayments.com/faq
- group: start
  title: ''
  type: GettingStarted
  url: https://downpayments.com/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://downpayments.com/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://downpayments.com/terms-of-service
- group: other
  title: ''
  type: x-coverage
  url: https://downpayments.com/faq
- group: auth
  href: https://artifacts.apis.io/downpayments/security/downpayments-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/downpayments-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://downpayments.com/
- group: docs
  title: ''
  type: Documentation
  url: https://downpayments.com/about-us
- group: docs
  title: ''
  type: APIReference
  url: https://downpayments.com/faq
- group: start
  title: ''
  type: GettingStarted
  url: https://downpayments.com/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://downpayments.com/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://downpayments.com/terms-of-service
- group: commercial
  href: https://artifacts.apis.io/downpayments/terms/downpayments-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/downpayments-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/downpayments/privacy/downpayments-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/downpayments-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/downpayments/eligibility/downpayments-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/downpayments-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/downpayments/data-license/downpayments-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/downpayments-data-license.yml
coverage:
  checked: '2026-10-24'
  detail: The provider's documentation pages are HTML without any published OpenAPI, AsyncAPI, GraphQL, gRPC, or WSDL specifications.
  evidence:
  - status: 200
    url: https://downpayments.com/faq
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-10-24'
description: Downpayments is a real estate fintech company that enables homeowners to access the equity in their property to finance down payments on new investments. By offering interest‑free or low‑rate financing up to 10% of a home’s value, it helps buyers purchase additional properties without depleting savings, while providing flexible repayment terms and in‑house brokerage services.
image: https://cdn.prod.website-files.com/657ba3b9e307f30e78525a64/657bc2bc630e91535964fc1b_downpayments-opengraph.webp
layout: provider
modified: '2026-10-24'
name: Downpayments
nav: Providers
network: true
overview: 'Downpayments is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Fintech, Real Estate, Home Equity, Mortgage, and Investment.


  Downpayments'' developer surface includes documentation, API reference, getting-started guide, and 18 more developer resources.'
random_paper: 1
score:
  band: emerging
  composite: 16.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.83
      facet: regulatory
      mean: 15.1
      score: 9.6
      weight: 0.15
    base: 17.25
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 16.43
  coverage:
    artifact_dirs: 12
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 29.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 27.9
    discoverability: 57.1
    operational_transparency: 0.0
  previous_composite: 16.4
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 9.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/downpayments/downpayments-2026-11-03T131005.png
security:
- kind: domain-security
  name: Downpayments Domain Security
  slug: downpayments-domain-security
  summary_line: TLSv1.3 · DMARC
slug: downpayments
tags:
- Fintech
- Real Estate
- Home Equity
- Mortgage
- Investment
website: https://downpayments.com/
---
