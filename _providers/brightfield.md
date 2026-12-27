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
  url: https://www.brightfield.com/
- group: company
  title: ''
  type: About
  url: https://www.brightfield.com/about
- group: start
  title: ''
  type: Login
  url: https://ui.talentdataexchange.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.brightfield.com/terms-and-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.brightfield.com/privacy-policy
- group: auth
  title: ''
  type: TrustCenter
  url: https://trust.brightfield.com/
- group: auth
  href: https://artifacts.apis.io/brightfield/security/brightfield-trust-center.yml
  title: Trust center artifact
  type: TrustCenter
  url: security/brightfield-trust-center.yml
- group: auth
  title: ''
  type: Compliance
  url: https://trust.brightfield.com/
- group: auth
  href: https://artifacts.apis.io/brightfield/conformance/brightfield-conformance.yml
  title: Conformance artifact
  type: Compliance
  url: conformance/brightfield-conformance.yml
- group: auth
  href: https://artifacts.apis.io/brightfield/security/brightfield-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/brightfield-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/brightfield/terms/brightfield-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/brightfield-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/brightfield/privacy/brightfield-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/brightfield-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/brightfield/eligibility/brightfield-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/brightfield-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/brightfield/data-license/brightfield-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/brightfield-data-license.yml
created: '2026-07-17'
description: Brightfield is an extended-workforce intelligence company whose TDX (Talent Data Exchange) and TDX AI platform give enterprises data, automation, and precision over contingent-labor and statement-of-work (SOW) spending across 100+ countries. Products include Rate Intelligence, Rate Card Manager, SOW Rate Insights, SOW Quality and Risk Analytics, Supplier Scorecard, and an ROI Dashboard, built on transaction-level data from 700+ companies and $500B+ of global spend. Founded and led by CEO Jason Ezratty and headquartered in Washington, DC, Brightfield is backed by Sapphire Ventures. The product is delivered as a login-gated SaaS application; no public developer API or documentation surface is published at this time.
image: https://cdn.prod.website-files.com/69c3257a5ec00f8bd9167e87/69e6044e9feb22c7fa59f4cd_Webclip.svg
layout: provider
modified: '2026-07-18'
name: Brightfield
nav: Providers
network: true
overview: Brightfield is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Human Resources, Workforce Intelligence, Contingent Workforce, and Procurement.
random_paper: 36
score:
  band: emerging
  composite: 17.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.51
      facet: regulatory
      mean: 18.8
      score: 15.4
      weight: 0.15
    base: 17.64
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 17.13
  coverage:
    artifact_dirs: 8
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 53.2
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 48.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 17.1
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    - jurisdiction: US
      standard: ccpa
    jurisdictions_satisfied: 2
    matched_via: weak_tags
    regime: Employment & Payroll
    regime_id: employment_payroll
    score: 15.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/brightfield/brightfield-2026-07-25T204054.png
security:
- kind: domain-security
  name: Brightfield Domain Security
  slug: brightfield-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Brightfield Trust Center
  slug: brightfield-trust-center
  summary_line: SOC 2 Type 2, SOC for Cybersecurity, ISO/IEC 27001, GDPR, CCPA, NIST AI RMF
slug: brightfield
tags:
- Company
- Human Resources
- Workforce Intelligence
- Contingent Workforce
- Procurement
- Analytics
- Statement of Work
website: https://www.brightfield.com/
---
