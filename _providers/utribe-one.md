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
    well_known_catalog: false
  schema_version: '0.2'
  score: 0.7
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: other
  href: https://artifacts.apis.io/utribe-one/hosts/utribe-one-hosts.yml
  title: ''
  type: Hosts
  url: hosts/utribe-one-hosts.yml
- group: other
  href: https://artifacts.apis.io/utribe-one/vendors/utribe-one-vendors.yml
  title: ''
  type: Vendors
  url: vendors/utribe-one-vendors.yml
- group: auth
  title: ''
  type: TrustCenter
  url: https://utribe.one/trust/security
- group: auth
  href: https://artifacts.apis.io/utribe-one/security/utribe-one-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/utribe-one-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://utribe.one
- group: docs
  title: ''
  type: Documentation
  url: https://utribe.one/company/about-us
- group: commercial
  title: ''
  type: Pricing
  url: https://utribe.one/solutions/for-individuals
- group: operate
  title: ''
  type: Support
  url: https://utribe.one/company/contact
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://utribe.one/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://utribe.one/terms-and-conditions
- group: commercial
  href: https://artifacts.apis.io/utribe-one/terms/utribe-one-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/utribe-one-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/utribe-one/privacy/utribe-one-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/utribe-one-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/utribe-one/eligibility/utribe-one-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/utribe-one-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/utribe-one/data-license/utribe-one-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/utribe-one-data-license.yml
coverage:
  checked: '2026-10-25'
  detail: No OpenAPI, AsyncAPI, GraphQL, or other machine‑readable contract was found on the provider's API host.
  evidence:
  - status: 0
    url: https://api.utribe.one/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-10-25'
description: Ubuntu Tribe (UTribe) is a fintech platform offering gold‑backed digital tokens called $GIFT. It provides a simple way for individuals and businesses to buy, hold, and transfer tokenized gold, combining the stability of physical gold with the speed of digital payments. The service includes a web portal, mobile apps, and APIs for account management, transactions, and compliance reporting, targeting users seeking a low‑risk alternative to cryptocurrencies.
image: https://framerusercontent.com/images/xfGCWFnYXcSsm9mhNxlflrN8.png
layout: provider
modified: '2026-10-25'
name: Ubuntu
nav: Providers
network: true
overview: 'Ubuntu is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Fintech, Gold-Backed Tokens, Digital Payments, and Cryptocurrency Alternative.


  Ubuntu''s developer surface includes documentation, pricing, support, and 11 more developer resources.'
random_paper: 18
score:
  band: emerging
  composite: 15.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.81
      facet: regulatory
      mean: 19.5
      score: 14.1
      weight: 0.15
    base: 16.56
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 15.75
  coverage:
    artifact_dirs: 12
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 44.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 14.0
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 15.8
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 14.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/utribe-one/utribe-one-2026-11-03T145554.png
security:
- kind: domain-security
  name: Ubuntu Domain Security
  slug: utribe-one-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: utribe-one
tags:
- Company
- Fintech
- Gold-Backed Tokens
- Digital Payments
- Cryptocurrency Alternative
website: https://utribe.one
---
