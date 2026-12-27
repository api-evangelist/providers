---
access_model:
  confidence: low
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Open access
  onboarding: open
  pricing: freemium
  public: true
  source:
  - plans
  trial: false
  try_now: true
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: false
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
  score: 18.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Public APIs Agentic Access
  operation_count: 4
  slug: public-apis-agentic-access
  summary_line: 4 operations
api_count: 1
apis:
- description: A collective list of free APIs organized by category including Animals, Finance, Weather, Geocoding, Government, Health, Machine Learning, Sports, and 40+ more categories for developers to discover an
  name: Public APIs Directory
  slug: public-apis-directory
- baseURL: https://api.publicapis.org
  baseurl_source: declared
  description: Endpoints for category metadata.
  name: Public APIs Categories API
  slug: public-apis-categories-api
- baseURL: https://api.publicapis.org
  baseurl_source: declared
  description: Endpoints for listing API directory entries.
  name: Public APIs Entries API
  slug: public-apis-entries-api
- baseURL: https://api.publicapis.org
  baseurl_source: declared
  description: Service health check.
  name: Public APIs Health API
  slug: public-apis-health-api
artifact_total: 15
collections:
- collection_type: open
  name: Public APIs Categories API
  slug: open-public-apis-categories-api
- collection_type: open
  name: Public APIs Categories Entries API
  slug: open-public-apis-entries-api
- collection_type: open
  name: Public APIs Categories Health API
  slug: open-public-apis-health-api
- collection_type: open
  name: Public APIs API
  slug: open-public-apis
common:
- group: company
  title: ''
  type: Website
  url: https://github.com/public-apis/public-apis
- group: design
  href: https://artifacts.apis.io/public-apis/rules/public-apis-rules.yml
  title: ''
  type: Spectral
  url: rules/public-apis-rules.yml
- group: design
  href: https://artifacts.apis.io/public-apis/json-ld/public-apis-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/public-apis-context.jsonld
- group: design
  href: https://artifacts.apis.io/public-apis/vocabulary/public-apis-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/public-apis-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/public-apis/data-model/public-apis-data-model.yml
  title: ''
  type: DataModel
  url: data-model/public-apis-data-model.yml
- group: design
  href: https://artifacts.apis.io/public-apis/conformance/public-apis-conformance.yml
  title: ''
  type: Conformance
  url: conformance/public-apis-conformance.yml
- group: other
  href: https://artifacts.apis.io/public-apis/hosts/public-apis-hosts.yml
  title: ''
  type: Hosts
  url: hosts/public-apis-hosts.yml
- group: commercial
  href: https://artifacts.apis.io/public-apis/plans/public-apis-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/public-apis-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/public-apis/rate-limits/public-apis-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/public-apis-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/public-apis/finops/public-apis-finops.yml
  title: ''
  type: FinOps
  url: finops/public-apis-finops.yml
- group: operate
  title: ''
  type: IssueTracker
  url: https://github.com/public-apis/public-apis/issues
- group: docs
  title: ''
  type: ContributionGuide
  url: https://github.com/public-apis/public-apis/blob/master/CONTRIBUTING.md
- group: agent
  href: https://artifacts.apis.io/public-apis/agentic-access/public-apis-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/public-apis-agentic-access.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/public-apis
- group: docs
  title: ''
  type: Contributing Guide
  url: https://github.com/public-apis/public-apis/blob/master/CONTRIBUTING.md
- group: commercial
  title: ''
  type: License
  url: https://github.com/public-apis/public-apis/blob/master/LICENSE
- group: commercial
  href: https://artifacts.apis.io/public-apis/data-license/public-apis-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/public-apis-data-license.yml
coverage:
  checked: '2026-12-10'
  detail: The public-apis project is a curated list of APIs, not a software service exposing its own API.
  evidence:
  - status: 200
    url: https://github.com/public-apis/public-apis
  reason: not-a-software-company
  state: none
created: '2026-03-26'
description: Public APIs is a community-curated collective list of over 1,400 free APIs organized across 50+ categories, maintained by contributors and the team at APILayer. It is one of the most popular open-source projects on GitHub with over 400k stars. A companion REST API (davemachado/public-api) exposes the directory data programmatically over HTTPS with no authentication.
finops:
- has_sources: false
  method: generated
  name: Public APIs Finops
  primary_unit: request
  service_category: API
  slug: public-apis-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/public-apis.png
json_schemas:
- name: EntriesResponse
  property_count: 2
  slug: public-apis-entries-response
jsonld:
- class_count: 2
  name: Public Apis Context
  property_count: 9
  slug: public-apis-context
layout: provider
modified: '2026-05-19'
name: Public APIs
nav: Providers
network: true
overview: 'Public APIs publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 4 APIs, including Categories API, Entries API, Health API, and 1 more. Tagged areas include API Aggregation, API Directory, API Discovery, Free APIs, and Open Source.


  The Public APIs catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.'
plans:
- name: Public APIs Plans Pricing
  plan_count: 3
  slug: public-apis-plans-pricing
random_paper: 33
rate_limits:
- limit_count: 5
  name: Public APIs Rate Limits
  slug: public-apis-rate-limits
rules:
- authorship: generated
  effective_rule_count: 88
  extends:
  - spectral:oas
  name: Public APIs API Rules
  rule_count: 47
  severity_counts:
    error: 45
    hint: 0
    info: 1
    warn: 1
  slug: public-apis-rules
score:
  band: emerging
  composite: 25.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.53
      facet: regulatory
      mean: 15.1
      score: 4.9
      weight: 0.15
    - against: base
      contribution: -0.21
      facet: open_source
      score: 25.0
      weight: 0.1
    base: 27.1
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 25.36
  coverage:
    artifact_dirs: 24
    catalog_earned: 54.2
    catalog_earned_first_party: 0.0
    catalog_gap: 60.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 22.0
    contract_quality: 51.7
    developer_ergonomics: 9.3
    discoverability: 64.3
    operational_transparency: 11.9
  open_source:
    applies: true
    score: 25.0
  previous_composite: 25.4
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 3
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 4.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/public-apis/public-apis-2026-06-20T192252.png
slug: public-apis
tags:
- API Aggregation
- API Directory
- API Discovery
- Free APIs
- Open Source
---
