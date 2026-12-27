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
- group: agent
  href: https://artifacts.apis.io/passimpay/llms/passimpay-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/passimpay-llms.txt
- group: agent
  href: https://artifacts.apis.io/passimpay/well-known/passimpay-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/passimpay-well-known.yml
- group: other
  href: https://artifacts.apis.io/passimpay/hosts/passimpay-hosts.yml
  title: ''
  type: Hosts
  url: hosts/passimpay-hosts.yml
- group: other
  href: https://artifacts.apis.io/passimpay/vendors/passimpay-vendors.yml
  title: ''
  type: Vendors
  url: vendors/passimpay-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://passimpay.io/en/terms
- group: operate
  title: ''
  type: Support
  url: https://passimpay.io/en/help
- group: auth
  title: ''
  type: Security
  url: https://passimpay.io/en/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://passimpay.io/en/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://passimpay.io/en/pricing
- group: company
  title: ''
  type: Newsroom
  url: https://passimpay.io/en/news
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Passimpay
- group: operate
  title: ''
  type: ChangeLog
  url: https://passimpay.io/en/changelog
- group: start
  title: ''
  type: GettingStarted
  url: https://passimpay.io/en/help/how-can-i-connect-my-business-to-passimpay
- group: start
  title: ''
  type: DeveloperPortal
  url: https://api.passimpay.io<svg
- group: auth
  href: https://artifacts.apis.io/passimpay/security/passimpay-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/passimpay-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://passimpay.io
- group: docs
  title: ''
  type: Documentation
  url: https://passimpay.gitbook.io/passimpay-api
- group: docs
  title: ''
  type: APIReference
  url: https://passimpay.gitbook.io/passimpay-api
- group: commercial
  href: https://artifacts.apis.io/passimpay/terms/passimpay-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/passimpay-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/passimpay/privacy/passimpay-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/passimpay-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/passimpay/eligibility/passimpay-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/passimpay-eligibility.yml
coverage:
  detail: the company publishes developer documentation but serves no machine-readable contract from it
  evidence:
  - status: 200
    url: https://passimpay.io
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-10-20'
description: PassimPay provides a B2B crypto payment gateway enabling businesses to accept cryptocurrency payments across over 74 coins with no hidden fees. It offers instant conversion to EUR, automated AML checks, low‑cost USDT TRC20 fees, and fast withdrawals to cold wallets. Serving more than 530 merchants, it processes over $4 billion monthly, delivering 99.99% uptime and detailed reporting tools for sectors such as retail, real‑estate, advertising, healthcare, and renewable energy.
image: https://passimpay.io/_next/static/media/url_cover2_480.84511b5b.png
layout: provider
modified: '2026-10-20'
name: PassimPay
nav: Providers
network: true
overview: 'PassimPay is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Payments, Cryptocurrency, B2B, and Gateways.


  PassimPay''s developer surface includes support, pricing, changelog, getting-started guide, documentation, API reference, and 15 more developer resources.'
random_paper: 23
score:
  band: emerging
  composite: 23.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.84
      facet: regulatory
      mean: 19.5
      score: 13.9
      weight: 0.15
    base: 24.11
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 23.27
  coverage:
    artifact_dirs: 12
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 36.2
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 37.2
    discoverability: 57.1
    operational_transparency: 28.6
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 23.3
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 13.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/passimpay/passimpay-2026-11-24T120000.png
security:
- kind: domain-security
  name: PassimPay Domain Security
  slug: passimpay-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: passimpay
tags:
- Company
- Payments
- Cryptocurrency
- B2B
- Gateways
website: https://passimpay.io
---
