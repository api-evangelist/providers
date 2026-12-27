---
access_model:
  confidence: low
  label: Free
  onboarding: unknown
  pricing: free
  public: false
  source:
  - plans
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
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
    openapi_examples: documented
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 21.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 1
  human_in_the_loop: 0
  name: Radio Browser Agentic Access
  operation_count: 29
  slug: radio-browser-agentic-access
  summary_line: 29 operations · 1 acting
api_count: 1
apis:
- baseURL: https://de1.api.radio-browser.info
  baseurl_source: declared
  conformant_ops: 6
  description: Aggregated counts of countries, languages, tags, codecs, and states.
  name: Radio Browser Categories API
  slug: radio-browser-categories-api
- baseURL: https://de1.api.radio-browser.info
  baseurl_source: declared
  conformant_ops: 2
  description: Click counting, voting, and station submission.
  name: Radio Browser Interactions API
  slug: radio-browser-interactions-api
- baseURL: https://de1.api.radio-browser.info
  baseurl_source: declared
  conformant_ops: 3
  description: Server stats, mirror discovery, and configuration.
  name: Radio Browser Service API
  slug: radio-browser-service-api
- baseURL: https://de1.api.radio-browser.info
  baseurl_source: declared
  conformant_ops: 0
  description: Browse, search, and list radio stations.
  name: Radio Browser Stations API
  slug: radio-browser-stations-api
artifact_total: 45
collections:
- collection_type: open
  name: Radio Browser Categories API
  slug: open-radio-browser-categories-api
- collection_type: open
  name: Radio Browser Categories Interactions API
  slug: open-radio-browser-interactions-api
- collection_type: open
  name: Radio Browser Categories Service API
  slug: open-radio-browser-service-api
- collection_type: open
  name: Radio Browser Categories Stations API
  slug: open-radio-browser-stations-api
- collection_type: open
  name: Radio Browser API
  slug: open-radio-browser
common:
- group: agent
  href: https://artifacts.apis.io/radio-browser/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/radio-browser/rules/radio-browser-rules.yml
  title: ''
  type: Spectral
  url: rules/radio-browser-rules.yml
- group: design
  href: https://artifacts.apis.io/radio-browser/rules/radio-browser-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/radio-browser-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/radio-browser/data-model/radio-browser-data-model.yml
  title: ''
  type: DataModel
  url: data-model/radio-browser-data-model.yml
- group: design
  href: https://artifacts.apis.io/radio-browser/conformance/radio-browser-conformance.yml
  title: ''
  type: Conformance
  url: conformance/radio-browser-conformance.yml
- group: other
  href: https://artifacts.apis.io/radio-browser/hosts/radio-browser-hosts.yml
  title: ''
  type: Hosts
  url: hosts/radio-browser-hosts.yml
- group: other
  href: https://artifacts.apis.io/radio-browser/vendors/radio-browser-vendors.yml
  title: ''
  type: Vendors
  url: vendors/radio-browser-vendors.yml
- group: build
  href: https://artifacts.apis.io/radio-browser/packages/radio-browser-packages.yml
  title: ''
  type: Packages
  url: packages/radio-browser-packages.yml
- group: company
  title: ''
  type: Blog
  url: https://www.radio-browser.info/blog/
- group: operate
  title: ''
  type: IssueTracker
  url: https://github.com/segler-alex/radiobrowser-api-rust/issues
- group: operate
  title: ''
  type: Releases
  url: https://github.com/segler-alex/radiobrowser-api-rust/releases
- group: build
  title: ''
  type: CodeOfConduct
  url: https://github.com/segler-alex/radiobrowser-api-rust/blob/master/CODE_OF_CONDUCT.md
- group: agent
  href: https://artifacts.apis.io/radio-browser/agentic-access/radio-browser-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/radio-browser-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/radio-browser/security/radio-browser-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/radio-browser-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.radio-browser.info/
- group: docs
  title: ''
  type: Documentation
  url: https://api.radio-browser.info/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.radio-browser.info/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/segler-alex
