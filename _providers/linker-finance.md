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
  url: https://linkerfinance.com/
- group: company
  title: ''
  type: Blog
  url: https://www.linkerfinance.com/blog
- group: company
  title: ''
  type: News
  url: https://www.linkerfinance.com/news
- group: company
  title: ''
  type: About
  url: https://www.linkerfinance.com/about-us
- group: operate
  title: ''
  type: Support
  url: https://www.linkerfinance.com/contact
- group: company
  title: ''
  type: Careers
  url: https://www.linkerfinance.com/careers
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.linkerfinance.com/legal/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.linkerfinance.com/legal/privacy-policy
- group: auth
  href: https://artifacts.apis.io/linker-finance/security/linker-finance-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/linker-finance-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/linker-finance/conformance/linker-finance-conformance.yml
  title: ''
  type: Compliance
  url: conformance/linker-finance-conformance.yml
- group: design
  href: https://artifacts.apis.io/linker-finance/conformance/linker-finance-conformance.yml
  title: ''
  type: Conformance
  url: conformance/linker-finance-conformance.yml
- group: design
  href: https://artifacts.apis.io/linker-finance/lifecycle/linker-finance-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/linker-finance-lifecycle.yml
- group: auth
  href: https://artifacts.apis.io/linker-finance/security/linker-finance-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/linker-finance-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/linker-finance/llms/linker-finance-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/linker-finance-llms.txt
- group: commercial
  href: https://artifacts.apis.io/linker-finance/terms/linker-finance-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/linker-finance-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/linker-finance/privacy/linker-finance-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/linker-finance-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/linker-finance/eligibility/linker-finance-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/linker-finance-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/linker-finance/ai-preferences/linker-finance-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/linker-finance-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/linker-finance/data-license/linker-finance-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/linker-finance-data-license.yml
created: '2026-07-17'
description: Linker Finance Inc is a US financial technology company providing a digital banking and CRM platform for community and regional retail and commercial banks. Its platform covers digital account opening with embedded KYC and fraud checks, business and commercial onboarding with KYB, AML and beneficial-owner KYC, retail digital banking, and commercial banking features including positive pay, treasury management, remote deposit capture, team management and payment approvals. The platform runs on AWS, ships as responsive web plus native iOS and Android apps published under the bank's own app store accounts, and integrates with bank core systems directly or through integration partners. Linker Finance is a certified PREMIUM partner on the Fiserv AppMarket. Backed by Techstars and Alloy Labs, the company raised a $5M seed round. It publishes no public developer portal or API; its "API Connectivity" is a partner- and customer-scoped integration capability rather than an open API program.
image: https://cdn.prod.website-files.com/680eb381b07bfb98dfc0b117/680f700da2ba1b628b7a4fd2_linker-finance-open-graph.jpg
layout: provider
modified: '2026-07-19'
name: Linker Finance
nav: Providers
network: true
overview: 'Linker Finance is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Financial Services, Banking, Digital Banking, and Community Banking.


  Linker Finance''s developer surface includes engineering blog, product news, support, and 16 more developer resources.'
random_paper: 14
score:
  band: emerging
  composite: 17.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.63
      facet: regulatory
      mean: 20.4
      score: 16.2
      weight: 0.15
    base: 18.23
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 17.6
  coverage:
    artifact_dirs: 15
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 44.7
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 57.1
    operational_transparency: 0.0
  previous_composite: 17.6
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Banking & Open Finance
    regime_id: banking_open_finance
    score: 16.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/linker-finance/linker-finance-2026-07-25T225253.png
security:
- kind: domain-security
  name: Linker Finance Domain Security
  slug: linker-finance-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Linker Finance Trust Center
  slug: linker-finance-trust-center
  summary_line: SOC 2 Type II, PCI
slug: linker-finance
tags:
- Company
- Financial Services
- Banking
- Digital Banking
- Community Banking
- Commercial Banking
- Account Opening
- Onboarding
- KYC
- KYB
- AML
- Fraud Prevention
- Treasury Management
- CRM
- Fintech
- Software-as-a-Service
website: https://linkerfinance.com/
---
