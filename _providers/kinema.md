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
- group: company
  title: ''
  type: Website
  url: https://kinema.com/
- group: company
  title: ''
  type: About
  url: https://kinema.com/about
- group: operate
  title: ''
  type: Support
  url: https://support.kinema.com/
- group: start
  title: ''
  type: SignUp
  url: https://kinema.com/signup
- group: start
  title: ''
  type: Login
  url: https://kinema.com/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://kinema.com/legal/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://kinema.com/legal/privacy
- group: agent
  href: https://artifacts.apis.io/kinema/llms/kinema-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/kinema-llms.txt
- group: auth
  href: https://artifacts.apis.io/kinema/security/kinema-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/kinema-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/kinema/terms/kinema-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/kinema-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/kinema/privacy/kinema-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/kinema-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/kinema/eligibility/kinema-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/kinema-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/kinema/data-license/kinema-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/kinema-data-license.yml
created: '2026-07-17'
description: Kinema is a social cinema platform and independent film distribution service. It empowers independent filmmakers to release, control, and get paid for their films through global distribution, partner-driven and live screenings, and direct-to-audience streaming, with ownership retention, transparent weekly payouts, and real-time earnings dashboards. Hosts and community builders get screening software and event tools to turn any space into a movie house, in person or online, while audiences discover independent films and attend virtual or in-person screenings, directly supporting filmmakers through ticket and rental purchases.
image: https://storyspaces-util.imgix.net/kinema-og.png?w=1280&auto=format
layout: provider
modified: '2026-07-19'
name: Kinema
nav: Providers
network: true
overview: 'Kinema is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Film Distribution, Streaming, Cinema, and Event.


  Kinema''s developer surface includes support, signup flow, and 11 more developer resources.'
random_paper: 29
score:
  band: emerging
  composite: 13.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.15
      facet: regulatory
      mean: 15.1
      score: 7.4
      weight: 0.15
    base: 14.56
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.41
  coverage:
    artifact_dirs: 8
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 40.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 4.7
    discoverability: 55.4
    operational_transparency: 0.0
  previous_composite: 13.4
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 7.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/kinema/kinema-2026-07-25T223817.png
security:
- kind: domain-security
  name: Kinema Domain Security
  slug: kinema-domain-security
  summary_line: TLSv1.3 · DMARC
slug: kinema
tags:
- Company
- Film Distribution
- Streaming
- Cinema
- Event
- Entertainment
- Media
- Independent Film
website: https://kinema.com/
---
