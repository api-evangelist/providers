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
  href: https://artifacts.apis.io/voldex/security/voldex-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/voldex-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://voldex.com
- group: operate
  title: ''
  type: Support
  url: https://voldex.com/about#contact
- group: company
  title: ''
  type: Blog
  url: https://voldex.com/news
- group: company
  title: ''
  type: Careers
  url: https://voldex.com/careers
- group: commercial
  title: ''
  type: TermsOfService
  url: https://voldex.com/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://voldex.com/privacy-policy
- group: commercial
  href: https://artifacts.apis.io/voldex/terms/voldex-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/voldex-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/voldex/privacy/voldex-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/voldex-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/voldex/eligibility/voldex-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/voldex-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/voldex/data-license/voldex-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/voldex-data-license.yml
created: '2026-07-17'
description: Voldex (Voldex Entertainment) is a game developer and publisher founded in 2015 that acquires, operates, and grows platform-leading games on Roblox, including Brookhaven, Driving Empire, and NFL Universe Football, collectively reaching over 140 million monthly players. Its stated mission is to "bring people together through fun," pursuing a focused strategy of selectively acquiring and stewarding enduring Roblox experiences rather than broad portfolio expansion. Voldex publishes no public developer API, SDK, CLI, or API documentation surface — it is a consumer games studio whose products run inside the Roblox platform. This profile is maintained in the API Evangelist network as an a16z portfolio company; it was reviewed by the enrichment pipeline and confirmed to have no API surface to catalog.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/voldex.png
layout: provider
modified: '2026-07-21'
name: Voldex
nav: Providers
network: true
overview: 'Voldex is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Gaming, Games, Roblox, and Entertainment.


  Voldex''s developer surface includes support, engineering blog, and 9 more developer resources.'
random_paper: 18
score:
  band: emerging
  composite: 11.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.99
      facet: regulatory
      mean: 15.1
      score: 8.5
      weight: 0.15
    base: 12.18
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.19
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
  previous_composite: 11.2
  provenance: null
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
screenshot: https://apis.io/screenshots/voldex/voldex-2026-09-02T170212.png
security:
- kind: domain-security
  name: Voldex Domain Security
  slug: voldex-domain-security
  summary_line: TLSv1.3 · DMARC
slug: voldex
tags:
- Company
- Gaming
- Games
- Roblox
- Entertainment
- Game Development
- Consumer
website: https://voldex.com
---
