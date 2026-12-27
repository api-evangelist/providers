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
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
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
  score: 26.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Clojars Agentic Access
  operation_count: 9
  slug: clojars-agentic-access
  summary_line: 9 operations
api_count: 1
apis:
- baseURL: https://clojars.org/api
  baseurl_source: declared
  description: Operations related to Clojars artifacts and releases
  name: Clojars Artifacts API
  slug: clojars-artifacts-api
- baseURL: https://clojars.org/api
  baseurl_source: declared
  description: Release feed and bulk data operations
  name: Clojars Feeds API
  slug: clojars-feeds-api
- baseURL: https://clojars.org/api
  baseurl_source: declared
  description: Operations related to Clojars artifact groups
  name: Clojars Groups API
  slug: clojars-groups-api
- baseURL: https://clojars.org/api
  baseurl_source: declared
  description: Search operations across the Clojars artifact index
  name: Clojars Search API
  slug: clojars-search-api
- baseURL: https://clojars.org/api
  baseurl_source: declared
  description: Operations related to Clojars user profiles and group memberships
  name: Clojars Users API
  slug: clojars-users-api
artifact_total: 25
collections:
- collection_type: open
  name: Clojars REST Artifacts API
  slug: open-clojars-artifacts-api
- collection_type: open
  name: Clojars REST Artifacts Feeds API
  slug: open-clojars-feeds-api
- collection_type: open
  name: Clojars REST Artifacts Groups API
  slug: open-clojars-groups-api
- collection_type: open
  name: Clojars REST Artifacts Search API
  slug: open-clojars-search-api
- collection_type: open
  name: Clojars REST Artifacts Users API
  slug: open-clojars-users-api
common:
- group: commercial
  href: https://artifacts.apis.io/clojars/plans/free.yml
  title: ''
  type: Plans
  url: plans/free.yml
- group: operate
  href: https://artifacts.apis.io/clojars/rate-limits/default.yml
  title: ''
  type: RateLimits
  url: rate-limits/default.yml
- group: commercial
  href: https://artifacts.apis.io/clojars/finops/overview.yml
  title: ''
  type: FinOps
  url: finops/overview.yml
- group: company
  title: ''
  type: Website
  url: https://clojars.org
- group: operate
  title: ''
  type: IssueTracker
  url: https://github.com/clojars/clojars-web/issues
- group: commercial
  title: EPL-1.0
  type: License
  url: https://github.com/clojars/clojars-web/blob/main/LICENSE
- group: agent
  href: https://artifacts.apis.io/clojars/agentic-access/clojars-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/clojars-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/clojars/security/clojars-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/clojars-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/clojars/authentication/clojars-authentication.yml
  title: ''
  type: Authentication
  url: authentication/clojars-authentication.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://clojars.statuspage.io
- group: build
  title: ''
  type: GitHubOrg
  url: https://github.com/clojars
- group: build
  title: ''
  type: GitHubRepo
  url: https://github.com/clojars/clojars-web
- group: other
  title: ''
  type: Wiki
  url: https://github.com/clojars/clojars-web/wiki
- group: other
  title: ''
  type: MavenRepository
  url: https://repo.clojars.org
- group: other
  title: ''
  type: Sponsor
  url: https://www.clojuriststogether.org/
created: '2026-06-13'
description: Clojars is a community repository for open source Clojure libraries, providing a REST API for searching artifacts, retrieving version information, accessing user and group data, and managing deployment credentials via deploy tokens.
examples:
- key_count: 9
  name: Get Artifact By Group
  slug: get-artifact-by-group
- key_count: 2
  name: Get Release Feed
  slug: get-release-feed
- key_count: 2
  name: Get User
  slug: get-user
- key_count: 2
  name: Search Artifacts
  slug: search-artifacts
finops:
- has_sources: false
  method: generated
  name: Overview
  primary_unit: ''
  service_category: ''
  slug: overview
  template: true
image: https://clojars.org/images/clojars-logo.png
json_schemas:
- name: Artifact
  property_count: 9
  slug: artifact
- name: ReleaseFeed
  property_count: 2
  slug: release-feed
- name: User
  property_count: 2
  slug: user
jsonld:
- class_count: 0
  name: context Context
  property_count: 17
  slug: context
layout: provider
modified: '2026-09-16'
name: Clojars
nav: Providers
network: true
overview: 'Clojars publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 5 APIs, including Artifacts API, Feeds API, Groups API, and 2 more. Tagged areas include Clojure, Package Registry, Artifact Repository, and Open Source.


  The Clojars catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Clojars'' developer surface includes authentication and 14 more developer resources.'
plans:
- name: Free
  plan_count: 0
  slug: free
random_paper: 30
rate_limits:
- limit_count: 4
  name: Default
  slug: default
rules:
- authorship: generated
  effective_rule_count: 6
  extends: []
  name: Clojars — jsonschema rules
  rule_count: 6
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 5
  slug: clojars-jsonschema-spectral-rules
score:
  band: emerging
  composite: 26.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.08
      facet: regulatory
      mean: 15.1
      score: 14.6
      weight: 0.15
    - against: base
      contribution: -2.9
      facet: open_source
      score: 0.0
      weight: 0.1
    base: 28.97
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 26.0
  coverage:
    artifact_dirs: 17
    catalog_earned: 43.3
    catalog_earned_first_party: 0.0
    catalog_gap: 71.8
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 9.8
    contract_quality: 60.1
    developer_ergonomics: 20.9
    discoverability: 51.8
    operational_transparency: 26.2
  open_source:
    applies: true
    score: 0.0
  previous_composite: 26.0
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
    score: 14.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/clojars/clojars-2026-06-20T174532.png
security:
- kind: authentication
  name: Clojars Authentication
  slug: clojars-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Clojars Domain Security
  slug: clojars-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: clojars
tags:
- Clojure
- Package Registry
- Artifact Repository
- Open Source
website: https://clojars.org
---
