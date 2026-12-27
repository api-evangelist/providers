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
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: negotiable
    cli: na
    consent_identity: false
    delegated_identity: documented
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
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
    pagination_ratio: partial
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
  score: 30.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 7
  human_in_the_loop: 0
  name: StreamYard Agentic Access
  operation_count: 14
  slug: streamyard-agentic-access
  summary_line: 14 operations · 7 acting
api_count: 1
apis:
- baseURL: https://api.streamyard.com
  baseurl_source: declared
  description: Manage live broadcasts and recordings. Broadcasts represent a streaming or recording session in the StreamYard studio.
  name: StreamYard Broadcasts API
  slug: streamyard-broadcasts-api
- baseURL: https://api.streamyard.com
  baseurl_source: declared
  description: Manage streaming destinations — the platforms where broadcasts are streamed or published. Supported platforms include YouTube, Facebook, LinkedIn, Twitter/X, Twitch, and custom RTMP endpoints.
  name: StreamYard Destinations API
  slug: streamyard-destinations-api
- baseURL: https://api.streamyard.com
  baseurl_source: declared
  description: Access recorded broadcasts. Once a broadcast ends, recordings become available for download.
  name: StreamYard Recordings API
  slug: streamyard-recordings-api
artifact_total: 24
collections:
- collection_type: postman
  name: StreamYard Broadcasts API
  slug: postman-streamyard-broadcasts-api
- collection_type: postman
  name: StreamYard Broadcasts Destinations API
  slug: postman-streamyard-destinations-api
- collection_type: postman
  name: StreamYard Broadcasts Recordings API
  slug: postman-streamyard-recordings-api
- collection_type: open
  name: StreamYard Broadcasts API
  slug: open-streamyard-broadcasts-api
- collection_type: open
  name: StreamYard Broadcasts Destinations API
  slug: open-streamyard-destinations-api
- collection_type: open
  name: StreamYard Broadcasts Recordings API
  slug: open-streamyard-recordings-api
- collection_type: open
  name: StreamYard API
  slug: open-streamyard
common:
- group: other
  href: https://artifacts.apis.io/streamyard/capabilities/streamyard-capability-edges.yml
  title: StreamYard Business Capability Map
  type: CapabilityMap
  url: capabilities/streamyard-capability-edges.yml
- group: commercial
  href: https://artifacts.apis.io/streamyard/plans/streamyard-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/streamyard-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/streamyard/rate-limits/streamyard-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/streamyard-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/streamyard/finops/streamyard-finops.yml
  title: ''
  type: FinOps
  url: finops/streamyard-finops.yml
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/streamyard/overview
- group: agent
  href: https://artifacts.apis.io/streamyard/agentic-access/streamyard-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/streamyard-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/streamyard/security/streamyard-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/streamyard-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/streamyard/authentication/streamyard-authentication.yml
  title: ''
  type: Authentication
  url: authentication/streamyard-authentication.yml
- group: auth
  href: https://artifacts.apis.io/streamyard/scopes/streamyard-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/streamyard-scopes.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/streamyard
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/streamyard
- group: company
  title: ''
  type: Website
  url: https://streamyard.com
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developers.streamyard.com
- group: docs
  title: ''
  type: Documentation
  url: https://developers.streamyard.com/docs
- group: other
  title: ''
  type: Dashboard
  url: https://streamyard.com/dashboard
- group: start
  title: ''
  type: Signup
  url: https://streamyard.com/signup
- group: start
  title: ''
  type: Login
  url: https://streamyard.com/login
- group: commercial
  title: ''
  type: Pricing
  url: https://streamyard.com/pricing
- group: company
  title: ''
  type: Blog
  url: https://streamyard.com/blog
- group: commercial
  title: ''
  type: TermsOfService
  url: https://streamyard.com/resources/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://streamyard.com/resources/privacy
- group: operate
  title: ''
  type: StatusPage
  url: https://status.streamyard.com
