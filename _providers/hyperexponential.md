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
    markdown_negotiation: true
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
  score: 0.7
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: auth
  href: https://artifacts.apis.io/hyperexponential/security/hyperexponential-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/hyperexponential-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/hyperexponential/security/hyperexponential-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/hyperexponential-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.hyperexponential.com
- group: company
  title: ''
  type: Blog
  url: https://www.hyperexponential.com/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/hyperexponential
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.hyperexponential.com/terms-and-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.hyperexponential.com/privacy-policy
- group: auth
  title: ''
  type: Compliance
  url: https://trust.hyperexponential.com/
- group: agent
  href: https://artifacts.apis.io/hyperexponential/llms/hyperexponential-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/hyperexponential-llms.txt
- group: commercial
  href: https://artifacts.apis.io/hyperexponential/terms/hyperexponential-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/hyperexponential-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/hyperexponential/privacy/hyperexponential-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/hyperexponential-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/hyperexponential/eligibility/hyperexponential-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/hyperexponential-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/hyperexponential/data-license/hyperexponential-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/hyperexponential-data-license.yml
created: '2026-07-17'
description: 'hyperexponential (hx) is a London-based insurtech that builds the #1 pricing and underwriting decision platform for commercial property & casualty (P&C) insurance. Its platform - spanning the Hyperoperator agentic assistant, a no-code Workflow Builder, Calculation Engines, and Portfolio Intelligence - lets actuaries and underwriters build, deploy, and iterate pricing models and underwriting workflows without heavy engineering. Carriers use hx to automate submission triage, risk assessment, renewals, portfolio monitoring, and regulatory compliance, with top global carriers running $75bn+ in annual commercial P&C premium on the platform. hyperexponential is backed by a16z and Battery Ventures. This API Evangelist profile tracks the company''s public developer, security, and compliance surface; hx does not publish a public developer portal or OpenAPI, so this repo is enriched from identity, trust-center, and domain-security signals.'
image: https://framerusercontent.com/assets/R6YqZdzu7VoiGi8V3lFxTFPhg.png
layout: provider
modified: '2026-07-19'
name: hyperexponential
nav: Providers
network: true
overview: 'hyperexponential is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Insurance, Insurtech, Underwriting, and Pricing.


  hyperexponential''s developer surface includes engineering blog and 12 more developer resources.'
random_paper: 23
score:
  band: emerging
  composite: 14.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.27
      facet: regulatory
      mean: 16.6
      score: 14.8
      weight: 0.15
    base: 15.14
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.87
  coverage:
    artifact_dirs: 11
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 55.4
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-kingdom
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - united-kingdom-ireland
  previous_composite: 14.9
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Insurance
    regime_id: insurance
    score: 14.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/hyperexponential/hyperexponential-2026-07-25T221853.png
security:
- kind: domain-security
  name: hyperexponential Domain Security
  slug: hyperexponential-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: hyperexponential Trust Center
  slug: hyperexponential-trust-center
  summary_line: SOC 2, ISO 27001
slug: hyperexponential
tags:
- Company
- Insurance
- Insurtech
- Underwriting
- Pricing
- Property and Casualty
- Actuarial
- Software-as-a-Service
website: https://www.hyperexponential.com
---
