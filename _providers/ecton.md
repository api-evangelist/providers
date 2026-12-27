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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 4.6
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: auth
  href: https://artifacts.apis.io/ecton/security/ecton-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ecton-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.ecton.io
- group: company
  title: ''
  type: About
  url: https://www.ecton.io/about-us
- group: company
  title: ''
  type: Blog
  url: https://www.ecton.io/blog
- group: start
  title: ''
  type: SignUp
  url: https://www.ecton.io/patient-sign-up-login
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.ecton.io/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.ecton.io/terms-of-use
- group: operate
  title: Monthly release notes
  type: ChangeLog
  url: https://guttural-scribe-930.notion.site/Monthly-release-notes-1985a709258f80fa921beccd12ca4dce
- group: auth
  title: ''
  type: VulnerabilityDisclosure
  url: https://www.ecton.io/vulnerability-disclosure
- group: auth
  title: ''
  type: Security
  url: https://www.ecton.io/vulnerability-disclosure
- group: auth
  title: HIPAA compliance
  type: Compliance
  url: https://www.ecton.io/privacy-policy
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/ecton-io
- group: commercial
  href: https://artifacts.apis.io/ecton/terms/ecton-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/ecton-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/ecton/privacy/ecton-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/ecton-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/ecton/eligibility/ecton-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/ecton-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/ecton/ai-preferences/ecton-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/ecton-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/ecton/data-license/ecton-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/ecton-data-license.yml
created: '2026-07-17'
description: Ecton, Inc. is an AI-powered patient payments platform focused on reducing the financial stress and financial toxicity that surround healthcare costs. Its flagship product, Toni, is an AI financial counselor that gives patients personalized guidance on medical bills, insurance, and payment options, paired with a Health Savings and Spending Wallet for managing and paying healthcare expenses. Ecton helps healthcare providers strengthen patient relationships, improve treatment adherence, and increase revenue collection. The company is HIPAA-aligned and backed by General Catalyst. Ecton does not currently publish a public developer API or documentation surface; this profile captures its identity and public security posture.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/ecton.png
layout: provider
modified: '2026-07-19'
name: Ecton
nav: Providers
network: true
overview: 'Ecton is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Healthcare, Patient Payments, Payments, and Fintech.


  Ecton''s developer surface includes engineering blog, signup flow, changelog, and 14 more developer resources.'
random_paper: 17
score:
  band: emerging
  composite: 22.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.2
      facet: regulatory
      mean: 12.1
      score: 20.1
      weight: 0.15
    base: 21.06
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 22.26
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
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 55.4
    operational_transparency: 23.8
  previous_composite: 22.3
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: US
      standard: hipaa
    jurisdictions_satisfied: 1
    matched_via: tags
    regime: Health
    regime_id: health
    score: 20.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/ecton/ecton-2026-07-25T212815.png
security:
- kind: domain-security
  name: Ecton Domain Security
  slug: ecton-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Ecton Vulnerability Disclosure
  slug: ecton-vulnerability-disclosure
  summary_line: Hackerone · contact published
slug: ecton
tags:
- Company
- Healthcare
- Patient Payments
- Payments
- Fintech
- Financial Wellness
- Health Savings
- Revenue Cycle Management
- Artificial Intelligence
website: https://www.ecton.io
---
