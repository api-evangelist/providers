---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Self-serve signup
  onboarding: self-serve
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: na
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: na
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 22.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Marvel Entertainment Agentic Access
  operation_count: 13
  slug: marvel-agentic-access
  summary_line: 13 operations
api_count: 1
apis:
- baseURL: https://gateway.marvel.com/v1/public
  baseurl_source: declared
  description: Marvel character resources.
  name: Marvel Characters API
  slug: marvel-characters-api
- baseURL: https://gateway.marvel.com/v1/public
  baseurl_source: declared
  description: Marvel comic resources.
  name: Marvel Comics API
  slug: marvel-comics-api
- baseURL: https://gateway.marvel.com/v1/public
  baseurl_source: declared
  description: Marvel creator resources.
  name: Marvel Creators API
  slug: marvel-creators-api
- baseURL: https://gateway.marvel.com/v1/public
  baseurl_source: declared
  description: Marvel event (crossover storyline) resources.
  name: Marvel Events API
  slug: marvel-events-api
- baseURL: https://gateway.marvel.com/v1/public
  baseurl_source: declared
  description: Marvel series resources.
  name: Marvel Series API
  slug: marvel-series-api
- baseURL: https://gateway.marvel.com/v1/public
  baseurl_source: declared
  description: Marvel story resources.
  name: Marvel Stories API
  slug: marvel-stories-api
artifact_total: 27
collections:
- collection_type: open
  name: Marvel Comics Characters API
  slug: open-marvel-characters-api
- collection_type: open
  name: Marvel Characters Comics API
  slug: open-marvel-comics-api
- collection_type: open
  name: Marvel Comics Characters Creators API
  slug: open-marvel-creators-api
- collection_type: open
  name: Marvel Comics Characters Events API
  slug: open-marvel-events-api
- collection_type: open
  name: Marvel Comics Characters Series API
  slug: open-marvel-series-api
- collection_type: open
  name: Marvel Comics Characters Stories API
  slug: open-marvel-stories-api
- collection_type: open
  name: Marvel Comics API
  slug: open-marvel
common:
- group: design
  href: https://artifacts.apis.io/marvel/rules/marvel-rules.yml
  title: ''
  type: Spectral
  url: rules/marvel-rules.yml
- group: design
  href: https://artifacts.apis.io/marvel/json-ld/marvel-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/marvel-context.jsonld
- group: design
  href: https://artifacts.apis.io/marvel/vocabulary/marvel-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/marvel-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/marvel/data-model/marvel-data-model.yml
  title: ''
  type: DataModel
  url: data-model/marvel-data-model.yml
- group: design
  href: https://artifacts.apis.io/marvel/conformance/marvel-conformance.yml
  title: ''
  type: Conformance
  url: conformance/marvel-conformance.yml
- group: other
  href: https://artifacts.apis.io/marvel/hosts/marvel-hosts.yml
  title: ''
  type: Hosts
  url: hosts/marvel-hosts.yml
- group: other
  href: https://artifacts.apis.io/marvel/vendors/marvel-vendors.yml
  title: ''
  type: Vendors
  url: vendors/marvel-vendors.yml
- group: build
  href: https://artifacts.apis.io/marvel/packages/marvel-packages.yml
  title: ''
  type: SDKs
  url: packages/marvel-packages.yml
- group: build
  href: https://artifacts.apis.io/marvel/packages/marvel-packages.yml
  title: ''
  type: Packages
  url: packages/marvel-packages.yml
- group: operate
  title: ''
  type: Support
  url: https://help.marvel.com/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.marvel.com/articles/tv-shows/plans-hatch-in-marvel-s-agents-of-s-h-i-e-l-d-season-finale-previews
- group: commercial
  href: https://artifacts.apis.io/marvel/plans/marvel-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/marvel-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/marvel/rate-limits/marvel-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/marvel-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/marvel/finops/marvel-finops.yml
  title: ''
  type: FinOps
  url: finops/marvel-finops.yml
- group: company
  title: ''
  type: Blog
  url: https://www.marvel.com/articles
