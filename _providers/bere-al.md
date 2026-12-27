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
  href: https://artifacts.apis.io/bere-al/vendors/bere-al-vendors.yml
  title: ''
  type: Vendors
  url: vendors/bere-al-vendors.yml
- group: other
  href: https://artifacts.apis.io/bere-al/hosts/bere-al-hosts.yml
  title: ''
  type: Hosts
  url: hosts/bere-al-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://bereal.com/terms
- group: operate
  title: ''
  type: Support
  url: https://help.bereal.com/hc/en-us
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://bereal.com/privacy
- group: company
  title: ''
  type: Newsroom
  url: https://bereal.com/news
- group: docs
  title: ''
  type: Documentation
  url: https://help.bereal.com/
- group: auth
  href: https://artifacts.apis.io/bere-al/security/bere-al-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/bere-al-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://bere.al/en
- group: commercial
  href: https://artifacts.apis.io/bere-al/terms/bere-al-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/bere-al-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/bere-al/privacy/bere-al-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/bere-al-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/bere-al/eligibility/bere-al-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/bere-al-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/bere-al/ai-preferences/bere-al-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/bere-al-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/bere-al/data-license/bere-al-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/bere-al-data-license.yml
coverage:
  detail: the company publishes no developer documentation host and no machine-readable contract on its own domain
  evidence:
  - status: 401
    url: https://help.bereal.com/mcp
  - status: 200
    url: https://bere.al/en
  reason: no-developer-program
  state: none
created: '2026-10-21'
description: 'BeReal is a company surfaced via the API Evangelist harvest backlog (source: vc-portfolio; backed by accel, coatue) and added to the network as a stub for full-pipeline profiling.'
image: https://framerusercontent.com/images/xP59bejPGkz1FlgVZnefYlWr4.png
layout: provider
modified: '2026-10-21'
name: BeReal
nav: Providers
network: true
overview: 'BeReal is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company.


  BeReal''s developer surface includes support, documentation, and 12 more developer resources.'
random_paper: 24
score:
  band: emerging
  composite: 11.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.48
      facet: regulatory
      mean: 15.1
      score: 11.9
      weight: 0.15
    base: 12.39
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.91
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
    developer_ergonomics: 14.0
    discoverability: 32.1
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 11.9
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 11.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/bere-al/bere-al-2026-11-03T121654.png
security:
- kind: domain-security
  name: BeReal Domain Security
  slug: bere-al-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: bere-al
tags:
- Company
website: https://bere.al/en
---
