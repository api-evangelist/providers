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
  band: agent-ready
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
    error_semantics: verified
    event_surface_described: verified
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
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 31.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 9
  human_in_the_loop: 0
  name: RubyGems Agentic Access
  operation_count: 28
  slug: rubygems-agentic-access
  summary_line: 28 operations · 9 acting
api_count: 1
apis:
- description: The RubyGems Gems API (v1) provides endpoints for retrieving gem metadata, listing owned gems, submitting new gems, yanking gem versions, managing gem ownership, retrieving user profiles, querying gem
  name: RubyGems Gems API
  slug: gems-api
- description: The RubyGems Downloads API provides download count statistics for gems and individual gem versions hosted on RubyGems.org.
  name: RubyGems Downloads API
  slug: downloads-api
- description: The RubyGems Search API allows developers to search for gems by matching a query string against gem names and descriptions. Returns paginated results of active gems.
  name: RubyGems Search API
  slug: search-api
- description: The RubyGems Activity API provides activity feeds of the most recently added and most recently updated gems on RubyGems.org, useful for monitoring new releases and tracking ecosystem changes.
  name: RubyGems Activity API
  slug: activity-api
- description: The RubyGems Webhooks API enables webhook subscriptions that fire when gems are pushed to RubyGems.org. Webhooks can be scoped to a specific gem or applied globally using a wildcard. Includes test-fir
  name: RubyGems Webhooks API
  slug: webhooks-api
- baseURL: https://rubygems.org/api/v1
  baseurl_source: declared
  description: Endpoints for querying gem dependency information.
  name: RubyGems Dependencies API
  slug: rubygems-dependencies-api
- baseURL: https://rubygems.org/api/v1
  baseurl_source: declared
  description: Endpoints for managing gem ownership, including listing owners, adding and removing owners, and listing gems by owner.
  name: RubyGems Owners API
  slug: rubygems-owners-api
- baseURL: https://rubygems.org/api/v1
  baseurl_source: declared
  description: Endpoints for retrieving user profile information from RubyGems.org.
  name: RubyGems Profiles API
  slug: rubygems-profiles-api
- baseURL: https://rubygems.org/api/v2
  baseurl_source: contract
  description: Endpoints for querying detailed version information for specific gem versions, including metadata, dependencies, checksums, and platform-specific builds.
  name: RubyGems Versions API
  slug: rubygems-versions-api
artifact_total: 34
asyncapis:
- description: The RubyGems webhook event system delivers HTTP POST notifications when gems are pushed to RubyGems.org. Webhook subscribers receive a JSON payload containing the full gem metadata whenever a new vers
  name: RubyGems Webhook Events
  slug: rubygems-webhooks-asyncapi
collections:
- collection_type: open
  name: RubyGems Activity API
  slug: open-rubygems-activity-api
- collection_type: open
  name: RubyGems API V2
  slug: open-rubygems-api-v2
- collection_type: open
  name: RubyGems Activity Dependencies API
  slug: open-rubygems-dependencies-api
- collection_type: open
  name: RubyGems Activity Downloads API
  slug: open-rubygems-downloads-api
- collection_type: open
  name: RubyGems Activity Gems API
  slug: open-rubygems-gems-api
- collection_type: open
  name: RubyGems Activity Owners API
  slug: open-rubygems-owners-api
- collection_type: open
  name: RubyGems Activity Profiles API
  slug: open-rubygems-profiles-api
- collection_type: open
  name: RubyGems Activity Search API
  slug: open-rubygems-search-api
- collection_type: open
  name: RubyGems Activity Versions API
  slug: open-rubygems-versions-api
- collection_type: open
  name: RubyGems Activity Webhooks API
  slug: open-rubygems-webhooks-api
common:
- group: commercial
  href: https://artifacts.apis.io/rubygems/plans/rubygems-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/rubygems-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/rubygems/rate-limits/rubygems-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/rubygems-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/rubygems/finops/rubygems-finops.yml
  title: ''
  type: FinOps
  url: finops/rubygems-finops.yml
- group: other
  href: https://artifacts.apis.io/rubygems/capabilities/rubygems-capability-edges.yml
  title: RubyGems Business Capability Map
  type: CapabilityMap
  url: capabilities/rubygems-capability-edges.yml
- group: company
  title: ''
  type: Website
  url: https://www.rubygems.org/
