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
  url: https://figures.hr
- group: start
  title: ''
  type: Login
  url: https://app.figures.hr/sign-in
- group: company
  title: ''
  type: Blog
  url: https://figures.hr/blog
- group: commercial
  title: ''
  type: TermsOfService
  url: https://figures.hr/legal/terms-and-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://figures.hr/legal/website-privacy-policy
- group: auth
  href: https://artifacts.apis.io/figures/security/figures-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/figures-trust-center.yml
- group: auth
  title: ''
  type: Compliance
  url: https://trust.figures.hr/
- group: auth
  href: https://artifacts.apis.io/figures/security/figures-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/figures-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/figures/llms/figures-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/figures-llms.txt
- group: commercial
  href: https://artifacts.apis.io/figures/terms/figures-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/figures-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/figures/privacy/figures-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/figures-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/figures/compliance/figures-compliance.yml
  title: ''
  type: Attestations
  url: compliance/figures-compliance.yml
- group: other
  href: https://artifacts.apis.io/figures/eligibility/figures-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/figures-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/figures/ai-preferences/figures-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/figures-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/figures/data-license/figures-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/figures-data-license.yml
created: '2026-07-17'
description: Figures is a European compensation management and pay transparency platform that helps HR teams and managers make strategic salary decisions using real-time market data. It combines salary benchmarking across 3.5M+ datapoints, dynamic salary bands, collaborative compensation review workflows, and pay equity analysis, with modules built for the EU Pay Transparency Directive. Figures connects to 30+ HRIS and performance-review systems to enrich internal pay data, and is used by organizations including KPMG, EY, Qonto, and TotalEnergies. It is backed by Point Nine and Seedcamp. This profile was added to the API Evangelist network as a portfolio lead and enriched by the pipeline; Figures does not publish a public developer API.
image: https://cdn.prod.website-files.com/67d3ea89af67f1aadd178eb2/67d3f689b192456f235a756f_figures_logo.svg
layout: provider
modified: '2026-07-19'
name: Figures
nav: Providers
network: true
overview: 'Figures is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Compensation, Pay Transparency, Salary Benchmarking, and Pay Equity.


  Figures'' developer surface includes engineering blog and 14 more developer resources.'
random_paper: 37
score:
  band: emerging
  composite: 17.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.35
      facet: regulatory
      mean: 18.8
      score: 16.5
      weight: 0.15
    base: 17.92
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 17.58
  coverage:
    artifact_dirs: 12
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 59.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 55.4
    operational_transparency: 0.0
  previous_composite: 17.6
  provenance: null
  regulatory:
    applies: true
    matched_via: weak_tags
    regime: Employment & Payroll
    regime_id: employment_payroll
    score: 16.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/figures/figures-2026-07-25T214444.png
security:
- kind: domain-security
  name: Figures Domain Security
  slug: figures-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: trust-center
  name: Figures Trust Center
  slug: figures-trust-center
  summary_line: SOC 2, ISO 27001, GDPR
slug: figures
tags:
- Company
- Compensation
- Pay Transparency
- Salary Benchmarking
- Pay Equity
- Salary Bands
- Human Resources
website: https://figures.hr
---