- group: build
  title: ''
  type: GitHubRepository
  url: https://github.com/segler-alex/radiobrowser-api-rust
- group: build
  title: ''
  type: SourceCode
  url: https://gitlab.com/radiobrowser/radiobrowser-api-rust
- group: other
  title: ''
  type: HelmCharts
  url: https://gitlab.com/radiobrowser/helm-charts
- group: commercial
  title: ''
  type: License
  url: https://www.gnu.org/licenses/agpl-3.0.html
- group: design
  href: https://artifacts.apis.io/radio-browser/rules/radio-browser-rules.yml
  title: ''
  type: SpectralRules
  url: rules/radio-browser-rules.yml
- group: design
  href: https://artifacts.apis.io/radio-browser/vocabulary/radio-browser-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/radio-browser-vocabulary.yml
- group: commercial
  href: https://artifacts.apis.io/radio-browser/plans/radio-browser-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/radio-browser-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/radio-browser/rate-limits/radio-browser-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/radio-browser-rate-limits.yml
- group: other
  title: ''
  type: PublicAPIsListing
  url: https://github.com/public-apis/public-apis
- group: build
  title: ''
  type: SDKs
  url: https://github.com/ivandotv/radio-browser-api
- group: build
  title: ''
  type: SDKs
  url: https://github.com/andreztz/pyradios
- group: build
  title: ''
  type: SDKs
  url: https://github.com/sfuhrm/radiobrowser4j
- group: build
  title: ''
  type: SDKs
  url: https://github.com/nepodev/radio-browser
- group: build
  title: ''
  type: SDKs
  url: https://github.com/tomassasovsky/radio-browser-api.dart
- group: build
  title: ''
  type: SDKs
  url: https://github.com/adinan-cenci/radio-browser
- group: build
  title: ''
  type: SDKs
  url: https://hexdocs.pm/radio_browser/
coverage:
  checked: '2026-12-10'
  detail: Provider documentation is HTML without a machine‑readable spec.
  evidence:
  - status: 200
    url: https://api.radio-browser.info/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-05-28'
description: Radio Browser is a free, community-driven directory of internet radio stations. The project publishes a public REST API exposing the full catalog of stations along with category aggregates (countries, states, languages, tags, codecs), click counting, voting, and station submission. Mirrors are discovered through a round-robin DNS pool (all.api.radio-browser.info) and the canonical server software (radiobrowser-api-rust) is released under AGPL-3.0, so anyone can self-host an additional mirror.
examples:
- key_count: 5
  name: Radio Browser Click Station Example
  slug: radio-browser-click-station-example
- key_count: 10
  name: Radio Browser Get Stats Example
  slug: radio-browser-get-stats-example
- key_count: 2
  name: Radio Browser Vote Station Example
  slug: radio-browser-vote-station-example
features:
- description: Servers discovered via DNS resolution of all.api.radio-browser.info; clients pick a healthy mirror and fall back as needed.
  name: Round-Robin Mirror Pool
- description: JSON, XML, CSV, M3U, PLS, XSPF, and TTL output for nearly every read endpoint.
  name: Multiple Response Formats
- description: List stations by country, country code, state, language, tag, or codec with station counts per facet.
  name: Faceted Browse
- description: Stations are automatically pinged to verify their stream is reachable; results power lastcheckok and broken-station endpoints.
  name: Continuous Stream Health Checks
- description: Anyone can submit a station via POST /json/add; clicks and votes feed station popularity rankings.
  name: Community Curation
- description: The radiobrowser-api-rust server is open source; operators can self-host an additional mirror.
  name: Open Source Server (AGPL-3.0)
- description: Stations carry optional geo_lat/geo_long for map-based discovery.
  name: Geo Coordinates
- description: Each mirror exposes /metrics in Prometheus exposition format for operational observability.
  name: Prometheus Metrics
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/radio-browser.png
integrations:
- description: Multiple custom components and the built-in Radio Browser integration use the API for station selection.
  name: Home Assistant
- description: Media player extensions consume the API to populate radio station catalogs.
  name: VLC / Media Players
