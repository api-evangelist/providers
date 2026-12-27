---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Free · Self-serve signup
  onboarding: self-serve
  pricing: free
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
    operation_distinctiveness: na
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
  score: 20.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: what3words Agentic Access
  operation_count: 5
  slug: what3words-agentic-access
  summary_line: 5 operations
api_count: 1
apis:
- description: REST API for converting between three-word addresses and latitude / longitude coordinates, with AutoSuggest, available-languages, and grid-section endpoints. JSON or GeoJSON response formats. Authenti
  name: what3words Public API
  slug: public-api
- description: Converts a latitude / longitude coordinate into a three-word address in a chosen language.
  name: what3words convert-to-3wa Endpoint
  slug: convert-to-3wa
- description: Converts a three-word address into a latitude / longitude coordinate and a bounding square.
  name: what3words convert-to-coordinates Endpoint
  slug: convert-to-coordinates
- description: Validates and autocorrects partial or imperfect three-word input, returning ranked suggestions. Supports focus, clipping by polygon, country, bounding box or circle, and voice-input modes.
  name: what3words AutoSuggest Endpoint
  slug: autosuggest
- description: Returns all supported what3words languages and locale variants.
  name: what3words available-languages Endpoint
  slug: available-languages
- description: Returns the what3words three-metre grid for a specified bounding box as JSON or GeoJSON, suitable for map overlays.
  name: what3words grid-section Endpoint
  slug: grid-section
- description: Official JavaScript wrapper around the what3words Public API for browser and Node.js applications.
  name: what3words JavaScript SDK
  slug: javascript-sdk
- description: Official Python wrapper around the what3words Public API.
  name: what3words Python SDK
  slug: python-sdk
- description: Official Java wrapper around the what3words Public API for server-side JVM applications.
  name: what3words Java SDK
  slug: java-sdk
- description: Official PHP wrapper around the what3words Public API.
  name: what3words PHP SDK
  slug: php-sdk
- description: Official Swift wrapper around the what3words Public API for iOS, iPadOS, and macOS applications.
  name: what3words Swift SDK
  slug: swift-sdk
- description: Official Android wrapper around the what3words Public API for native Android applications.
  name: what3words Android SDK
  slug: android-sdk
- description: UI components for embedding what3words grids, markers, and AutoSuggest experiences in Apple Maps-based iOS and iPadOS applications.
  name: what3words Swift Map Components
  slug: swift-components-map
- description: UI component that uses the device camera to scan three-word addresses from signage, packaging, or printed materials.
  name: what3words OCR Camera Component
  slug: ocr-component
- description: Public repository hosting the OpenAPI specification, LLM files, and reference material for the what3words Public API.
  name: what3words API Docs and OpenAPI Repository
  slug: api-docs-repo
- baseURL: https://api.what3words.com/v3
  baseurl_source: declared
  description: The Autosuggest API from what3words — 1 operation(s) for autosuggest.
  name: what3words Autosuggest API
  slug: what3words-autosuggest-api
- baseURL: https://api.what3words.com/v3
  baseurl_source: declared
  description: The Available Languages API from what3words — 1 operation(s) for available languages.
  name: what3words Available Languages API
  slug: what3words-available-languages-api
- baseURL: https://api.what3words.com/v3
  baseurl_source: declared
  description: The Convert To 3wa API from what3words — 1 operation(s) for convert to 3wa.
  name: what3words Convert To 3wa API
  slug: what3words-convert-to-3wa-api
- baseURL: https://api.what3words.com/v3
  baseurl_source: declared
  description: The Convert To Coordinates API from what3words — 1 operation(s) for convert to coordinates.
  name: what3words Convert To Coordinates API
  slug: what3words-convert-to-coordinates-api
- baseURL: https://api.what3words.com/v3
  baseurl_source: declared
  description: The Grid Section API from what3words — 1 operation(s) for grid section.
  name: what3words Grid Section API
  slug: what3words-grid-section-api
artifact_total: 33
collections:
- collection_type: open
  name: what3words Public Autosuggest API
  slug: open-what3words-autosuggest-api
- collection_type: open
  name: what3words Public Autosuggest Available Languages API
  slug: open-what3words-available-languages-api
