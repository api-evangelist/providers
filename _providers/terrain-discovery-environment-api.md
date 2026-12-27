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
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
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
  score: 19.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 13
  human_in_the_loop: 1
  name: Terrain Discovery Environment API Agentic Access
  operation_count: 27
  slug: terrain-discovery-environment-api-agentic-access
  summary_line: 27 operations · 13 acting · 1 human-in-the-loop
api_count: 1
apis:
- baseURL: https://de.cyverse.org/terrain
  baseurl_source: declared
  description: Job submission, monitoring, and management
  name: Terrain Discovery Environment API Analyses API
  slug: terrain-discovery-environment-api-analyses-api
- baseURL: https://de.cyverse.org/terrain
  baseurl_source: declared
  description: Application metadata, discovery, and management
  name: Terrain Discovery Environment API Apps API
  slug: terrain-discovery-environment-api-apps-api
- baseURL: https://de.cyverse.org/terrain
  baseurl_source: declared
  description: Token and authentication management
  name: Terrain Discovery Environment API Authentication API
  slug: terrain-discovery-environment-api-authentication-api
- baseURL: https://de.cyverse.org/terrain
  baseurl_source: declared
  description: iRODS filesystem operations - browse, create, move, delete files and directories
  name: Terrain Discovery Environment API Filesystem API
  slug: terrain-discovery-environment-api-filesystem-api
- baseURL: https://de.cyverse.org/terrain
  baseurl_source: declared
  description: Permanent identifier (DOI) requests
  name: Terrain Discovery Environment API Identifiers API
  slug: terrain-discovery-environment-api-identifiers-api
- baseURL: https://de.cyverse.org/terrain
  baseurl_source: declared
  description: File and data metadata annotation
  name: Terrain Discovery Environment API Metadata API
  slug: terrain-discovery-environment-api-metadata-api
- baseURL: https://de.cyverse.org/terrain
  baseurl_source: declared
  description: User notification management
  name: Terrain Discovery Environment API Notifications API
  slug: terrain-discovery-environment-api-notifications-api
- baseURL: https://de.cyverse.org/terrain
  baseurl_source: declared
  description: Full-text search across data and apps
  name: Terrain Discovery Environment API Search API
  slug: terrain-discovery-environment-api-search-api
- baseURL: https://de.cyverse.org/terrain
  baseurl_source: declared
  description: Data sharing and permissions
  name: Terrain Discovery Environment API Sharing API
  slug: terrain-discovery-environment-api-sharing-api
artifact_total: 31
collections:
- collection_type: open
  name: Terrain Discovery Environment Analyses API
  slug: open-terrain-discovery-environment-api-analyses-api
- collection_type: open
  name: Terrain Discovery Environment Analyses Apps API
  slug: open-terrain-discovery-environment-api-apps-api
- collection_type: open
  name: Terrain Discovery Environment Analyses Authentication API
  slug: open-terrain-discovery-environment-api-authentication-api
- collection_type: open
  name: Terrain Discovery Environment Analyses Filesystem API
  slug: open-terrain-discovery-environment-api-filesystem-api
- collection_type: open
  name: Terrain Discovery Environment Analyses Identifiers API
  slug: open-terrain-discovery-environment-api-identifiers-api
- collection_type: open
  name: Terrain Discovery Environment Analyses Metadata API
  slug: open-terrain-discovery-environment-api-metadata-api
- collection_type: open
  name: Terrain Discovery Environment Analyses Notifications API
  slug: open-terrain-discovery-environment-api-notifications-api
- collection_type: open
  name: Terrain Discovery Environment Analyses Search API
  slug: open-terrain-discovery-environment-api-search-api
- collection_type: open
  name: Terrain Discovery Environment Analyses Sharing API
  slug: open-terrain-discovery-environment-api-sharing-api
- collection_type: open
  name: Terrain Discovery Environment API
  slug: open-terrain
common:
- group: commercial
  href: https://artifacts.apis.io/terrain-discovery-environment-api/plans/terrain-discovery-environment-api-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/terrain-discovery-environment-api-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/terrain-discovery-environment-api/rate-limits/terrain-discovery-environment-api-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/terrain-discovery-environment-api-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/terrain-discovery-environment-api/finops/terrain-discovery-environment-api-finops.yml
  title: ''
  type: FinOps
  url: finops/terrain-discovery-environment-api-finops.yml
- group: company
  title: ''
  type: Blog
  url: https://cyverse.org/news
- group: company
  title: ''
  type: Website
  url: https://www.cyverse.org/
- group: operate
  title: ''
  type: IssueTracker
  url: https://github.com/cyverse-de/terrain/issues
