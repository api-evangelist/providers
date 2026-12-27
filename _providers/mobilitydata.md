---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: true
    dry_run_mode: true
    dynamic_client_registration: true
    error_semantics: derived
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 39.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 22
  human_in_the_loop: 3
  name: MobilityData Agentic Access
  operation_count: 47
  slug: mobilitydata-agentic-access
  summary_line: 47 operations · 22 acting · 3 human-in-the-loop
api_count: 1
apis:
- baseURL: https://api.mobilitydata.org
  baseurl_source: declared
  description: Per-feed configuration overrides. Keys are registered in a catalog by database migrations, because each one is read by code; these endpoints only read the catalog and set, replace or remove a feed's o
  name: MobilityData Config API
  slug: mobilitydata-config-api
- baseURL: https://api.mobilitydata.org
  baseurl_source: declared
  description: Early access programs (e.g. a Summit or GBFS validator beta) grant feature flags in bulk, including to members who have never signed in. This is the only enrollment path — there is no self-service joi
  name: MobilityData Early Access API
  slug: mobilitydata-early-access-api
- baseURL: https://api.mobilitydata.org
  baseurl_source: declared
  description: Licenses of the Mobility Database
  name: MobilityData Licenses API
  slug: mobilitydata-licenses-api
- baseURL: https://api.mobilitydata.org
  baseurl_source: declared
  description: 'Read-only views of the notification system: queued events, delivery logs, user subscriptions, and the API announcements sync with Brevo.'
  name: MobilityData Notifications API
  slug: mobilitydata-notifications-api
- baseURL: https://api.mobilitydata.org
  baseurl_source: declared
  description: Mobility Database Operations
  name: MobilityData Operations API
  slug: mobilitydata-operations-api
- baseURL: https://api.mobilitydata.org
  baseurl_source: declared
  description: On-demand Parquet renderings of GTFS datasets. A dataset is converted once into one Parquet file per GTFS table, published publicly with a manifest describing the set, and served over HTTP range reque
  name: MobilityData Parquet API
  slug: mobilitydata-parquet-api
- baseURL: https://api.mobilitydata.org
  baseurl_source: declared
  description: User and feature flag management
  name: MobilityData Users API
  slug: mobilitydata-users-api
artifact_total: 23
common:
- group: other
  href: https://artifacts.apis.io/mobilitydata/capabilities/mobilitydata-capability-edges.yml
  title: MobilityData Business Capability Map
  type: CapabilityMap
  url: capabilities/mobilitydata-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/mobilitydata/agentic-access/mobilitydata-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/mobilitydata-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/mobilitydata/rules/mobilitydata-rules.yml
  title: ''
  type: Spectral
  url: rules/mobilitydata-rules.yml
- group: design
  href: https://artifacts.apis.io/mobilitydata/json-ld/mobilitydata-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/mobilitydata-context.jsonld
- group: design
  href: https://artifacts.apis.io/mobilitydata/vocabulary/mobilitydata-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/mobilitydata-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/mobilitydata/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/mobilitydata/data-model/mobilitydata-data-model.yml
  title: ''
  type: DataModel
  url: data-model/mobilitydata-data-model.yml
- group: design
  href: https://artifacts.apis.io/mobilitydata/errors/mobilitydata-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/mobilitydata-problem-types.yml
- group: design
  href: https://artifacts.apis.io/mobilitydata/conformance/mobilitydata-conformance.yml
  title: ''
  type: Conformance
  url: conformance/mobilitydata-conformance.yml
- group: agent
  href: https://artifacts.apis.io/mobilitydata/well-known/mobilitydata-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/mobilitydata-well-known.yml
- group: other
  href: https://artifacts.apis.io/mobilitydata/hosts/mobilitydata-hosts.yml
  title: ''
  type: Hosts
  url: hosts/mobilitydata-hosts.yml
- group: other
  href: https://artifacts.apis.io/mobilitydata/vendors/mobilitydata-vendors.yml
  title: ''
  type: Vendors
  url: vendors/mobilitydata-vendors.yml
- group: company
  title: ''
  type: Newsroom
  url: https://mobilitydata.org/news/
- group: other
  title: ''
  type: Leadership
  url: https://mobilitydata.org/team/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.mobilitydata.org/
- group: auth
  href: https://artifacts.apis.io/mobilitydata/authentication/mobilitydata-authentication.yml
  title: ''
  type: Authentication
  url: authentication/mobilitydata-authentication.yml
