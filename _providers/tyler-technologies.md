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
- description: Public sector software APIs (none publicly documented)
  name: Tyler Technologies API
  slug: tyler-technologies-api
artifact_total: 2
common:
- group: other
  href: https://artifacts.apis.io/tyler-technologies/hosts/tyler-technologies-hosts.yml
  title: ''
  type: Hosts
  url: hosts/tyler-technologies-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.tylertech.com/terms
- group: start
  title: ''
  type: SignUp
  url: https://www.tylertech.com/Register
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.tylertech.com/privacy
- group: company
  title: ''
  type: Newsroom
  url: https://investors.tylertech.com/news/default.aspx
- group: docs
  title: ''
  type: Documentation
  url: https://help.tylertech.com/
- group: auth
  href: https://artifacts.apis.io/tyler-technologies/security/tyler-technologies-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/tyler-technologies-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.tylertech.com
- group: commercial
  href: https://artifacts.apis.io/tyler-technologies/terms/tyler-technologies-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/tyler-technologies-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/tyler-technologies/privacy/tyler-technologies-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/tyler-technologies-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/tyler-technologies/eligibility/tyler-technologies-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/tyler-technologies-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/tyler-technologies/ai-preferences/tyler-technologies-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/tyler-technologies-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/tyler-technologies/data-license/tyler-technologies-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/tyler-technologies-data-license.yml
coverage:
  detail: the company publishes no developer documentation host and no machine-readable contract on its own domain
  evidence:
  - status: 200
    url: https://www.tylertech.com
  reason: no-developer-program
  state: none
created: '2026-10-13'
description: Tyler Technologies provides software and services for the public sector, offering solutions that manage the entire property tax lifecycle, including computer‑assisted mass appraisal (CAMA), tax billing and collections, assessment administration, and civic services. Their AI‑enabled platforms help automate routine work, improve decision‑making, and enhance service delivery for government agencies.
layout: provider
modified: '2026-10-13'
name: Tyler Technologies
nav: Providers
network: true
overview: 'Tyler Technologies is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Software, Public Sector, Government, and Tax Solutions.


  Tyler Technologies'' developer surface includes signup flow, documentation, and 11 more developer resources.'
random_paper: 9
score:
  band: emerging
  composite: 15.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.21
      facet: regulatory
      mean: 13.3
      score: 11.9
      weight: 0.15
    base: 15.92
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 15.71
  coverage:
    artifact_dirs: 13
    catalog_earned: 30.0
    catalog_earned_first_party: 0.0
    catalog_gap: 85.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 9.3
    discoverability: 55.4
    operational_transparency: 0.0
  previous_composite: 15.7
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Government & Public Sector
    regime_id: government
    score: 11.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/tyler-technologies/tyler-technologies-2026-11-03T145335.png
security:
- kind: domain-security
  name: Tyler Technologies Domain Security
  slug: tyler-technologies-domain-security
  summary_line: TLSv1.2 · HSTS · DMARC
slug: tyler-technologies
tags:
- Company
- Software
- Public Sector
- Government
- Tax Solutions
website: https://www.tylertech.com
---