- collection_type: open
  name: what3words Public Autosuggest Convert To 3wa API
  slug: open-what3words-convert-to-3wa-api
- collection_type: open
  name: what3words Public Autosuggest Convert To Coordinates API
  slug: open-what3words-convert-to-coordinates-api
- collection_type: open
  name: what3words Public Autosuggest Grid Section API
  slug: open-what3words-grid-section-api
- collection_type: open
  name: what3words Public API
  slug: open-what3words
common:
- group: company
  title: ''
  type: Blog
  url: https://what3words.com/news
- group: operate
  title: ''
  type: IssueTracker
  url: https://github.com/what3words/what3words-api-docs/issues
- group: agent
  href: https://artifacts.apis.io/what3words/agentic-access/what3words-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/what3words-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/what3words/security/what3words-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/what3words-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/what3words/authentication/what3words-authentication.yml
  title: ''
  type: Authentication
  url: authentication/what3words-authentication.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/what3words
- group: company
  title: ''
  type: Website
  url: https://what3words.com/
- group: docs
  title: ''
  type: Documentation
  url: https://developer.what3words.com/public-api/docs
- group: build
  title: ''
  type: GitHub
  url: https://github.com/what3words
- group: commercial
  href: https://artifacts.apis.io/what3words/plans/what3words-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/what3words-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/what3words/rate-limits/what3words-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/what3words-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/what3words/finops/what3words-finops.yml
  title: ''
  type: FinOps
  url: finops/what3words-finops.yml
- group: build
  title: ''
  type: Integrations
  url: https://what3words.com/business/
created: '2026-05-23'
description: what3words has divided the world into a grid of three-metre squares and given each one a unique three-word address (e.g. ///filled.count.soap). The what3words Public API converts between three-word addresses and latitude / longitude coordinates, offers an AutoSuggest with autocorrect for voice/typing input, exposes supported languages and locale variants, and returns grid sections as GeoJSON. The API is HTTPS GET only, authenticated by API key in a query parameter or X-Api-Key header, and is wrapped by official SDKs for Swift, Android, Java, JavaScript, Python, PHP, and .NET, plus UI components for map and OCR experiences.
finops:
- has_sources: false
  method: generated
  name: what3words Finops
  primary_unit: ''
  service_category: API
  slug: what3words-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/what3words.png
layout: provider
modified: '2026-10-06'
name: what3words
nav: Providers
network: true
overview: 'what3words publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 20 APIs, including Autosuggest API, Available Languages API, Convert To 3wa API, and 17 more. Tagged areas include Geocoding, Addressing, Location, Three Word Address, and Maps.


  The what3words catalog on APIs.io includes 1 Spectral governance ruleset.


  what3words'' developer surface includes engineering blog, authentication, documentation, GitHub presence, and 9 more developer resources.'
plans:
- name: what3words Plans Pricing
  plan_count: 1
  slug: what3words-plans-pricing
random_paper: 6
rate_limits:
- limit_count: 2
  name: what3words Rate Limits
  slug: what3words-rate-limits
rules:
- authorship: generated
  effective_rule_count: 90
  extends:
  - spectral:oas
  name: what3words API Rules
  rule_count: 49
  severity_counts:
    error: 47
    hint: 0
    info: 1
    warn: 1
  slug: what3words-rules
score:
  band: emerging
  composite: 26.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.1
      facet: regulatory
      mean: 15.1
      score: 7.8
      weight: 0.15
    base: 27.32
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 26.23
  coverage:
    artifact_dirs: 16
    catalog_earned: 45.5
    catalog_earned_first_party: 0.0
    catalog_gap: 69.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 4.3
    contract_governance: 13.6
    contract_quality: 49.3
    developer_ergonomics: 23.3
    discoverability: 66.1
    operational_transparency: 9.5
  previous_composite: 26.2
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 5
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 7.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/what3words/what3words-2026-06-20T201420.png
security:
- kind: authentication
  name: what3words Authentication
  slug: what3words-authentication
  summary_line: apiKey · 2 schemes
- kind: domain-security
  name: what3words Domain Security
  slug: what3words-domain-security
  summary_line: TLSv1.3 · DMARC
slug: what3words
tags:
- Geocoding
- Addressing
- Location
- Three Word Address
- Maps
- Geospatial
website: https://what3words.com/
---
