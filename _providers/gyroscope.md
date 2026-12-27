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
- group: agent
  href: https://artifacts.apis.io/gyroscope/llms/gyroscope-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/gyroscope-llms.txt
- group: other
  href: https://artifacts.apis.io/gyroscope/hosts/gyroscope-hosts.yml
  title: ''
  type: Hosts
  url: hosts/gyroscope-hosts.yml
- group: other
  href: https://artifacts.apis.io/gyroscope/vendors/gyroscope-vendors.yml
  title: ''
  type: Vendors
  url: vendors/gyroscope-vendors.yml
- group: company
  title: ''
  type: Newsroom
  url: https://gyrosco.pe/press/v8/
- group: start
  title: ''
  type: Login
  url: https://gyrosco.pe/signin/
- group: docs
  title: ''
  type: Documentation
  url: https://gyrosco.pe/guides/
- group: auth
  href: https://artifacts.apis.io/gyroscope/security/gyroscope-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/gyroscope-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://gyrosco.pe
- group: company
  title: ''
  type: Blog
  url: https://gyrosco.pe/blog/
- group: operate
  title: ''
  type: Support
  url: https://gyrosco.pe/support/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://gyrosco.pe/privacy/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://gyrosco.pe/terms/
- group: commercial
  href: https://artifacts.apis.io/gyroscope/terms/gyroscope-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/gyroscope-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/gyroscope/privacy/gyroscope-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/gyroscope-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/gyroscope/eligibility/gyroscope-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/gyroscope-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/gyroscope/ai-preferences/gyroscope-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/gyroscope-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/gyroscope/data-license/gyroscope-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/gyroscope-data-license.yml
coverage:
  detail: the company publishes no developer documentation host and no machine-readable contract on its own domain
  evidence:
  - status: 403
    url: https://gyrosco.pe/api/mcp
  - status: 200
    url: https://gyrosco.pe
  reason: no-developer-program
  state: none
created: '2026-10-24'
description: Gyroscope is a personal health and life tracking platform offering AI‑driven coaching, nutrition, sleep, workout and health‑score monitoring. The app integrates data from wearables and manual entries to provide actionable insights and personalized recommendations.
image: https://media.gyrosco.pe/images/icons/app-icon-96.png
layout: provider
modified: '2026-10-24'
name: Gyroscope
nav: Providers
network: true
overview: 'Gyroscope is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Health, Tracking, Artificial Intelligence, and Wellness.


  Gyroscope''s developer surface includes documentation, engineering blog, support, and 14 more developer resources.'
random_paper: 27
score:
  band: emerging
  composite: 16.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.72
      facet: regulatory
      mean: 12.1
      score: 7.3
      weight: 0.15
    base: 17.49
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 16.77
  coverage:
    artifact_dirs: 15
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
    developer_ergonomics: 16.3
    discoverability: 57.1
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 16.8
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 7.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Gyroscope Domain Security
  slug: gyroscope-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
slug: gyroscope
tags:
- Company
- Health
- Tracking
- Artificial Intelligence
- Wellness
website: https://gyrosco.pe
---
