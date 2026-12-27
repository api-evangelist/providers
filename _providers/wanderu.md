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
  href: https://artifacts.apis.io/wanderu/security/wanderu-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/wanderu-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://wanderu.com
- group: company
  title: ''
  type: Blog
  url: https://www.wanderu.com/blog/
- group: operate
  title: ''
  type: Support
  url: https://help.wanderu.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.wanderu.com/en-us/terms-and-conditions/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.wanderu.com/en-us/privacy-policy/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/wanderu
- group: commercial
  href: https://artifacts.apis.io/wanderu/terms/wanderu-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/wanderu-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/wanderu/privacy/wanderu-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/wanderu-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/wanderu/eligibility/wanderu-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/wanderu-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/wanderu/ai-preferences/wanderu-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/wanderu-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/wanderu/data-license/wanderu-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/wanderu-data-license.yml
created: '2026-07-17'
description: Wanderu is a ground-travel metasearch and booking platform - a Kayak-style aggregator that lets travelers search, compare, and book intercity bus and train tickets (plus flights and ferries) across hundreds of carriers in North America and Europe, including Amtrak, Greyhound, FlixBus, Megabus, Peter Pan, VIA Rail, and Deutsche Bahn. Its routing technology stitches together multi-operator bus-and-train itineraries, and bookings are completed in-platform with carriers paying a percentage of each fare. Wanderu operates a private booking/search API and publishes no public developer program, SDKs, or OpenAPI; its public open-source presence is internal engineering tooling on GitHub (the redis-backed "bamboo" queuing system). Backed by 500 Global.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/wanderu.png
layout: provider
modified: '2026-07-21'
name: Wanderu
nav: Providers
network: true
overview: 'Wanderu is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Travel, Transportation, Bus, and Trains.


  Wanderu''s developer surface includes engineering blog, support, and 10 more developer resources.'
random_paper: 38
score:
  band: emerging
  composite: 12.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.66
      facet: regulatory
      mean: 15.1
      score: 10.7
      weight: 0.15
    base: 12.76
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.1
  coverage:
    artifact_dirs: 11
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
    developer_ergonomics: 4.7
    discoverability: 48.2
    operational_transparency: 4.8
  previous_composite: 12.1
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
screenshot: https://apis.io/screenshots/wanderu/wanderu-2026-09-02T170421.png
security:
- kind: domain-security
  name: Wanderu Domain Security
  slug: wanderu-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: wanderu
tags:
- Company
- Travel
- Transportation
- Bus
- Trains
- Booking
- Metasearch
- Ticketing
website: https://wanderu.com
---