- group: agent
  href: https://artifacts.apis.io/marvel/agentic-access/marvel-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/marvel-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/marvel/security/marvel-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/marvel-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/marvel/authentication/marvel-authentication.yml
  title: ''
  type: Authentication
  url: authentication/marvel-authentication.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/marvel-entertainment
- group: start
  title: ''
  type: Portal
  url: https://developer.marvel.com/
- group: start
  title: ''
  type: Signup
  url: https://developer.marvel.com/account
- group: commercial
  title: ''
  type: TermsOfService
  url: https://developer.marvel.com/terms
- group: docs
  title: ''
  type: Documentation
  url: https://developer.marvel.com/docs
- group: company
  title: ''
  type: Website
  url: https://www.marvel.com/
- group: design
  href: https://artifacts.apis.io/marvel/lifecycle/marvel-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/marvel-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/marvel/lifecycle/marvel-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/marvel-lifecycle.yml
created: '2026-03-16'
description: Marvel Entertainment, a leading creator of iconic comic books, movies, TV shows, and games, offers a public API that lets developers programmatically explore its extensive catalog. The API provides access to detailed information on characters, series, events, creators, and stories spanning more than seven decades of content. It supports queries for titles, descriptions, publication dates, and related media, enabling integration of Marvel data into apps, websites, and services. Authentication is handled via an API key as documented on the Marvel Developer Portal.
finops:
- has_sources: false
  method: generated
  name: Marvel Entertainment Finops
  primary_unit: request
  service_category: API
  slug: marvel-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/marvel.png
json_schemas:
- name: CharacterDataWrapper
  property_count: 5
  slug: marvel-character-data-wrapper
- name: ComicDataWrapper
  property_count: 3
  slug: marvel-comic-data-wrapper
- name: CreatorDataWrapper
  property_count: 3
  slug: marvel-creator-data-wrapper
- name: EventDataWrapper
  property_count: 3
  slug: marvel-event-data-wrapper
- name: SeriesDataWrapper
  property_count: 3
  slug: marvel-series-data-wrapper
- name: StoryDataWrapper
  property_count: 3
  slug: marvel-story-data-wrapper
jsonld:
- class_count: 7
  name: Marvel Context
  property_count: 9
  slug: marvel-context
layout: provider
modified: '2026-10-06'
name: Marvel Entertainment
nav: Providers
network: true
overview: 'Marvel Entertainment publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 6 APIs, including Marvel Characters API, Marvel Comics API, Marvel Creators API, and 3 more. Tagged areas include Characters, Comics, Entertainment, Event, and Media.


  The Marvel Entertainment catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Marvel Entertainment''s developer surface includes support, pricing, engineering blog, authentication, developer portal, signup flow, documentation, and 19 more developer resources.'
plans:
- name: Marvel Entertainment Plans Pricing
  plan_count: 3
  slug: marvel-plans-pricing
random_paper: 7
rate_limits:
- limit_count: 5
  name: Marvel Entertainment Rate Limits
  slug: marvel-rate-limits
rules:
- authorship: generated
  effective_rule_count: 97
  extends:
  - spectral:oas
  name: Marvel Entertainment API Rules
  rule_count: 56
  severity_counts:
    error: 54
    hint: 0
    info: 1
    warn: 1
  slug: marvel-rules
score:
  band: developing
  composite: 45.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.03
      facet: regulatory
      mean: 15.1
      score: 15.3
      weight: 0.15
    base: 45.12
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 45.15
  coverage:
    artifact_dirs: 27
    catalog_earned: 65.8
    catalog_earned_first_party: 0.0
    catalog_gap: 49.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 34.0
    contract_governance: 22.0
    contract_quality: 58.6
    developer_ergonomics: 62.8
    discoverability: 66.1
    operational_transparency: 14.3
  previous_composite: 45.1
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 6
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 15.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/marvel/marvel-2026-10-11T191114.png
security:
- kind: authentication
  name: Marvel Entertainment Authentication
  slug: marvel-authentication
  summary_line: apiKey · 3 schemes
- kind: domain-security
  name: Marvel Entertainment Domain Security
  slug: marvel-domain-security
  summary_line: TLSv1.3 · DMARC
slug: marvel
tags:
- Characters
- Comics
- Entertainment
- Event
- Media
- Series
- Stories
website: https://www.marvel.com/
---