- group: auth
  href: https://artifacts.apis.io/mobilitydata/security/mobilitydata-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/mobilitydata-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://mobilitydata.org/
- group: company
  title: ''
  type: Blog
  url: https://mobilitydata.org/category/blog-post/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://mobilitydata.org/privacy-policy/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/MobilityData
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/mobilitydata/
created: '2026-11-16'
description: MobilityData is a non‑profit organization dedicated to improving mobility data standards and facilitating data exchange among public agencies, cities, and private companies. It develops open‑source tools, provides training, documentation, and hosts events such as the International Mobility Data Summit. By fostering collaboration and offering open standards like GTFS and GBFS, MobilityData aims to enable reliable travel directions and better transportation planning worldwide.
image: https://mobilitydata.org/wp-content/uploads/2021/04/transit-station-busy-london-scaled.jpg
json_schemas:
- name: GtfsFeedDownloadDebugResponse
  property_count: 18
  slug: mobilitydata-gtfs-feed-download-debug-response
- name: OperationCreateRequestGtfsFeed
  property_count: 14
  slug: mobilitydata-operation-create-request-gtfs-feed
- name: OperationCreateRequestGtfsRtFeed
  property_count: 16
  slug: mobilitydata-operation-create-request-gtfs-rt-feed
- name: ParquetDatasetState
  property_count: 10
  slug: mobilitydata-parquet-dataset-state
- name: UpdateRequestGtfsFeed
  property_count: 13
  slug: mobilitydata-update-request-gtfs-feed
- name: UpdateRequestGtfsRtFeed
  property_count: 15
  slug: mobilitydata-update-request-gtfs-rt-feed
jsonld:
- class_count: 91
  name: Mobilitydata Context
  property_count: 280
  slug: mobilitydata-context
layout: provider
modified: '2026-11-16'
name: MobilityData
nav: Providers
network: true
overview: 'MobilityData publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 7 APIs, including Config API, Early Access API, Licenses API, and 4 more. Tagged areas include Mobility, Data Standards, Open Source, Non-Profit, and Transportation.


  The MobilityData catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  MobilityData''s developer surface includes documentation, authentication, engineering blog, and 19 more developer resources.'
random_paper: 3
rules:
- authorship: generated
  effective_rule_count: 107
  extends:
  - spectral:oas
  name: MobilityData API Rules
  rule_count: 66
  severity_counts:
    error: 54
    hint: 0
    info: 5
    warn: 7
  slug: mobilitydata-rules
score:
  band: thin
  composite: 34.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.64
      facet: regulatory
      mean: 15.1
      score: 19.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 34.5
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 34.44
  coverage:
    artifact_dirs: 22
    catalog_earned: 62.8
    catalog_earned_first_party: 0.0
    catalog_gap: 52.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 22.0
    contract_quality: 70.3
    developer_ergonomics: 25.0
    discoverability: 69.6
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 34.4
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 7
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 19.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: MobilityData Authentication
  slug: mobilitydata-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: MobilityData Domain Security
  slug: mobilitydata-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
skill_count: 5
skills:
- name: mobilitydata-create-and-check-gtfs-feed
  slug: mobilitydata-create-and-check-gtfs-feed
  url: https://artifacts.apis.io/mobilitydata/skills/mobilitydata-create-and-check-gtfs-feed.md
- name: mobilitydata-create-program-and-report
  slug: mobilitydata-create-program-and-report
  url: https://artifacts.apis.io/mobilitydata/skills/mobilitydata-create-program-and-report.md
- name: mobilitydata-licenses-workflow
  slug: mobilitydata-licenses-workflow
  url: https://artifacts.apis.io/mobilitydata/skills/mobilitydata-licenses-workflow.md
- name: mobilitydata-manage-user-feature-flags
  slug: mobilitydata-manage-user-feature-flags
  url: https://artifacts.apis.io/mobilitydata/skills/mobilitydata-manage-user-feature-flags.md
- name: mobilitydata-notifications-list-and-retrieve
  slug: mobilitydata-notifications-list-and-retrieve
  url: https://artifacts.apis.io/mobilitydata/skills/mobilitydata-notifications-list-and-retrieve.md
slug: mobilitydata
tags:
- Mobility
- Data Standards
- Open Source
- Non-Profit
- Transportation
website: https://mobilitydata.org/
---
