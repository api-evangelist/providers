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
  name: Mastodon Instances Agentic Access
  operation_count: 6
  slug: mastodon-instances-agentic-access
  summary_line: 6 operations
api_count: 1
apis:
- description: The instances.social API allows searching for and retrieving information about Mastodon server instances, including user counts, language, software version, and uptime statistics.
  name: Mastodon Instances API
  slug: mastodon-instances
- baseURL: https://instances.social/api
  baseurl_source: declared
  description: The Instances API from Mastodon Instances — 4 operation(s) for instances.
  name: Mastodon Instances API
  slug: mastodon-instances-instances-api
- baseURL: https://instances.social/api
  baseurl_source: declared
  description: The Versions API from Mastodon Instances — 2 operation(s) for versions.
  name: Mastodon Instances Versions API
  slug: mastodon-instances-versions-api
artifact_total: 13
collections:
- collection_type: open
  name: Mastodon Instances API
  slug: open-mastodon-instances-instances-api
- collection_type: open
  name: Mastodon Instances Versions API
  slug: open-mastodon-instances-versions-api
- collection_type: open
  name: Mastodon Instances API
  slug: open-mastodon-instances
common:
- group: commercial
  href: https://artifacts.apis.io/mastodon-instances/plans/mastodon-instances-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/mastodon-instances-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/mastodon-instances/rate-limits/mastodon-instances-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/mastodon-instances-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/mastodon-instances/finops/mastodon-instances-finops.yml
  title: ''
  type: FinOps
  url: finops/mastodon-instances-finops.yml
- group: company
  title: ''
  type: Website
  url: https://instances.social/
- group: agent
  href: https://artifacts.apis.io/mastodon-instances/agentic-access/mastodon-instances-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/mastodon-instances-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/mastodon-instances/security/mastodon-instances-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/mastodon-instances-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/mastodon-instances/authentication/mastodon-instances-authentication.yml
  title: ''
  type: Authentication
  url: authentication/mastodon-instances-authentication.yml
- group: start
  title: ''
  type: Portal
  url: https://instances.social
- group: start
  title: ''
  type: Signup
  url: https://instances.social/api/token
created: '2024-12-02'
description: Mastodon Instances (instances.social) is a service for discovering Mastodon server instances. Its API allows developers to search for instances by criteria including language, user count, and stability, and to retrieve metadata about specific instances.
finops:
- has_sources: false
  method: generated
  name: Mastodon Instances Finops
  primary_unit: request
  service_category: API
  slug: mastodon-instances-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/mastodon-instances.png
layout: provider
modified: '2026-09-16'
name: Mastodon Instances
nav: Providers
network: true
overview: 'Mastodon Instances publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 3 APIs, including Versions API, and 2 more. Tagged areas include Fediverse, Mastodon, Search, and Social.


  The Mastodon Instances catalog on APIs.io includes 1 Spectral governance ruleset.


  Mastodon Instances'' developer surface includes authentication, developer portal, signup flow, and 6 more developer resources.'
plans:
- name: Mastodon Instances Plans Pricing
  plan_count: 3
  slug: mastodon-instances-plans-pricing
random_paper: 2
rate_limits:
- limit_count: 5
  name: Mastodon Instances Rate Limits
  slug: mastodon-instances-rate-limits
rules:
- authorship: generated
  effective_rule_count: 84
  extends:
  - spectral:oas
  name: Mastodon Instances API Rules
  rule_count: 43
  severity_counts:
    error: 41
    hint: 0
    info: 1
    warn: 1
  slug: mastodon-instances-rules
score:
  band: thin
  composite: 29.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.93
      facet: regulatory
      mean: 15.1
      score: 8.9
      weight: 0.15
    base: 30.53
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 29.6
  coverage:
    artifact_dirs: 13
    catalog_earned: 42.5
    catalog_earned_first_party: 0.0
    catalog_gap: 72.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 13.6
    contract_quality: 51.3
    developer_ergonomics: 30.2
    discoverability: 57.1
    operational_transparency: 7.1
  previous_composite: 29.6
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 2
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 8.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/mastodon-instances/mastodon-instances-2026-06-20T185025.png
security:
- kind: authentication
  name: Mastodon Instances Authentication
  slug: mastodon-instances-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Mastodon Instances Domain Security
  slug: mastodon-instances-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC
slug: mastodon-instances
tags:
- Fediverse
- Mastodon
- Search
- Social
website: https://instances.social/
---