- group: operate
  title: ''
  type: Support
  url: https://streamyard.com/resources/support
- group: docs
  title: ''
  type: OpenAPI
  url: https://raw.githubusercontent.com/api-evangelist/streamyard/refs/heads/main/openapi/streamyard-openapi.yml
- group: docs
  title: ''
  type: JSONSchema
  url: https://raw.githubusercontent.com/api-evangelist/streamyard/refs/heads/main/json-schema/streamyard-broadcast-schema.json
- group: design
  title: ''
  type: JSONLDContext
  url: https://raw.githubusercontent.com/api-evangelist/streamyard/refs/heads/main/json-ld/streamyard-context.jsonld
created: '2024-01-01'
description: StreamYard is a professional live streaming and recording studio in the browser. Stream directly to multiple platforms simultaneously including YouTube, Facebook, LinkedIn, Twitch, and Twitter/X. Interview remote guests, share screens, display overlays, and manage brand assets. The StreamYard API enables programmatic management of broadcasts, destinations, and recordings.
examples:
- key_count: 2
  name: StreamYard Create Broadcast Example
  slug: streamyard-create-broadcast-example
- key_count: 2
  name: StreamYard List Broadcasts Example
  slug: streamyard-list-broadcasts-example
finops:
- has_sources: false
  method: generated
  name: StreamYard Finops
  primary_unit: request
  service_category: API
  slug: streamyard-finops
  template: true
image: https://streamyard.com/assets/images/logo.png
json_schemas:
- name: StreamYard Broadcast
  property_count: 12
  slug: streamyard-broadcast
json_structures:
- name: StreamYard Broadcast Structure
  property_count: 0
  slug: streamyard-broadcast-structure
jsonld:
- class_count: 0
  name: Streamyard Context
  property_count: 3
  slug: streamyard-context
layout: provider
modified: '2026-05-19'
name: StreamYard
nav: Providers
network: true
overview: 'StreamYard publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 3 APIs: Broadcasts API, Destinations API, and Recordings API. Tagged areas include Broadcasting, Live Streaming, Multistreaming, Recording, and Video.


  The StreamYard catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  StreamYard''s developer surface includes authentication, documentation, signup flow, pricing, engineering blog, support, and 20 more developer resources.'
plans:
- name: StreamYard Plans Pricing
  plan_count: 3
  slug: streamyard-plans-pricing
random_paper: 4
rate_limits:
- limit_count: 5
  name: StreamYard Rate Limits
  slug: streamyard-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: StreamYard — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: streamyard-jsonschema-spectral-rules
- authorship: unmarked
  effective_rule_count: 50
  extends:
  - spectral:oas
  name: StreamYard API Rules
  rule_count: 9
  severity_counts:
    error: 1
    hint: 0
    info: 2
    warn: 6
  slug: streamyard-rules
scopes:
- name: StreamYard Scopes
  scope_count: 3
  slug: streamyard-scopes
  summary_line: 3 scopes · authorizationCode
score:
  band: thin
  composite: 32.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.99
      facet: regulatory
      mean: 15.1
      score: 21.7
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 31.81
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 32.1
  coverage:
    artifact_dirs: 23
    catalog_earned: 52.5
    catalog_earned_first_party: 0.0
    catalog_gap: 62.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 13.6
    contract_quality: 66.1
    developer_ergonomics: 1.2
    discoverability: 66.1
    operational_transparency: 26.2
  previous_composite: 32.1
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 3
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 21.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/streamyard/streamyard-2026-06-20T194622.png
security:
- kind: authentication
  name: StreamYard Authentication
  slug: streamyard-authentication
  summary_line: oauth2 · 1 scheme
- kind: domain-security
  name: StreamYard Domain Security
  slug: streamyard-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: streamyard
tags:
- Broadcasting
- Live Streaming
- Multistreaming
- Recording
- Video
website: https://streamyard.com
---
