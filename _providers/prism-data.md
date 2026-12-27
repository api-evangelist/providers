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
  score: 1.1
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: company
  title: ''
  type: Website
  url: https://prismdata.com
- group: docs
  title: ''
  type: Documentation
  url: https://docs.prismdata.com/docs
- group: company
  title: ''
  type: Blog
  url: https://prismdata.com/blog/
- group: operate
  title: ''
  type: Support
  url: https://prismdata.com/contact-sales/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://prismdata.com/terms-of-use/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://prismdata.com/privacy-policy/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.prismdata.com
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/prism-data
- group: auth
  href: https://artifacts.apis.io/prism-data/security/prism-data-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/prism-data-trust-center.yml
- group: auth
  title: ''
  type: Compliance
  url: https://www.prismdata.com/security/
- group: auth
  title: ''
  type: Security
  url: https://www.prismdata.com/security/
- group: auth
  href: https://artifacts.apis.io/prism-data/security/prism-data-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/prism-data-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/prism-data/terms/prism-data-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/prism-data-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/prism-data/privacy/prism-data-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/prism-data-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/prism-data/compliance/prism-data-compliance.yml
  title: ''
  type: Attestations
  url: compliance/prism-data-compliance.yml
- group: other
  href: https://artifacts.apis.io/prism-data/eligibility/prism-data-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/prism-data-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/prism-data/ai-preferences/prism-data-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/prism-data-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/prism-data/data-license/prism-data-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/prism-data-data-license.yml
created: '2026-07-17'
description: Prism Data is a cash flow underwriting infrastructure and analytics platform that helps lenders expand approvals and lower losses by turning raw bank transaction data into decisioning signals. Its products include CashScore (a cash-flow-based credit score), transaction Categories, Income verification, and Insights, delivered through an API and the Pulse dashboard for credit underwriting across the United States and Canada. Developer API documentation is published at docs.prismdata.com behind a developer login.
image: https://prismdata.com/assets/images/og/default.jpg
layout: provider
modified: '2026-07-20'
name: Prism Data
nav: Providers
network: true
overview: 'Prism Data is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Financial Services, Fintech, Cash Flow Underwriting, and Credit.


  Prism Data''s developer surface includes documentation, engineering blog, support, and 15 more developer resources.'
random_paper: 10
score:
  band: emerging
  composite: 18.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.64
      facet: regulatory
      mean: 20.4
      score: 16.1
      weight: 0.15
    base: 18.78
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 18.14
  coverage:
    artifact_dirs: 11
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 48.9
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 48.2
    operational_transparency: 21.4
  previous_composite: 18.1
  provenance: null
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
screenshot: https://apis.io/screenshots/prism-data/prism-data-2026-09-02T152040.png
security:
- kind: domain-security
  name: Prism Data Domain Security
  slug: prism-data-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: trust-center
  name: Prism Data Trust Center
  slug: prism-data-trust-center
  summary_line: SOC 2
slug: prism-data
tags:
- Company
- Financial Services
- Fintech
- Cash Flow Underwriting
- Credit
- Bank Transaction Data
- Lending
- Analytics
- Open Banking
website: https://prismdata.com
---
