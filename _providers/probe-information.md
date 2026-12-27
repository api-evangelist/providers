---
access_model:
  confidence: low
  label: Requires approval
  onboarding: approval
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
- description: 'The Probe42 API provides programmatic access to curated intelligence on Indian companies — company profiles, financials, directors, and charges — for embedding due-diligence and business-intelligence '
  name: Probe42 API
  slug: probe42-api
artifact_total: 2
common:
- group: company
  title: ''
  type: Website
  url: https://probe42.in
- group: start
  title: ''
  type: DeveloperPortal
  url: https://apiportal.probe42.in/v1/
- group: start
  title: ''
  type: Login
  url: https://apiportal.probe42.in/v1/
- group: company
  title: ''
  type: Blog
  url: https://resources.probe42.in/
- group: operate
  title: ''
  type: Support
  url: https://probe42.in/contactus.html
- group: commercial
  title: ''
  type: TermsOfService
  url: https://probe42.in/terms.html
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://probe42.in/privacy.html
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/probe42
- group: agent
  href: https://artifacts.apis.io/probe-information/llms/probe-information-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/probe-information-llms.txt
- group: auth
  href: https://artifacts.apis.io/probe-information/security/probe-information-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/probe-information-domain-security.yml
- group: docs
  title: ''
  type: APIReference
  url: https://probe42.in/products/api.html
- group: docs
  title: ''
  type: Documentation
  url: https://probe42.in/products/api.html
- group: company
  title: ''
  type: Blog
  url: https://probe42.in/ourstory.html
- group: commercial
  href: https://artifacts.apis.io/probe-information/terms/probe-information-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/probe-information-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/probe-information/privacy/probe-information-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/probe-information-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/probe-information/eligibility/probe-information-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/probe-information-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/probe-information/ai-preferences/probe-information-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/probe-information-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/probe-information/data-license/probe-information-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/probe-information-data-license.yml
created: '2026-07-17'
description: Probe Information Services (Probe42) is an Indian company-intelligence and business-data platform that collects, cleans, and curates information on roughly one million Indian companies from 743 public-domain sources through a five-step verification process. Its products — Probe42 Business, Probe42 Banking, and the Probe42 API — deliver company profiles, financials, director and charge data, and risk signals used by banks, NBFCs, fintechs, and sales teams for onboarding, KYC/due-diligence, credit assessment, and lead intelligence. The Probe42 API lets developers embed this company data directly inside their own applications. Surfaced as an Accel portfolio company and added to the API Evangelist network for enrichment; the public API surface is gated behind developer-portal authentication.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/probe-information.png
layout: provider
modified: '2026-07-20'
name: Probe Information
nav: Providers
network: true
overview: 'Probe Information is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Business Intelligence, Company Data, Financial Data, and Due Diligence.


  Probe Information''s developer surface includes engineering blog, support, API reference, documentation, and 14 more developer resources.'
random_paper: 11
score:
  band: emerging
  composite: 21.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.89
      facet: regulatory
      mean: 20.4
      score: 7.8
      weight: 0.15
    base: 22.98
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 21.09
  coverage:
    artifact_dirs: 13
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 32.6
    discoverability: 73.2
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - india
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - india-south-asia
  previous_composite: 21.1
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Banking & Open Finance
    regime_id: banking_open_finance
    score: 7.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/probe-information/probe-information-2026-09-02T152104.png
security:
- kind: domain-security
  name: Probe Information Domain Security
  slug: probe-information-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: probe-information
tags:
- Company
- Business Intelligence
- Company Data
- Financial Data
- Due Diligence
- KYC
- Banking
- India
- Data Intelligence
- Indian-Market
website: https://probe42.in
---
