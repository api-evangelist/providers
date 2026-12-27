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
artifact_total: 1
common:
- group: auth
  href: https://artifacts.apis.io/themis/security/themis-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/themis-domain-security.yml
- group: design
  href: https://artifacts.apis.io/themis/conformance/themis-conformance.yml
  title: ''
  type: Conformance
  url: conformance/themis-conformance.yml
- group: auth
  title: ''
  type: Compliance
  url: https://themis.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://themis.com/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://themis.com/privacy-policy
- group: start
  title: ''
  type: Login
  url: https://portal.askthemis.com/login
- group: operate
  title: ''
  type: Support
  url: https://themis.com/contact
- group: company
  title: ''
  type: Website
  url: https://themis.com
- group: commercial
  href: https://artifacts.apis.io/themis/terms/themis-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/themis-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/themis/privacy/themis-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/themis-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/themis/eligibility/themis-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/themis-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/themis/ai-preferences/themis-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/themis-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/themis/data-license/themis-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/themis-data-license.yml
created: '2026-07-17'
description: Themis (askthemis.com) is a governance, risk, and compliance (GRC) SaaS platform positioned as a "compliance collaboration" tool that streamlines partnerships between companies and their vendors, banks, credit unions, and fintechs by accelerating onboarding, due diligence, and risk assessments. The platform bundles modules for policies, procedures, documents, vendor and risk management, risk register, control mapping, issue and change management, complaints, QA testing, training, audit, key risk indicators (KRI), FINRA 4530, and conflicts of interest. Themis serves banking, payments, lending, crypto/DeFi, exchanges, BaaS, and credit-card sectors, and is used through a hosted web application at portal.askthemis.com. As of this enrichment pass it exposes no public or developer API surface. Themis is a portfolio company of Felicis.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/themis.png
layout: provider
modified: '2026-07-21'
name: Themis
nav: Providers
network: true
overview: 'Themis is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Compliance, Governance Risk Compliance, Risk Management, and Vendor Management.


  Themis'' developer surface includes support and 12 more developer resources.'
random_paper: 10
score:
  band: emerging
  composite: 17.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.63
      facet: regulatory
      mean: 20.4
      score: 16.2
      weight: 0.15
    base: 17.72
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 17.09
  coverage:
    artifact_dirs: 10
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
    developer_ergonomics: 4.7
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 17.1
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
screenshot: https://apis.io/screenshots/themis/themis-2026-09-02T163512.png
security:
- kind: domain-security
  name: Themis Domain Security
  slug: themis-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: themis
tags:
- Company
- Compliance
- Governance Risk Compliance
- Risk Management
- Vendor Management
- Audit
- Fintech
- Banking
- RegTech
website: https://themis.com
---
