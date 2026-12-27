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
api_count: 4
apis:
- description: 'The All Sports Football (Soccer) API provides real-time and historical football data including livescores, fixtures, standings, team information, player statistics, and league data for major football '
  name: All Sports Football API
  slug: football-api
- description: 'The All Sports Basketball API provides real-time and historical basketball data including livescores, fixtures, standings, countries, and league information. The API supports major basketball leagues '
  name: All Sports Basketball API
  slug: basketball-api
- description: The All Sports Cricket API provides real-time and historical cricket data including livescores, fixtures, standings, and league information for major cricket competitions worldwide.
  name: All Sports Cricket API
  slug: cricket-api
- description: The All Sports Tennis API provides real-time and historical tennis data including livescores, fixtures, standings, and tournament information for major tennis competitions worldwide.
  name: All Sports Tennis API
  slug: tennis-api
artifact_total: 5
common:
- group: company
  title: ''
  type: Blog
  url: https://allsportsapi.com/blog
- group: auth
  href: https://artifacts.apis.io/all-sports-api/security/all-sports-api-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/all-sports-api-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://allsportsapi.com/
- group: docs
  title: ''
  type: Documentation
  url: https://allsportsapi.com/
- group: commercial
  title: ''
  type: Pricing
  url: https://allsportsapi.com/
- group: start
  title: ''
  type: SignUp
  url: https://allsportsapi.com/register
- group: build
  href: https://artifacts.apis.io/all-sports-api/packages/all-sports-api-packages.yml
  title: ''
  type: Packages
  url: packages/all-sports-api-packages.yml
- group: agent
  href: https://artifacts.apis.io/all-sports-api/well-known/all-sports-api-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/all-sports-api-well-known.yml
- group: agent
  href: https://artifacts.apis.io/all-sports-api/llms/all-sports-api-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/all-sports-api-llms.txt
- group: design
  href: https://artifacts.apis.io/all-sports-api/conformance/all-sports-api-conformance.yml
  title: ''
  type: Conformance
  url: conformance/all-sports-api-conformance.yml
- group: design
  href: https://artifacts.apis.io/all-sports-api/lifecycle/all-sports-api-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/all-sports-api-lifecycle.yml
description: All Sports API is a fast, reliable, and comprehensive sports data API providing livescore feeds, fixtures, standings, and historical data for major sports worldwide. The platform offers JSON pull-based APIs for football (soccer), basketball, cricket, and tennis, with hockey, baseball, and American football available as additional sports. The API base URL is apiv2.allsportsapi.com and uses API key authentication with sport-specific endpoints accessed via the met query parameter. All Sports API also provides free embeddable widgets (results, fixtures, standings, livescore) and WordPress plugins. Plans include a 14-day free trial.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/all-sports-api.png
layout: provider
modified: '2026-10-06'
name: All Sports API
nav: Providers
network: true
overview: 'All Sports API is listed with 4 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Sports, Football, Soccer, Basketball, and Cricket.


  All Sports API''s developer surface includes engineering blog, documentation, pricing, signup flow, and 7 more developer resources.'
random_paper: 0
score:
  band: emerging
  composite: 13.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.41
      facet: regulatory
      mean: 15.1
      score: 5.7
      weight: 0.15
    base: 14.54
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.13
  coverage:
    artifact_dirs: 10
    catalog_earned: 40.0
    catalog_earned_first_party: 0.0
    catalog_gap: 75.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 19.1
    contract_governance: 4.5
    contract_quality: 0.0
    developer_ergonomics: 11.6
    discoverability: 78.6
    operational_transparency: 0.0
  previous_composite: 13.1
  provenance:
    conformance: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 5.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/all-sports-api/all-sports-api-2026-07-25T195637.png
security:
- kind: domain-security
  name: All Sports API Domain Security
  slug: all-sports-api-domain-security
  summary_line: TLSv1.3 · DMARC
slug: all-sports-api
tags:
- Sports
- Football
- Soccer
- Basketball
- Cricket
- Tennis
- Livescore
- Sports Data
- Fixtures
- Standings
website: https://allsportsapi.com/
---
