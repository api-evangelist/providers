---
access_model:
  confidence: medium
  label: Enterprise · Requires approval
  onboarding: approval
  pricing: enterprise
  public: false
  source:
  - plans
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
    auth_clarity: negotiable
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
  score: 22.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 2
  human_in_the_loop: 0
  name: Warner Bros. Discovery Agentic Access
  operation_count: 7
  slug: warner-bros-discovery-agentic-access
  summary_line: 7 operations · 2 acting
api_count: 1
apis:
- baseURL: https://partnerhub.warnermedia.com
  baseurl_source: declared
  description: Media asset management
  name: Warner Bros. Discovery Assets API
  slug: warner-bros-discovery-assets-api
- baseURL: https://partnerhub.warnermedia.com
  baseurl_source: declared
  description: Media content delivery management
  name: Warner Bros. Discovery Deliveries API
  slug: warner-bros-discovery-deliveries-api
- baseURL: https://partnerhub.warnermedia.com
  baseurl_source: declared
  description: Content metadata and manifest submission
  name: Warner Bros. Discovery Metadata API
  slug: warner-bros-discovery-metadata-api
- baseURL: https://partnerhub.warnermedia.com
  baseurl_source: declared
  description: Delivery and validation status tracking
  name: Warner Bros. Discovery Status API
  slug: warner-bros-discovery-status-api
artifact_total: 22
collections:
- collection_type: open
  name: Warner Bros. Discovery Content Partner Assets API
  slug: open-warner-bros-discovery-assets-api
- collection_type: open
  name: Warner Bros. Discovery Content Partner API
  slug: open-warner-bros-discovery-content-partner
- collection_type: open
  name: Warner Bros. Discovery Content Partner Assets Deliveries API
  slug: open-warner-bros-discovery-deliveries-api
- collection_type: open
  name: Warner Bros. Discovery Content Partner Assets Metadata API
  slug: open-warner-bros-discovery-metadata-api
- collection_type: open
  name: Warner Bros. Discovery Content Partner Assets Status API
  slug: open-warner-bros-discovery-status-api
common:
- group: commercial
  href: https://artifacts.apis.io/warner-bros-discovery/plans/warner-bros-discovery-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/warner-bros-discovery-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/warner-bros-discovery/rate-limits/warner-bros-discovery-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/warner-bros-discovery-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/warner-bros-discovery/finops/warner-bros-discovery-finops.yml
  title: ''
  type: FinOps
  url: finops/warner-bros-discovery-finops.yml
- group: other
  href: https://artifacts.apis.io/warner-bros-discovery/capabilities/warner-bros-discovery-capability-edges.yml
  title: Warner Bros. Discovery Business Capability Map
  type: CapabilityMap
  url: capabilities/warner-bros-discovery-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/warner-bros-discovery/agentic-access/warner-bros-discovery-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/warner-bros-discovery-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/warner-bros-discovery/security/warner-bros-discovery-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/warner-bros-discovery-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/warner-bros-discovery/authentication/warner-bros-discovery-authentication.yml
  title: ''
  type: Authentication
  url: authentication/warner-bros-discovery-authentication.yml
- group: auth
  href: https://artifacts.apis.io/warner-bros-discovery/scopes/warner-bros-discovery-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/warner-bros-discovery-scopes.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/warner-bros-discovery
- group: company
  title: Warner Bros. Discovery
  type: Website
  url: https://www.wbd.com/
- group: start
  title: Content Partner Hub
  type: Portal
  url: https://partnerhub.warnermedia.com/
- group: docs
  title: Technical Specifications and Guides
  type: Documentation
  url: https://partnerhub.warnermedia.com/specifications-and-guides
- group: build
  title: WarnerMedia Open Source GitHub
  type: GitHubOrganization
  url: https://github.com/WarnerMedia
- group: build
  title: Warner Bros. GitHub Organization
  type: GitHubOrganization
  url: https://github.com/warnerbros
- group: company
  title: Max Streaming Service
  type: Website
  url: https://www.max.com/
- group: start
  title: Warner Bros. Discovery Developer Portal
  type: Portal
  url: https://developer.wbd.com/
created: '2026-03-21'
description: Warner Bros. Discovery is a leading global media and entertainment company that creates and distributes the world's most differentiated and complete portfolio of branded content across television, film, and streaming. WBD operates the Max streaming platform, Warner Bros. film studio, HBO, CNN, Discovery, TNT, TBS, and many other brands. The company provides content partner APIs for media supply chain integration and maintains open source projects through its engineering teams.
examples:
- key_count: 2
  name: Warner Bros. Discovery Listdeliveries Example
  slug: warner-bros-discovery-listDeliveries-example
finops:
- has_sources: true
  method: generated
  name: Warner Bros. Discovery Finops
  primary_unit: ''
  service_category: Entertainment / Media
  slug: warner-bros-discovery-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/warner-bros-discovery.png
json_schemas:
- name: Warner Bros. Discovery Content Delivery
  property_count: 8
  slug: warner-bros-discovery-content
json_structures:
- name: Warner Bros. Discovery Content Structure
  property_count: 0
  slug: warner-bros-discovery-content-structure
jsonld:
- class_count: 6
  name: Warner Bros Discovery Context
  property_count: 11
  slug: warner-bros-discovery-context
layout: provider
modified: '2026-05-19'
name: Warner Bros. Discovery
nav: Providers
network: true
overview: 'Warner Bros. Discovery publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 4 APIs, including Assets API, Deliveries API, Metadata API, and 1 more. Tagged areas include Entertainment, Media, Streaming, Content, and Television.


  The Warner Bros. Discovery catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  Warner Bros. Discovery''s developer surface includes authentication, developer portal, documentation, and 13 more developer resources.'
plans:
- name: Warner Bros. Discovery Plans Pricing
  plan_count: 1
  slug: warner-bros-discovery-plans-pricing
random_paper: 7
rate_limits:
- limit_count: 1
  name: Warner Bros. Discovery Rate Limits
  slug: warner-bros-discovery-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Warner Bros. Discovery — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: warner-bros-discovery-jsonschema-spectral-rules
- authorship: unmarked
  effective_rule_count: 51
  extends:
  - spectral:oas
  name: Warner Bros. Discovery API Rules
  rule_count: 10
  severity_counts:
    error: 6
    hint: 0
    info: 0
    warn: 4
  slug: warner-bros-discovery-rules
scopes:
- name: Warner Bros. Discovery Scopes
  scope_count: 4
  slug: warner-bros-discovery-scopes
  summary_line: 4 scopes · clientCredentials
score:
  band: thin
  composite: 32.4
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
    base: 32.16
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 32.45
  coverage:
    artifact_dirs: 21
    catalog_earned: 66.4
    catalog_earned_first_party: 0.0
    catalog_gap: 48.6
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 4.3
    contract_governance: 27.3
    contract_quality: 64.0
    developer_ergonomics: 20.9
    discoverability: 66.1
    operational_transparency: 9.5
  previous_composite: 32.4
  provenance:
    agentic_access: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 4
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
screenshot: https://apis.io/screenshots/warner-bros-discovery/warner-bros-discovery-2026-06-20T201227.png
security:
- kind: authentication
  name: Warner Bros. Discovery Authentication
  slug: warner-bros-discovery-authentication
  summary_line: oauth2 · 1 scheme
- kind: domain-security
  name: Warner Bros. Discovery Domain Security
  slug: warner-bros-discovery-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: warner-bros-discovery
tags:
- Entertainment
- Media
- Streaming
- Content
- Television
- Film
website: https://www.wbd.com/
---
