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
- group: auth
  href: https://artifacts.apis.io/wiselayer/security/wiselayer-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/wiselayer-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.wiselayer.com
- group: company
  title: ''
  type: Blog
  url: https://www.wiselayer.com/blog
- group: auth
  title: ''
  type: TrustCenter
  url: https://www.wiselayer.com/trust-security
- group: auth
  title: ''
  type: Compliance
  url: https://www.wiselayer.com/trust-security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.wiselayer.com/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.wiselayer.com/terms-and-conditions-for-customers
- group: start
  title: ''
  type: Login
  url: https://app.wiselayer.com
- group: commercial
  href: https://artifacts.apis.io/wiselayer/terms/wiselayer-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/wiselayer-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/wiselayer/privacy/wiselayer-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/wiselayer-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/wiselayer/compliance/wiselayer-compliance.yml
  title: ''
  type: Attestations
  url: compliance/wiselayer-compliance.yml
- group: other
  href: https://artifacts.apis.io/wiselayer/eligibility/wiselayer-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/wiselayer-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/wiselayer/data-license/wiselayer-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/wiselayer-data-license.yml
created: '2026-07-17'
description: 'WiseLayer is an AI-powered accounting automation platform that provides named "digital workers" (AI agents) for finance and accounting teams, automating tasks such as accruals, vendor communications, payroll accounting, bank reconciliations, depreciation and amortization, lease accounting, and prepaid expenses. The platform emphasizes transparent, explainable AI ("AI that shows its work") with natural-language interaction, automated email digests, and 300+ integrations into ERPs, billing, procure-to-pay, and HRIS systems. WiseLayer was acquired by BlackLine (NASDAQ: BL) and its product is now offered as Verity Accruals by BlackLine. WiseLayer was surfaced as a portfolio company of Canaan Partners. The company operates a SaaS application at app.wiselayer.com and does not publish a public developer API, SDK, or developer portal.'
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/wiselayer.png
layout: provider
modified: '2026-07-21'
name: Wiselayer
nav: Providers
network: true
overview: 'Wiselayer is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Accounting, Finance, and Automation.


  Wiselayer''s developer surface includes engineering blog and 12 more developer resources.'
random_paper: 21
score:
  band: emerging
  composite: 16.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.12
      facet: regulatory
      mean: 15.1
      score: 14.3
      weight: 0.15
    base: 16.76
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 16.64
  coverage:
    artifact_dirs: 10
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
    developer_ergonomics: 2.3
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 16.6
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
screenshot: https://apis.io/screenshots/wiselayer/wiselayer-2026-09-02T170824.png
security:
- kind: domain-security
  name: Wiselayer Domain Security
  slug: wiselayer-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Wiselayer Trust Center
  slug: wiselayer-trust-center
  summary_line: SOC 1, SOC 2
slug: wiselayer
tags:
- Company
- Artificial Intelligence
- Accounting
- Finance
- Automation
- Agents
- Accruals
- Accounting Automation
- Fintech
website: https://www.wiselayer.com
---
