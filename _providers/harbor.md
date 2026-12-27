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
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 43.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 6
  human_in_the_loop: 0
  name: Harbor Agentic Access
  operation_count: 13
  slug: harbor-agentic-access
  summary_line: 13 operations · 6 acting
api_count: 1
apis:
- baseURL: https://api.harbor.gg/v1
  baseurl_source: spec
  description: Operations for managing challenges that members complete to earn points and rewards.
  name: Harbor Challenges API
  slug: harbor-challenges-api
- baseURL: https://api.harbor.gg/v1
  baseurl_source: spec
  description: Operations for managing community configuration and settings.
  name: Harbor Communities API
  slug: harbor-communities-api
- baseURL: https://api.harbor.gg/v1
  baseurl_source: spec
  description: Operations for retrieving leaderboard rankings of community members by points or other engagement metrics.
  name: Harbor Leaderboards API
  slug: harbor-leaderboards-api
- baseURL: https://api.harbor.gg/v1
  baseurl_source: spec
  description: Operations for managing community members, their profiles, point balances, and tier status.
  name: Harbor Members API
  slug: harbor-members-api
- baseURL: https://api.harbor.gg/v1
  baseurl_source: spec
  description: Operations for managing reward redemption requests from members.
  name: Harbor Redemptions API
  slug: harbor-redemptions-api
- baseURL: https://api.harbor.gg/v1
  baseurl_source: spec
  description: Operations for managing the rewards catalog that members can redeem with earned points.
  name: Harbor Rewards API
  slug: harbor-rewards-api
artifact_total: 24
collections:
- collection_type: open
  name: Harbor Challenges API
  slug: open-harbor-challenges-api
- collection_type: open
  name: Harbor Challenges Communities API
  slug: open-harbor-communities-api
- collection_type: open
  name: Harbor Challenges Leaderboards API
  slug: open-harbor-leaderboards-api
- collection_type: open
  name: Harbor Challenges Members API
  slug: open-harbor-members-api
- collection_type: open
  name: Harbor Challenges Redemptions API
  slug: open-harbor-redemptions-api
- collection_type: open
  name: Harbor Challenges Rewards API
  slug: open-harbor-rewards-api
- collection_type: open
  name: Harbor API
  slug: open-harbor
common:
- group: commercial
  href: https://artifacts.apis.io/harbor/plans/harbor-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/harbor-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/harbor/rate-limits/harbor-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/harbor-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/harbor/finops/harbor-finops.yml
  title: ''
  type: FinOps
  url: finops/harbor-finops.yml
- group: other
  href: https://artifacts.apis.io/harbor/capabilities/harbor-capability-edges.yml
  title: Harbor Business Capability Map
  type: CapabilityMap
  url: capabilities/harbor-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/harbor/agentic-access/harbor-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/harbor-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/harbor/security/harbor-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/harbor-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/harbor/authentication/harbor-authentication.yml
  title: ''
  type: Authentication
  url: authentication/harbor-authentication.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/goharbor
- group: company
  title: ''
  type: Website
  url: https://www.harbor.gg/
- group: docs
  title: ''
  type: Documentation
  url: https://api.harbor.gg/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.harbor.gg/privacy-policy
- group: design
  href: https://artifacts.apis.io/harbor/json-ld/harbor-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/harbor-context.jsonld
- group: docs
  href: https://artifacts.apis.io/harbor/json-schema/harbor-member-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/harbor-member-schema.json
- group: other
  href: https://artifacts.apis.io/harbor/privacy/harbor-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/harbor-privacy-policy.yml
created: '2025-02-17'
description: Harbor is a no-code tool that lets brands build an owned community platform where superfans can engage with the brand and earn rewards. Harbor enables businesses to create superfan strategies through customizable community platforms with engagement and loyalty features.
finops:
- has_sources: false
  method: generated
  name: Harbor Finops
  primary_unit: request
  service_category: API
  slug: harbor-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/harbor.png
json_schemas:
- name: Harbor Account
  property_count: 9
  slug: harbor-account
- name: Harbor Community Member
  property_count: 13
  slug: harbor-member
jsonld:
- class_count: 0
  name: Harbor Context
  property_count: 8
  slug: harbor-context
layout: provider
mcp_servers:
- description: Remote MCP server at api.harbor.gg over HTTP.
  name: Harbor MCP Server
  slug: harbor
modified: '2026-05-19'
name: Harbor
nav: Providers
network: true
overview: 'Harbor publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 6 APIs, including Challenges API, Communities API, Leaderboards API, and 3 more. Tagged areas include Community, Engagement, Loyalty, and Superfans.


  The Harbor catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Harbor''s developer surface includes authentication, documentation, and 12 more developer resources.'
plans:
- name: Harbor Plans Pricing
  plan_count: 3
  slug: harbor-plans-pricing
random_paper: 38
rate_limits:
- limit_count: 5
  name: Harbor Rate Limits
  slug: harbor-rate-limits
rules:
- authorship: generated
  effective_rule_count: 6
  extends: []
  name: Harbor — jsonschema rules
  rule_count: 6
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 4
  slug: harbor-jsonschema-spectral-rules
score:
  band: thin
  composite: 33.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.15
      facet: regulatory
      mean: 15.1
      score: 16.1
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 33.8
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 33.25
  coverage:
    artifact_dirs: 19
    catalog_earned: 50.3
    catalog_earned_first_party: 0.0
    catalog_gap: 64.8
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 19.1
    contract_governance: 9.8
    contract_quality: 69.0
    developer_ergonomics: 20.9
    discoverability: 58.3
    operational_transparency: 11.9
  previous_composite: 33.2
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 6
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 16.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/harbor/harbor-2026-06-20T182512.png
security:
- kind: authentication
  name: Harbor Authentication
  slug: harbor-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Harbor Domain Security
  slug: harbor-domain-security
  summary_line: TLSv1.3
slug: harbor
tags:
- Community
- Engagement
- Loyalty
- Superfans
website: https://www.harbor.gg/
---
