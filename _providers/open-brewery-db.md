---
access_model:
  confidence: low
  gated: none
  gated_source:
  - onboarding
  label: Free · Open access
  onboarding: open
  pricing: free
  public: true
  source:
  - plans
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: false
    cli: na
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: na
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: na
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: verified
    mcp_tool_quality: full
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 40.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Open Brewery DB Agentic Access
  operation_count: 6
  slug: open-brewery-db-agentic-access
  summary_line: 6 operations
api_count: 1
apis:
- baseURL: https://api.openbrewerydb.org/v1
  baseurl_source: spec
  conformant_ops: 5
  description: Brewery listing, retrieval, search, autocomplete, and metadata operations.
  name: Open Brewery DB Breweries API
  slug: open-brewery-db-breweries-api
artifact_total: 16
collections:
- collection_type: open
  name: Open Brewery DB Breweries API
  slug: open-open-brewery-db-breweries-api
- collection_type: open
  name: Open Brewery DB
  slug: open-open-brewery-db
common:
- group: agent
  href: https://artifacts.apis.io/open-brewery-db/agentic-access/open-brewery-db-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/open-brewery-db-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/open-brewery-db/security/open-brewery-db-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/open-brewery-db-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.openbrewerydb.org/
- group: docs
  title: ''
  type: Documentation
  url: https://www.openbrewerydb.org/documentation
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/openbrewerydb
- group: company
  title: ''
  type: Blog
  url: https://www.openbrewerydb.org/news
- group: commercial
  title: ''
  type: Pricing
  url: https://www.openbrewerydb.org/
- group: other
  title: ''
  type: X
  url: https://bsky.app/profile/openbrewerydb.org
- group: commercial
  title: ''
  type: Plans
  url: https://raw.githubusercontent.com/api-evangelist/open-brewery-db/refs/heads/main/plans/open-brewery-db-plans-pricing.yml
- group: operate
  title: ''
  type: RateLimits
  url: https://raw.githubusercontent.com/api-evangelist/open-brewery-db/refs/heads/main/rate-limits/open-brewery-db-rate-limits.yml
- group: commercial
  title: ''
  type: FinOps
  url: https://raw.githubusercontent.com/api-evangelist/open-brewery-db/refs/heads/main/finops/open-brewery-db-finops.yml
created: '2024-11-13'
description: Open Brewery DB is a free and open-source REST API providing public information on breweries, cideries, brewpubs, and bottleshops worldwide. The database contains 11,000+ entries across 23+ countries and 212+ states and regions. No API key, authentication, or registration is required. Data includes brewery name, type, address, city, state, country, coordinates, phone, and website. The API processes over 720,000 requests per week and bulk dataset downloads are available in CSV, JSON, and SQL formats.
examples:
- key_count: 6
  name: Brewery Meta
  slug: brewery-meta
- key_count: 16
  name: Brewery Single
  slug: brewery-single
finops:
- has_sources: false
  method: generated
  name: Open Brewery DB Finops
  primary_unit: request
  service_category: API
  slug: open-brewery-db-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/open-brewery-db.png
json_schemas:
- name: BreweryMeta
  property_count: 6
  slug: brewery-meta
- name: Brewery
  property_count: 16
  slug: brewery
jsonld:
- class_count: 3
  name: Brewery Context
  property_count: 14
  slug: brewery-context
- class_count: 0
  name: Brewery Example Context
  property_count: 0
  slug: brewery-example
layout: provider
mcp_servers:
- description: Remote MCP server at api.openbrewerydb.org over HTTP; 4 tools listed.
  name: Open Brewery DB MCP Server
  slug: open-brewery-db
modified: '2026-06-13'
name: Open Brewery DB
nav: Providers
network: true
overview: 'Open Brewery DB publishes 1 API contract indexed on the [APIs.io](https://apis.io/) network: Breweries API. Tagged areas include Beer, Bottle Shops, Brew Pubs, Breweries, and Cider.


  The Open Brewery DB catalog on APIs.io includes 2 JSON-LD contexts and 1 Spectral governance ruleset.


  Open Brewery DB''s developer surface includes documentation, engineering blog, pricing, and 8 more developer resources.'
plans:
- name: Open Brewery DB Plans Pricing
  plan_count: 1
  slug: open-brewery-db-plans-pricing
random_paper: 10
rate_limits:
- limit_count: 0
  name: Open Brewery DB Rate Limits
  slug: open-brewery-db-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Open Brewery DB — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 4
  slug: open-brewery-db-jsonschema-spectral-rules
score:
  band: thin
  composite: 26.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.41
      facet: regulatory
      mean: 15.1
      score: 5.7
      weight: 0.15
    base: 28.17
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 26.76
  coverage:
    artifact_dirs: 18
    catalog_earned: 45.3
    catalog_earned_first_party: 0.0
    catalog_gap: 69.8
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 12.8
    contract_governance: 9.8
    contract_quality: 59.3
    developer_ergonomics: 11.6
    discoverability: 66.7
    operational_transparency: 4.8
  previous_composite: 26.8
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 1
    mcp: first-party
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
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/open-brewery-db/open-brewery-db-2026-06-20T190730.png
security:
- kind: domain-security
  name: Open Brewery DB Domain Security
  slug: open-brewery-db-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: open-brewery-db
tags:
- Beer
- Bottle Shops
- Brew Pubs
- Breweries
- Cider
website: https://www.openbrewerydb.org/
---
