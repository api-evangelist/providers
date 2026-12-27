---
access_model:
  confidence: low
  label: Freemium
  onboarding: unknown
  pricing: freemium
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
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 22.0
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: This is an OpenAPI for the Mastodon API.
  name: Mastodon API
  slug: mastodon
artifact_total: 8
asyncapis:
- description: 'AsyncAPI 2.6 description of the Mastodon real-time surface. Mastodon exposes two complementary asynchronous interfaces: * Streaming API - delivers timeline and notification events to a connected clien'
  name: Mastodon Streaming and Web Push API
  slug: mastodon-streaming
collections:
- collection_type: open
  name: Mastodon API
  slug: open-mastodon
common:
- group: commercial
  href: https://artifacts.apis.io/mastodon/plans/mastodon-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/mastodon-plans-pricing.yml
- group: commercial
  href: https://artifacts.apis.io/mastodon/finops/mastodon-finops.yml
  title: ''
  type: FinOps
  url: finops/mastodon-finops.yml
- group: company
  title: ''
  type: Website
  url: https://www.joinmastodon.org/
- group: auth
  href: https://artifacts.apis.io/mastodon/security/mastodon-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/mastodon-domain-security.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/mastodon
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/joinmastodon
- group: start
  title: Getting started with the API - Mastodon documentation
  type: GettingStarted
  url: https://docs.joinmastodon.org/client/intro/
- group: operate
  title: Rate limits - Mastodon documentation
  type: RateLimits
  url: https://docs.joinmastodon.org/api/rate-limits/
- group: auth
  title: OAuth Tokens - Mastodon documentation
  type: Authentication
  url: https://docs.joinmastodon.org/api/oauth-tokens/
- group: auth
  title: OAuth Scopes - Mastodon documentation
  type: OauthScopes
  url: https://docs.joinmastodon.org/api/oauth-scopes/
- group: build
  title: Postman Workspace
  type: PostmanWorkspace
  url: https://www.postman.com/api-evangelist/mastodon/overview
- group: company
  title: Mastodon Blog
  type: Blog
  url: https://blog.joinmastodon.org/index.xml
created: '2024-11-16'
description: Mastodon is a open source, self-hosted, social networking service. Mastodon uses the ActivityPub protocol for federation which allows users to communicate between independent Mastodon instances and other ActivityPub compatible services. Mastodon has microblogging features similar to Twitter, and is generally considered to be a part of the Fediverse.
finops:
- has_sources: false
  method: generated
  name: Mastodon Finops
  primary_unit: request
  service_category: API
  slug: mastodon-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/mastodon.png
layout: provider
modified: '2026-05-30'
name: Mastodon
nav: Providers
network: true
overview: 'Mastodon is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Open Source, Social Network, Real-Time, and Social.


  The Mastodon catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Mastodon''s developer surface includes getting-started guide, authentication, engineering blog, and 9 more developer resources.'
plans:
- name: Mastodon Plans Pricing
  plan_count: 3
  slug: mastodon-plans-pricing
random_paper: 29
rate_limits:
- limit_count: 5
  name: Mastodon Rate Limits
  slug: mastodon-rate-limits
rules:
- authorship: generated
  effective_rule_count: 36
  extends:
  - spectral:asyncapi
  name: Mastodon — asyncapi rules
  rule_count: 9
  severity_counts:
    error: 1
    hint: 0
    info: 0
    warn: 8
  slug: mastodon-asyncapi-spectral-rules
score:
  band: emerging
  composite: 26.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.76
      facet: regulatory
      mean: 15.1
      score: 10.0
      weight: 0.15
    base: 26.72
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 25.95
  coverage:
    artifact_dirs: 15
    catalog_earned: 36.8
    catalog_earned_first_party: 0.0
    catalog_gap: 78.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 11.4
    contract_quality: 39.2
    developer_ergonomics: 39.5
    discoverability: 48.2
    operational_transparency: 11.9
  previous_composite: 26.0
  provenance:
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 1
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/mastodon/mastodon-2026-06-20T185024.png
security:
- kind: domain-security
  name: Mastodon Domain Security
  slug: mastodon-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: mastodon
tags:
- Open Source
- Social Network
- Real-Time
- Social
website: https://www.joinmastodon.org/
---
