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
- description: Clutch delivers daily origination datasets to credit union customers over either SFTP or a File Transfer API. The public knowledge base documents the datasets (lending, account opening, funding, NACHA
  name: Clutch Data Exports File Transfer API
  slug: clutch-data-exports-file-transfer-api
artifact_total: 9
common:
- group: company
  title: ''
  type: Website
  url: https://withclutch.com/
- group: docs
  title: ''
  type: Documentation
  url: https://support.withclutch.com/support/solutions
- group: operate
  title: ''
  type: Support
  url: https://support.withclutch.com/support/home
- group: company
  title: ''
  type: Blog
  url: https://withclutch.com/resources/blog/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/withclutch
- group: commercial
  title: ''
  type: TermsOfService
  url: https://withclutch.com/terms-of-service/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://withclutch.com/privacy-policy/
- group: auth
  title: ''
  type: Security
  url: https://withclutch.com/security/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.withclutch.com/
- group: auth
  title: ''
  type: Compliance
  url: https://trust.withclutch.com/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/withclutch/
- group: other
  title: ''
  type: SecondaryMarket
  url: https://forgeglobal.com/withclutch_stock/
- group: agent
  href: https://artifacts.apis.io/withclutch/llms/withclutch-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/withclutch-llms.txt
- group: auth
  href: https://artifacts.apis.io/withclutch/security/withclutch-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/withclutch-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/withclutch/security/withclutch-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/withclutch-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/withclutch/security/withclutch-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/withclutch-trust-center.yml
- group: design
  href: https://artifacts.apis.io/withclutch/lifecycle/withclutch-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/withclutch-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/withclutch/conformance/withclutch-conformance.yml
  title: ''
  type: Conformance
  url: conformance/withclutch-conformance.yml
- group: design
  href: https://artifacts.apis.io/withclutch/data-model/withclutch-data-exports.yml
  title: ''
  type: DataModel
  url: data-model/withclutch-data-exports.yml
- group: commercial
  href: https://artifacts.apis.io/withclutch/terms/withclutch-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/withclutch-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/withclutch/privacy/withclutch-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/withclutch-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/withclutch/compliance/withclutch-compliance.yml
  title: ''
  type: Attestations
  url: compliance/withclutch-compliance.yml
- group: other
  href: https://artifacts.apis.io/withclutch/eligibility/withclutch-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/withclutch-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/withclutch/ai-preferences/withclutch-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/withclutch-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/withclutch/data-license/withclutch-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/withclutch-data-license.yml
coverage:
  checked: '2026-08-05'
  detail: Clutch's public knowledge base documents a File Transfer API and publishes full field dictionaries for its five daily data exports, but the File Transfer API reference article itself 302s to the Freshdesk customer login (error=login_required), so no base URL, authentication scheme, endpoint list or machine-readable spec is publicly readable.
  evidence:
  - status: 302
    url: https://support.withclutch.com/support/solutions/articles/153000248800
  - status: 200
    url: https://support.withclutch.com/support/solutions/articles/153000254486-data-exports-api-vs-sftp-delivery
  - status: 404
    url: https://api.clutch.partners/openapi.json
  - status: 404
    url: https://withclutch.com/openapi.json
  reason: customer-only-docs
  state: gated
created: '2026-08-05'
description: Clutch (withclutch.com) is a US fintech that builds digital origination and lending automation software exclusively for credit unions. The platform spans consumer loan origination, deposit and business account opening, an omnichannel banker workstation (Fulfillment), an automated decisioning engine (Fastlane), targeted remarketing, data insights, and AI assistants — HAL for lending and Emma for collections — packaged as the Clutch Lending Automation System (LAS). Clutch integrates with credit union cores, loan origination systems such as MeridianLink Consumer LOS (LoansPQ), digital banking platforms and decisioning vendors, and reports powering origination for roughly 150 credit unions including six of the ten largest in the United States. Its customer-facing data surface is a File Transfer API and SFTP delivery for daily CSV exports covering lending, account opening, funding, NACHA and HAL conversation datasets; the API reference itself sits behind the customer support login.
image: https://withclutch.com/wp-content/uploads/2025/07/Clutch.svg
json_schemas:
- name: Clutch Account Opening Data Export record
  property_count: 64
  slug: withclutch-account-opening
- name: Clutch Funding Data Export record
  property_count: 12
  slug: withclutch-funding
- name: Clutch HAL Data Export record
  property_count: 10
  slug: withclutch-hal
- name: Clutch Lending Data Export record
  property_count: 59
  slug: withclutch-lending
- name: Clutch NACHA Data Export record
  property_count: 24
  slug: withclutch-nacha
layout: provider
modified: '2026-08-05'
name: Clutch
nav: Providers
network: true
overview: 'Clutch is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Credit Union, Lending, Loan Origination, and Account Opening.


  Clutch''s developer surface includes documentation, support, engineering blog, and 22 more developer resources.'
random_paper: 7
score:
  band: emerging
  composite: 24.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.1
      facet: regulatory
      mean: 20.4
      score: 19.7
      weight: 0.15
    base: 24.4
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 24.3
  coverage:
    artifact_dirs: 19
    catalog_earned: 33.5
    catalog_earned_first_party: 0.0
    catalog_gap: 81.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 18.2
    contract_quality: 2.4
    developer_ergonomics: 16.3
    discoverability: 64.3
    operational_transparency: 26.2
  previous_composite: 24.3
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: US
      standard: ccpa
    - jurisdiction: US
      standard: glba
    jurisdictions_satisfied: 1
    matched_via: tags
    regime: Banking & Open Finance
    regime_id: banking_open_finance
    score: 19.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/withclutch/withclutch-2026-09-02T170851.png
security:
- kind: domain-security
  name: Clutch Domain Security
  slug: withclutch-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Clutch Vulnerability Disclosure
  slug: withclutch-vulnerability-disclosure
  summary_line: Hackerone · contact published
- kind: trust-center
  name: Clutch Trust Center
  slug: withclutch-trust-center
  summary_line: SOC 2 Type 2
slug: withclutch
tags:
- Company
- Credit Union
- Lending
- Loan Origination
- Account Opening
- Financial Services
- Fintech
- Banking
- Data Export
website: https://withclutch.com/
---
