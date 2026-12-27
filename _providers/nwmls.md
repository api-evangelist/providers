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
- group: other
  href: https://artifacts.apis.io/nwmls/hosts/nwmls-hosts.yml
  title: ''
  type: Hosts
  url: hosts/nwmls-hosts.yml
- group: other
  href: https://artifacts.apis.io/nwmls/vendors/nwmls-vendors.yml
  title: ''
  type: Vendors
  url: vendors/nwmls-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.nwmls.com/terms-of-use/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.nwmls.com/privacy-policy/
- group: company
  title: ''
  type: Newsroom
  url: https://www.nwmls.com/category/news/
- group: company
  title: ''
  type: Blog
  url: https://www.nwmls.com/category/blog/
- group: auth
  href: https://artifacts.apis.io/nwmls/security/nwmls-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/nwmls-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.nwmls.com
- group: commercial
  href: https://artifacts.apis.io/nwmls/terms/nwmls-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/nwmls-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/nwmls/privacy/nwmls-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/nwmls-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/nwmls/eligibility/nwmls-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/nwmls-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/nwmls/ai-preferences/nwmls-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/nwmls-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/nwmls/data-license/nwmls-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/nwmls-data-license.yml
coverage:
  checked: '2026-10-14'
  detail: NWMLS publishes no public developer program; listing data is licensed to members and approved vendors, and its IMS system at ims.nwmls.com redirects to an IMS Member Login page.
  evidence:
  - status: 200
    url: https://ims.nwmls.com/
  - status: 404
    url: https://www.nwmls.com/data-licensing/
  - status: 404
    url: https://www.nwmls.com/vendors/
  reason: partner-login
  state: gated
created: '2026-10-13'
description: 'NWMLS is a company surfaced via the API Evangelist harvest backlog (source: market-gap:real-estate) and added to the network as a stub for full-pipeline profiling.'
image: https://www.nwmls.com/wp-content/uploads/2026/09/hero-neighborhood.webp
layout: provider
modified: '2026-10-13'
name: NWMLS
nav: Providers
network: true
overview: 'NWMLS is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company.


  NWMLS''s developer surface includes engineering blog and 12 more developer resources.'
random_paper: 1
score:
  band: minimal
  composite: 9.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.66
      facet: regulatory
      mean: 15.1
      score: 10.7
      weight: 0.15
    base: 10.05
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.39
  coverage:
    artifact_dirs: 13
    catalog_earned: 17.0
    catalog_earned_first_party: 0.0
    catalog_gap: 98.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 31.9
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 32.1
    operational_transparency: 0.0
  previous_composite: 9.4
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/nwmls/nwmls-2026-11-03T140402.png
security:
- kind: domain-security
  name: NWMLS Domain Security
  slug: nwmls-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: nwmls
tags:
- Company
website: https://www.nwmls.com
---
