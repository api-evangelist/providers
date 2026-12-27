---
access_model:
  confidence: low
  gated: none
  gated_source:
  - onboarding
  label: Self-serve signup
  onboarding: self-serve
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
  score: 2.5
  scored_at: '2026-12-26'
api_count: 7
apis:
- description: Manage accounting periods (open/close, list periods) in BlackLine.
  name: BlackLine Period API
  slug: blackline-period-api
- description: Create, read, and manage BlackLine user accounts.
  name: BlackLine User Management API
  slug: blackline-user-management-api
- description: Manage BlackLine teams and team membership.
  name: BlackLine Team Management API
  slug: blackline-team-management-api
- description: Retrieve reporting data from the BlackLine platform.
  name: BlackLine Reporting API
  slug: blackline-reporting-api
- description: Manage reconciliation items and supporting documents programmatically.
  name: BlackLine Account Reconciliation API
  slug: blackline-account-reconciliation-api
- description: Create and manage journal entries programmatically.
  name: BlackLine Journal Entry API
  slug: blackline-journal-entry-api
- description: Push transactions into BlackLine for automated matching.
  name: BlackLine Transaction Matching API
  slug: blackline-transaction-matching-api
artifact_total: 10
common:
- group: company
  title: ''
  type: Website
  url: https://www.blackline.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.blackline.com/
- group: docs
  title: ''
  type: Documentation
  url: https://developer.blackline.com/apis
- group: docs
  title: ''
  type: APIReference
  url: https://developer.blackline.com/apis
- group: auth
  href: https://artifacts.apis.io/blackline/authentication/blackline-authentication.yml
  title: ''
  type: Authentication
  url: authentication/blackline-authentication.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://trust.blackline.com/
- group: design
  href: https://artifacts.apis.io/blackline/lifecycle/blackline-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/blackline-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/blackline/conformance/blackline-conformance.yml
  title: ''
  type: Conformance
  url: conformance/blackline-conformance.yml
- group: auth
  title: ''
  type: Compliance
  url: https://www.blackline.com/why-blackline/security/
- group: auth
  href: https://artifacts.apis.io/blackline/security/blackline-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/blackline-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/blackline/security/blackline-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/blackline-domain-security.yml
- group: company
  title: ''
  type: Blog
  url: https://www.blackline.com/blog/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.blackline.com/legal/privacy-policy/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.blackline.com/legal/
- group: other
  href: https://artifacts.apis.io/blackline/privacy/blackline-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/blackline-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/blackline/compliance/blackline-compliance.yml
  title: ''
  type: Attestations
  url: compliance/blackline-compliance.yml
created: '2026-07-17'
description: 'BlackLine is a cloud-based financial operations (FinOps) and accounting automation platform that helps finance and accounting teams automate the financial close, account reconciliation, journal entry, transaction matching, intercompany, consolidation integrity, and reporting processes. BlackLine exposes a suite of RESTful APIs on its developer portal so customers and partners can integrate the platform with ERP systems, banking platforms, payroll, and reporting tools — covering period management, user and team management, account reconciliation, journals, task management, transaction matching, and reporting. APIs authenticate with OAuth 2.0 client credentials. BlackLine (NASDAQ: BL) is a public company surfaced in the API Evangelist network as a portfolio company of ICONIQ Capital.'
image: https://a.storyblok.com/f/213807/1200x630/d2bcfbe58d/blackline-future-ready-financial-operations.jpg
layout: provider
modified: '2026-07-18'
name: BlackLine
nav: Providers
network: true
overview: 'BlackLine is listed with 7 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Fintech, FinOps, Accounting, and Financial Close.


  BlackLine''s developer surface includes documentation, API reference, authentication, engineering blog, and 12 more developer resources.'
random_paper: 13
score:
  band: emerging
  composite: 23.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.58
      facet: regulatory
      mean: 15.1
      score: 25.6
      weight: 0.15
    base: 22.36
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 23.94
  coverage:
    artifact_dirs: 10
    catalog_earned: 40.0
    catalog_earned_first_party: 0.0
    catalog_gap: 75.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 38.3
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 14.0
    discoverability: 78.6
    operational_transparency: 14.3
  previous_composite: 23.9
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 25.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/blackline/blackline-2026-07-25T203251.png
security:
- kind: authentication
  name: BlackLine Authentication
  slug: blackline-authentication
  summary_line: oauth2 · 1 scheme
- kind: domain-security
  name: BlackLine Domain Security
  slug: blackline-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: BlackLine Trust Center
  slug: blackline-trust-center
  summary_line: SOC 1 Type 2, SOC 2 Type 2, SOC 3, ISO/IEC 27001, ISO/IEC 27017, ISO/IEC 27018, ISO/IEC 27701, ISO/IEC 42001
slug: blackline
tags:
- Company
- Fintech
- FinOps
- Accounting
- Financial Close
- Reconciliation
- Accounting Automation
- ERP Integration
- Enterprise Software
website: https://www.blackline.com/
---