- description: Operators run radiobrowser-api-rust to add to the all.api.radio-browser.info pool.
  name: Self-Hosted Mirrors
- description: Listed in public-apis/public-apis under the Music category.
  name: Public APIs Directory
json_schemas:
- name: Category
  property_count: 4
  slug: radio-browser-category
- name: Station
  property_count: 37
  slug: radio-browser-station
- name: ServiceStats
  property_count: 10
  slug: radio-browser-stats
json_structures:
- name: Radio Browser Category Structure
  property_count: 4
  slug: radio-browser-category-structure
- name: Radio Browser Station Structure
  property_count: 24
  slug: radio-browser-station-structure
jsonld:
- class_count: 24
  name: Radio Browser Context
  property_count: 3
  slug: radio-browser-context
layout: provider
modified: '2026-10-06'
name: Radio Browser
nav: Providers
network: true
overview: 'Radio Browser publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 4 APIs, including Categories API, Interactions API, Service API, and 1 more. Tagged areas include Music, Radio, Streaming, Open Source, and Open Data.


  The Radio Browser catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  Radio Browser''s developer surface includes engineering blog, documentation, API reference, and 31 more developer resources.'
plans:
- name: Radio Browser Plans Pricing
  plan_count: 1
  slug: radio-browser-plans-pricing
random_paper: 24
rate_limits:
- limit_count: 3
  name: Radio Browser Rate Limits
  slug: radio-browser-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Radio Browser — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 4
  slug: radio-browser-jsonschema-spectral-rules
- authorship: unmarked
  effective_rule_count: 48
  extends:
  - spectral:oas
  name: Radio Browser API Rules
  rule_count: 7
  severity_counts:
    error: 2
    hint: 0
    info: 1
    warn: 4
  slug: radio-browser-rules
score:
  band: developing
  composite: 39.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.26
      facet: regulatory
      mean: 13.3
      score: 11.6
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 40.4
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 39.44
  coverage:
    artifact_dirs: 28
    catalog_earned: 68.0
    catalog_earned_first_party: 0.0
    catalog_gap: 47.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 4.3
    contract_governance: 31.8
    contract_quality: 60.6
    developer_ergonomics: 52.8
    discoverability: 66.1
    operational_transparency: 26.2
  previous_composite: 39.4
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 4
    mcp: unknown
    skills: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Government & Public Sector
    regime_id: government
    score: 11.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/radio-browser/radio-browser-2026-06-20T192514.png
security:
- kind: domain-security
  name: Radio Browser Domain Security
  slug: radio-browser-domain-security
  summary_line: TLSv1.3 · HSTS
skill_count: 1
skills:
- name: get-stations
  slug: radio-browser-get-stations
  url: https://artifacts.apis.io/radio-browser/skills/radio-browser-get-stations.md
slug: radio-browser
solutions:
- description: The free, hosted, AGPL-licensed Radio Browser mirror network — the default for most apps.
  name: Hosted Community API
- description: Run radiobrowser-api-rust on your own infrastructure for guaranteed throughput, isolated data, or private catalogs.
  name: Self-Hosted Mirror
tags:
- Music
- Radio
- Streaming
- Open Source
- Open Data
- Community
- Public APIs
- AGPL
use_cases:
- description: Power desktop, mobile, and web players that let users browse the directory and play streams.
  name: Internet Radio Player Apps
- description: Back Alexa/Google/Home Assistant skills that play "play jazz radio from France" requests by searching the directory.
  name: Voice Assistant Skills
- description: Embedded firmware (e.g. AirMusic, Hama, internet radio hardware) ships Radio Browser as a station source.
  name: Smart Speaker Integrations
- description: Researchers analyze the catalog to study global radio programming, language distribution, and genre tagging.
  name: Music Discovery Research
- description: Use the /json/checks data to build dashboards showing global radio stream uptime.
  name: Streaming Health Dashboards
- description: Editors use vote/click data to surface trending stations by country, language, or genre.
  name: Editorial Curation
website: https://www.radio-browser.info/
---
