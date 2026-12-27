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
  href: https://artifacts.apis.io/breaking/hosts/breaking-hosts.yml
  title: ''
  type: Hosts
  url: hosts/breaking-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.breaking.com/termsOfUse
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.breaking.com/privacyPolicy
- group: auth
  href: https://artifacts.apis.io/breaking/security/breaking-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/breaking-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.breaking.com/
- group: commercial
  href: https://artifacts.apis.io/breaking/terms/breaking-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/breaking-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/breaking/privacy/breaking-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/breaking-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/breaking/eligibility/breaking-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/breaking-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/breaking/ai-preferences/breaking-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/breaking-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/breaking/data-license/breaking-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/breaking-data-license.yml
coverage:
  detail: the company publishes no developer documentation host and no machine-readable contract on its own domain
  evidence:
  - status: 200
    url: https://www.nasdaqprivatemarket.com/
  reason: no-developer-program
  state: none
created: '2026-10-03'
description: Breaking is a biotech company focused on plastic degradation using engineered microorganisms and enzymes. Based in Cambridge, MA, Breaking develops solutions to break down various plastics, offering data, research, and commercial applications to reduce plastic waste in the environment.
layout: provider
modified: '2026-10-03'
name: Breaking
nav: Providers
network: true
overview: Breaking is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Plastic Waste and Chemical Recycling.
random_paper: 35
score:
  band: minimal
  composite: 9.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.99
      facet: regulatory
      mean: 15.1
      score: 8.5
      weight: 0.15
    base: 9.95
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.96
  coverage:
    artifact_dirs: 12
    catalog_earned: 20.0
    catalog_earned_first_party: 0.0
    catalog_gap: 95.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 31.9
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 35.7
    operational_transparency: 0.0
  previous_composite: 9.0
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 8.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/breaking/breaking-2026-11-03T122537.png
security:
- kind: domain-security
  name: Breaking Domain Security
  slug: breaking-domain-security
  summary_line: TLSv1.3
slug: breaking
tags:
- Plastic Waste
- Chemical Recycling
website: https://www.breaking.com/
---
