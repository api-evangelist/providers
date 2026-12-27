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
  href: https://artifacts.apis.io/pacaso/security/pacaso-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/pacaso-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.pacaso.com/
- group: company
  title: ''
  type: Blog
  url: https://www.pacaso.com/blog
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.pacaso.com/terms-and-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.pacaso.com/privacy-policy
- group: commercial
  href: https://artifacts.apis.io/pacaso/terms/pacaso-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/pacaso-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/pacaso/privacy/pacaso-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/pacaso-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/pacaso/eligibility/pacaso-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/pacaso-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/pacaso/ai-preferences/pacaso-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/pacaso-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/pacaso/data-license/pacaso-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/pacaso-data-license.yml
created: '2026-07-17'
description: Pacaso is a proptech company that operates a luxury vacation-home co-ownership platform, letting individuals buy a fractional share of a professionally managed second home. It handles the LLC ownership structure, financing, scheduling, cleaning, maintenance, and full property management for co-owners across premium destinations in the US, Europe, Mexico, and other resort markets. Surfaced as a portfolio company of Fifth Wall and the SoftBank Vision Fund and added to the API Evangelist network. Pacaso publishes no public API or developer program at this time; this profile carries identity and domain-security signals only.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/pacaso.png
layout: provider
modified: '2026-07-20'
name: Pacaso
nav: Providers
network: true
overview: 'Pacaso is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, PropTech, Real Estate, Co-Ownership, and Fractional Ownership.


  Pacaso''s developer surface includes engineering blog and 9 more developer resources.'
random_paper: 31
score:
  band: minimal
  composite: 11.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.66
      facet: regulatory
      mean: 15.1
      score: 10.7
      weight: 0.15
    base: 11.66
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.0
  coverage:
    artifact_dirs: 10
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 31.9
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 11.0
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
screenshot: https://apis.io/screenshots/pacaso/pacaso-2026-08-07T191232.png
security:
- kind: domain-security
  name: Pacaso Domain Security
  slug: pacaso-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: pacaso
tags:
- Company
- PropTech
- Real Estate
- Co-Ownership
- Fractional Ownership
- Vacation Homes
- Second Homes
website: https://www.pacaso.com/
---
