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
  href: https://artifacts.apis.io/citizen/security/citizen-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/citizen-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://citizen.com
- group: operate
  title: ''
  type: Support
  url: https://support.citizen.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://citizen.com/privacy/tos
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://citizen.com/privacy
- group: company
  title: ''
  type: Blog
  url: https://medium.com/citizen
- group: company
  title: ''
  type: About
  url: https://citizen.com/about
- group: commercial
  href: https://artifacts.apis.io/citizen/terms/citizen-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/citizen-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/citizen/privacy/citizen-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/citizen-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/citizen/eligibility/citizen-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/citizen-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/citizen/ai-preferences/citizen-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/citizen-ai-preferences.yml
created: '2026-07-17'
description: Citizen is a consumer public-safety mobile application that delivers real-time, location-based safety alerts and incident notifications to users about events happening in their communities. The app surfaces verified alerts, live video streamed by witnesses at the scene, incident search, and community broadcast features to help people connect and stay safe. Backed by 8vc, Citizen positions itself as the leading public-safety app in the United States. It is a consumer product with no public developer program, API documentation, SDK, or developer portal exposed on its website as of this enrichment pass.
image: https://images.prismic.io/citizen-site/ea51fded-bedd-482d-85b6-0ae1b743d636_Thumbnail+-+Invite.png?auto=compress,format
layout: provider
modified: '2026-07-18'
name: Citizen
nav: Providers
network: true
overview: 'Citizen is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Public Safety, Safety, Mobile App, and Location Based Services.


  Citizen''s developer surface includes support, engineering blog, and 9 more developer resources.'
random_paper: 38
score:
  band: emerging
  composite: 11.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.66
      facet: regulatory
      mean: 15.1
      score: 10.7
      weight: 0.15
    base: 12.18
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.52
  coverage:
    artifact_dirs: 10
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 29.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 11.5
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
screenshot: https://apis.io/screenshots/citizen/citizen-2026-07-25T205428.png
security:
- kind: domain-security
  name: Citizen Domain Security
  slug: citizen-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
slug: citizen
tags:
- Company
- Public Safety
- Safety
- Mobile App
- Location Based Services
- Real-time Alerts
- Consumer
- Emergency
website: https://citizen.com
---
