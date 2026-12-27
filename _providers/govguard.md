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
artifact_total: 1
common:
- group: auth
  href: https://artifacts.apis.io/govguard/security/govguard-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/govguard-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://govguard.com
- group: company
  title: ''
  type: About
  url: https://govguard.com/#about
- group: operate
  title: ''
  type: Support
  url: https://govguard.com/contactus
- group: start
  title: ''
  type: Login
  url: https://govguard.com/app
- group: commercial
  title: ''
  type: TermsOfService
  url: https://govguard.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://govguard.com/privacypolicy
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/govguard
- group: company
  title: ''
  type: Twitter
  url: https://x.com/gov_guard
- group: company
  title: ''
  type: Crunchbase
  url: https://www.ycombinator.com/companies/govguard
- group: commercial
  href: https://artifacts.apis.io/govguard/terms/govguard-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/govguard-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/govguard/privacy/govguard-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/govguard-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/govguard/eligibility/govguard-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/govguard-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/govguard/ai-preferences/govguard-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/govguard-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/govguard/data-license/govguard-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/govguard-data-license.yml
created: '2026-07-17'
description: GovGuard is a Y Combinator-backed (Spring 2026) GovTech company building AI infrastructure for government agencies, starting with Freedom of Information Act (FOIA) request automation. Its AI agents route incoming public-records requests, search across municipal archives (emails, meeting minutes, PDFs, and shared drives), flag personally identifiable information and other exempt material for redaction against the relevant state exemption codes, and draft response letters for clerk review while maintaining a complete audit trail. Agencies retain full ownership and control of all records and metadata, and GovGuard states that it does not train models on client data. The company was founded by Aditya Sabharwal and Gleb Hulting and is based in San Francisco.
image: https://govguard.com/logo.png
layout: provider
modified: '2026-07-19'
name: GovGuard
nav: Providers
network: true
overview: 'GovGuard is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Government, GovTech, FOIA, and Public Records.


  GovGuard''s developer surface includes support and 14 more developer resources.'
random_paper: 23
score:
  band: emerging
  composite: 13.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.5
      facet: regulatory
      mean: 13.3
      score: 10.0
      weight: 0.15
    base: 14.28
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.79
  coverage:
    artifact_dirs: 9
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
    developer_ergonomics: 4.7
    discoverability: 48.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 13.8
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Government & Public Sector
    regime_id: government
    score: 10.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/govguard/govguard-2026-07-25T220131.png
security:
- kind: domain-security
  name: GovGuard Domain Security
  slug: govguard-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: govguard
tags:
- Company
- Government
- GovTech
- FOIA
- Public Records
- Records Management
- Redaction
- Compliance
- Artificial Intelligence
- AI Agents
website: https://govguard.com
---