- group: agent
  href: https://artifacts.apis.io/rubygems/agentic-access/rubygems-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/rubygems-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/rubygems/security/rubygems-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/rubygems-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/rubygems/authentication/rubygems-authentication.yml
  title: ''
  type: Authentication
  url: authentication/rubygems-authentication.yml
- group: start
  title: ''
  type: Portal
  url: https://rubygems.org/
- group: docs
  title: ''
  type: Documentation
  url: https://guides.rubygems.org/
- group: auth
  title: ''
  type: Authentication
  url: https://guides.rubygems.org/api-key-scopes/
- group: build
  title: ''
  type: GitHub
  url: https://github.com/rubygems/rubygems.org
- group: operate
  title: ''
  type: StatusPage
  url: https://status.rubygems.org/
- group: company
  title: ''
  type: Blog
  url: https://blog.rubygems.org/
- group: agent
  title: ''
  type: LlmsText
  url: https://blog.rubygems.org/llms.txt
created: '2025-01-01'
description: RubyGems.org is the Ruby community's primary gem hosting service, providing the infrastructure for publishing, discovering, and installing Ruby gems. The RubyGems API enables programmatic access to gem metadata, version information, download statistics, search, owner management, webhooks, and the compact index used by Bundler for dependency resolution. RubyGems.org hosts over 160,000 gems with billions of total downloads.
examples:
- key_count: 2
  name: RubyGems Get Gem Info Example
  slug: rubygems-get-gem-info-example
- key_count: 2
  name: RubyGems Search Gems Example
  slug: rubygems-search-gems-example
finops:
- has_sources: true
  method: generated
  name: RubyGems Finops
  primary_unit: ''
  service_category: Developer Tools / Package Registry
  slug: rubygems-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/rubygems.png
json_schemas:
- name: RubyGems Gem
  property_count: 23
  slug: rubygems-gem
json_structures:
- name: RubyGems Structure
  property_count: 0
  slug: rubygems-structure
jsonld:
- class_count: 0
  name: Rubygems Context
  property_count: 5
  slug: rubygems-context
layout: provider
modified: '2026-05-19'
name: RubyGems
nav: Providers
network: true
overview: 'RubyGems publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 9 APIs, including Gems API, Downloads API, Search API, and 6 more. Tagged areas include Ruby, Package Manager, Open Source, and Developer Tools.


  The RubyGems catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 3 Spectral governance rulesets.


  RubyGems'' developer surface includes authentication, developer portal, documentation, GitHub presence, engineering blog, and 10 more developer resources.'
plans:
- name: RubyGems Plans Pricing
  plan_count: 1
  slug: rubygems-plans-pricing
random_paper: 38
rate_limits:
- limit_count: 6
  name: RubyGems Rate Limits
  slug: rubygems-rate-limits
rules:
- authorship: generated
  effective_rule_count: 30
  extends:
  - spectral:asyncapi
  name: RubyGems — asyncapi rules
  rule_count: 3
  severity_counts:
    error: 1
    hint: 0
    info: 0
    warn: 2
  slug: rubygems-asyncapi-spectral-rules
- authorship: generated
  effective_rule_count: 6
  extends: []
  name: RubyGems — jsonschema rules
  rule_count: 6
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 5
  slug: rubygems-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 57
  extends:
  - spectral:oas
  name: RubyGems API Rules
  rule_count: 16
  severity_counts:
    error: 2
    hint: 0
    info: 1
    warn: 13
  slug: rubygems-spectral-rules
score:
  band: thin
  composite: 33.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.24
      facet: regulatory
      mean: 15.1
      score: 13.5
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 34.75
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 33.8
  coverage:
    artifact_dirs: 25
    catalog_earned: 46.5
    catalog_earned_first_party: 0.0
    catalog_gap: 68.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 4.3
    contract_governance: 13.6
    contract_quality: 61.1
    developer_ergonomics: 32.6
    discoverability: 64.3
    operational_transparency: 31.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 33.8
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 9
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 13.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/rubygems/rubygems-2026-06-20T193246.png
security:
- kind: authentication
  name: RubyGems Authentication
  slug: rubygems-authentication
  summary_line: apiKey/http · 2 schemes
- kind: domain-security
  name: RubyGems Domain Security
  slug: rubygems-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: rubygems
tags:
- Ruby
- Package Manager
- Open Source
- Developer Tools
website: https://www.rubygems.org/
---