- group: operate
  title: ''
  type: Releases
  url: https://github.com/cyverse-de/terrain/releases
- group: agent
  href: https://artifacts.apis.io/terrain-discovery-environment-api/agentic-access/terrain-discovery-environment-api-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/terrain-discovery-environment-api-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/terrain-discovery-environment-api/security/terrain-discovery-environment-api-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/terrain-discovery-environment-api-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/terrain-discovery-environment-api/authentication/terrain-discovery-environment-api-authentication.yml
  title: ''
  type: Authentication
  url: authentication/terrain-discovery-environment-api-authentication.yml
- group: start
  title: CyVerse Developer Portal
  type: Portal
  url: https://cyverse.org/Science-APIs
- group: docs
  title: CyVerse Documentation
  type: Documentation
  url: https://docs.cyverse.org
- group: other
  title: Terrain GitHub Repository
  type: Repository
  url: https://github.com/cyverse-de/terrain
- group: start
  title: Discovery Environment
  type: Portal
  url: https://de.cyverse.org
- group: learn
  title: Terrain API Webinar
  type: Webinar
  url: https://cyverse.org/webinar_TerrainAPI
- group: auth
  title: Keycloak Authentication
  type: Authentication
  url: https://docs.cyverse.org/services/getting_started/
created: '2026-03-16'
description: Terrain is the primary REST API gateway for CyVerse's Discovery Environment (DE), an open-source data science workbench. Terrain validates user authentication via Keycloak/JWT and orchestrates calls to backend microservices covering filesystem operations, application management, data analysis, metadata annotation, notifications, and persistent identifier management.
examples:
- key_count: 2
  name: Terrain List Directory Example
  slug: terrain-list-directory-example
finops:
- has_sources: false
  method: generated
  name: Terrain Discovery Environment API Finops
  primary_unit: request
  service_category: API
  slug: terrain-discovery-environment-api-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/terrain-discovery-environment-api.png
json_schemas:
- name: Terrain Analysis
  property_count: 11
  slug: terrain-analysis
json_structures:
- name: Terrain Filesystem Structure
  property_count: 0
  slug: terrain-filesystem-structure
jsonld:
- class_count: 29
  name: Terrain Discovery Environment Api Context
  property_count: 0
  slug: terrain-discovery-environment-api-context
layout: provider
modified: '2026-10-06'
name: Terrain Discovery Environment API
nav: Providers
network: true
overview: 'Terrain Discovery Environment API publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 9 APIs, including Analyses API, Apps API, Authentication API, and 6 more. Tagged areas include Bioinformatics, Data Science, Life Sciences, Filesystem, and Cloud Computing.


  The Terrain Discovery Environment API catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  Terrain Discovery Environment API''s developer surface includes engineering blog, authentication, developer portal, documentation, and 12 more developer resources.'
plans:
- name: Terrain Discovery Environment API Plans Pricing
  plan_count: 3
  slug: terrain-discovery-environment-api-plans-pricing
random_paper: 35
rate_limits:
- limit_count: 5
  name: Terrain Discovery Environment API Rate Limits
  slug: terrain-discovery-environment-api-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Terrain Discovery Environment API — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 4
  slug: terrain-discovery-environment-api-jsonschema-spectral-rules
- authorship: unmarked
  effective_rule_count: 49
  extends:
  - spectral:oas
  name: Terrain Discovery Environment API — terrain rules
  rule_count: 8
  severity_counts:
    error: 1
    hint: 0
    info: 2
    warn: 5
  slug: terrain-rules
score:
  band: thin
  composite: 32.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.18
      facet: regulatory
      mean: 12.1
      score: 10.9
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 32.96
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 32.08
  coverage:
    artifact_dirs: 19
    catalog_earned: 55.5
    catalog_earned_first_party: 0.0
    catalog_gap: 59.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 13.6
    contract_quality: 61.5
    developer_ergonomics: 23.3
    discoverability: 66.1
    operational_transparency: 26.2
  previous_composite: 32.1
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 9
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 10.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/terrain-discovery-environment-api/terrain-discovery-environment-api-2026-06-20T195131.png
security:
- kind: authentication
  name: Terrain Discovery Environment API Authentication
  slug: terrain-discovery-environment-api-authentication
  summary_line: apiKey/http · 2 schemes
- kind: domain-security
  name: Terrain Discovery Environment API Domain Security
  slug: terrain-discovery-environment-api-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: terrain-discovery-environment-api
tags:
- Bioinformatics
- Data Science
- Life Sciences
- Filesystem
- Cloud Computing
- Open Source
website: https://www.cyverse.org/
---
