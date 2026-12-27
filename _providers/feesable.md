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
  url: https://feesable.ai
- group: company
  title: ''
  type: About
  url: https://feesable.ai/pages/about.html
- group: operate
  title: ''
  type: Support
  url: https://feesable.ai/pages/contact.html
- group: commercial
  title: ''
  type: TermsOfService
  url: https://feesable.ai/pages/terms.html
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://feesable.ai/pages/privacy.html
- group: auth
  title: ''
  type: TrustCenter
  url: https://feesable.ai/pages/trust.html
- group: auth
  href: https://artifacts.apis.io/feesable/security/feesable-trust-center.yml
  title: Feesable Trust Center profile
  type: TrustCenter
  url: security/feesable-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/feesable/security/feesable-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/feesable-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/feesable/terms/feesable-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/feesable-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/feesable/privacy/feesable-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/feesable-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/feesable/eligibility/feesable-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/feesable-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/feesable/ai-preferences/feesable-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/feesable-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/feesable/data-license/feesable-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/feesable-data-license.yml
created: '2026-07-17'
description: Feesable is a fintech infrastructure company providing embedded finance and debt capital management (treasury) tooling that connects platforms, lenders, and capital markets. Its Embedded Finance product delivers white-labeled loan origination infrastructure — KYC/KYB verification, credit decisioning, dynamic pricing, fraud detection, and servicing/collections — exposed through APIs, SDKs, and embeddable widgets so SaaS platforms, marketplaces, and B2B lenders can launch embedded lending without building fintech from scratch. Its Debt Capital Management (DCM Engine) product provides institutional-grade treasury management — credit facility modeling, covenant monitoring, borrowing-base calculations, and automated lender/regulatory reporting connected to live portfolio data. Feesable targets GCC markets with Shariah-compliant options and is a portfolio company of 500 Global. The developer surface (APIs, SDKs, sandbox keys, documentation) is partner-gated behind a partnership onboarding
  process rather than publicly self-serve.
image: https://feesable.ai/og-image.jpg
layout: provider
modified: '2026-07-19'
name: Feesable
nav: Providers
network: true
overview: 'Feesable is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Embedded Finance, Fintech, Lending, and Loan Origination.


  Feesable''s developer surface includes support and 12 more developer resources.'
random_paper: 23
score:
  band: emerging
  composite: 13.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.12
      facet: regulatory
      mean: 15.1
      score: 14.3
      weight: 0.15
    base: 13.42
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.3
  coverage:
    artifact_dirs: 10
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 38.3
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 4.7
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 13.3
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 14.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/feesable/feesable-2026-07-25T214322.png
security:
- kind: domain-security
  name: Feesable Domain Security
  slug: feesable-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Feesable Trust Center
  slug: feesable-trust-center
  summary_line: trust center published
slug: feesable
tags:
- Company
- Embedded Finance
- Fintech
- Lending
- Loan Origination
- Debt Capital Management
- Treasury Management
- Credit Decisioning
- KYC
- Payments Infrastructure
website: https://feesable.ai
---
