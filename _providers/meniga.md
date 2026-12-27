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
  trial: false
  try_now: false
agent_readiness:
  band: human-only
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: signal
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
  score: 3.5
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: company
  title: ''
  type: Website
  url: https://www.meniga.com
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.meniga.cloud
- group: docs
  title: ''
  type: Documentation
  url: https://meniga.github.io/mobile-sdk-ios/
- group: start
  title: ''
  type: GettingStarted
  url: https://meniga.github.io/mobile-sdk-ios/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/meniga
- group: company
  title: ''
  type: Blog
  url: https://www.meniga.com/resources/blog/
- group: operate
  title: ''
  type: Support
  url: https://www.meniga.com/contact/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.meniga.com/privacy-policy/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.meniga.com/terms-and-conditions/
- group: build
  href: https://artifacts.apis.io/meniga/packages/meniga-packages.yml
  title: ''
  type: Packages
  url: packages/meniga-packages.yml
- group: build
  href: https://artifacts.apis.io/meniga/packages/meniga-packages.yml
  title: ''
  type: SDKs
  url: packages/meniga-packages.yml
- group: auth
  href: https://artifacts.apis.io/meniga/authentication/meniga-authentication.yml
  title: ''
  type: Authentication
  url: authentication/meniga-authentication.yml
- group: auth
  href: https://artifacts.apis.io/meniga/security/meniga-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/meniga-domain-security.yml
- group: design
  href: https://artifacts.apis.io/meniga/conformance/meniga-conformance.yml
  title: ''
  type: Conformance
  url: conformance/meniga-conformance.yml
- group: agent
  href: https://artifacts.apis.io/meniga/llms/meniga-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/meniga-llms.txt
- group: commercial
  href: https://artifacts.apis.io/meniga/terms/meniga-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/meniga-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/meniga/privacy/meniga-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/meniga-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/meniga/eligibility/meniga-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/meniga-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/meniga/ai-preferences/meniga-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/meniga-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/meniga/data-license/meniga-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/meniga-data-license.yml
created: '2026-07-17'
description: Meniga is a global leader in digital banking and personal finance management (PFM) solutions, serving over 100 million banking customers across 30 countries through partnerships with major financial institutions. Meniga provides RESTful APIs and mobile SDKs on top of its software products so banks can enrich transaction data, deliver personalized finance management, cashflow forecasting, smart savings, sustainability/carbon insights, and agentic banking experiences inside their own digital channels. The platform is delivered as a white-label, tenant-hosted API (each bank points client SDKs at their own Meniga API URL), secured with OAuth 2.0 and OpenID Connect via Meniga's IdentityServer stack, with official first-party iOS and Android SDKs published to CocoaPods and Maven Central. This profile was enriched from Meniga's public developer surface (developer portal, GitHub organization, and published SDKs).
image: https://www.meniga.com/wp-content/uploads/meniga-logo.png
layout: provider
modified: '2026-07-20'
name: Meniga
nav: Providers
network: true
overview: 'Meniga is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Fintech, Digital Banking, Personal Finance Management, and Open Banking.


  Meniga''s developer surface includes documentation, getting-started guide, engineering blog, support, authentication, and 15 more developer resources.'
random_paper: 25
score:
  band: emerging
  composite: 23.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.64
      facet: regulatory
      mean: 20.4
      score: 16.1
      weight: 0.15
    base: 24.03
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 23.38
  coverage:
    artifact_dirs: 16
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 31.9
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 46.5
    discoverability: 55.4
    operational_transparency: 4.8
  previous_composite: 23.4
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Banking & Open Finance
    regime_id: banking_open_finance
    score: 16.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/meniga/meniga-2026-08-07T172522.png
security:
- kind: authentication
  name: Meniga Authentication
  slug: meniga-authentication
  summary_line: oauth2/openIdConnect · 2 schemes
- kind: domain-security
  name: Meniga Domain Security
  slug: meniga-domain-security
  summary_line: TLSv1.3 · DMARC
slug: meniga
tags:
- Company
- Fintech
- Digital Banking
- Personal Finance Management
- Open Banking
- Transaction Enrichment
- Financial Services
- Banking
- SDK
- Data Enrichment
website: https://www.meniga.com
---
