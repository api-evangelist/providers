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
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 26.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 6
  human_in_the_loop: 1
  name: Synapse Agentic Access
  operation_count: 18
  slug: synapse-agentic-access
  summary_line: 18 operations · 6 acting · 1 human-in-the-loop
api_count: 1
apis:
- description: API for integrating application services (bridges and bots) with the Matrix homeserver. Allows third-party applications to handle namespaced user IDs and room aliases, enabling Matrix bridges for IRC,
  name: Synapse Application Service API
  slug: synapse-application-service-api
- baseURL: https://matrix.example.com/_matrix/client
  baseurl_source: declared
  description: Federation management
  name: Synapse Federation API
  slug: synapse-federation-api
- baseURL: https://matrix.example.com/_matrix/client
  baseurl_source: declared
  description: Media file administration
  name: Synapse Media API
  slug: synapse-media-api
- baseURL: https://matrix.example.com/_matrix/client
  baseurl_source: declared
  description: User registration and tokens
  name: Synapse Registration API
  slug: synapse-registration-api
- baseURL: https://matrix.example.com/_matrix/client
  baseurl_source: declared
  description: Event and user reports
  name: Synapse Reports API
  slug: synapse-reports-api
- baseURL: https://matrix.example.com/_matrix/client
  baseurl_source: declared
  description: Room administration and membership
  name: Synapse Rooms API
  slug: synapse-rooms-api
- baseURL: https://matrix.example.com/_matrix/client
  baseurl_source: declared
  description: Server information and background updates
  name: Synapse Server API
  slug: synapse-server-api
- baseURL: https://matrix.example.com/_matrix/client
  baseurl_source: declared
  description: Server usage statistics
  name: Synapse Statistics API
  slug: synapse-statistics-api
- baseURL: https://matrix.example.com/_matrix/client
  baseurl_source: declared
  description: User account management
  name: Synapse Users API
  slug: synapse-users-api
artifact_total: 31
collections:
- collection_type: open
  name: Synapse Admin API
  slug: open-synapse-admin-api
- collection_type: open
  name: Synapse Admin Federation API
  slug: open-synapse-federation-api
- collection_type: open
  name: Synapse Admin Federation Media API
  slug: open-synapse-media-api
- collection_type: open
  name: Synapse Admin Federation Registration API
  slug: open-synapse-registration-api
- collection_type: open
  name: Synapse Admin Federation Reports API
  slug: open-synapse-reports-api
- collection_type: open
  name: Synapse Admin Federation Rooms API
  slug: open-synapse-rooms-api
- collection_type: open
  name: Synapse Admin Federation Server API
  slug: open-synapse-server-api
- collection_type: open
  name: Synapse Admin Federation Statistics API
  slug: open-synapse-statistics-api
- collection_type: open
  name: Synapse Admin Federation Users API
  slug: open-synapse-users-api
common:
- group: commercial
  href: https://artifacts.apis.io/synapse/plans/synapse-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/synapse-plans-pricing.yml
- group: commercial
  href: https://artifacts.apis.io/synapse/finops/synapse-finops.yml
  title: ''
  type: FinOps
  url: finops/synapse-finops.yml
- group: other
  href: https://artifacts.apis.io/synapse/capabilities/synapse-capability-edges.yml
  title: Synapse Business Capability Map
  type: CapabilityMap
  url: capabilities/synapse-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/synapse/agentic-access/synapse-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/synapse-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/synapse/security/synapse-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/synapse-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/synapse/security/synapse-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/synapse-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/synapse/authentication/synapse-authentication.yml
  title: ''
  type: Authentication
  url: authentication/synapse-authentication.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/synapsepay
- group: build
  title: ''
  type: GitHub
  url: https://github.com/matrix-org/synapse
- group: build
  title: ''
  type: GitHub
  url: https://github.com/element-hq/synapse
- group: docs
  title: ''
  type: Documentation
  url: https://matrix-org.github.io/synapse/latest/
- group: start
  title: ''
  type: GettingStarted
  url: https://matrix-org.github.io/synapse/latest/setup/installation.html
- group: auth
  title: ''
  type: Authentication
  url: https://matrix-org.github.io/synapse/latest/usage/configuration/config_documentation.html#authentication
- group: operate
  title: ''
  type: RateLimits
  url: https://matrix-org.github.io/synapse/latest/usage/configuration/config_documentation.html#ratelimiting
- group: operate
  title: ''
  type: ChangeLog
  url: https://github.com/matrix-org/synapse/blob/develop/CHANGES.md
- group: commercial
  title: ''
  type: License
  url: https://github.com/matrix-org/synapse/blob/develop/LICENSE
- group: other
  title: ''
  type: Docker
  url: https://hub.docker.com/r/matrixdotorg/synapse
- group: other
  title: ''
  type: PyPI
  url: https://pypi.org/project/matrix-synapse/
- group: other
  title: ''
  type: Matrix Spec
  url: https://spec.matrix.org/latest/
- group: company
  title: ''
  type: Blog
  url: https://www.matrix.org/blog/feed/
- group: commercial
  href: https://artifacts.apis.io/synapse/terms/synapse-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/synapse-terms-of-service.yml
- group: commercial
  href: https://artifacts.apis.io/synapse/data-license/synapse-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/synapse-data-license.yml
created: '2026-05-03'
description: Synapse is the reference Matrix homeserver implementation maintained by Element (formerly by the Matrix.org Foundation). Written in Python and Rust, it implements the Matrix open standard for secure, decentralized real-time communication. Synapse powers thousands of deployments worldwide and provides Client-Server, Server-Server (federation), Application Service, Identity Service, and Admin APIs. Since version 1.99, maintained by Element under AGPL-3.0.
examples:
- key_count: 5
  name: Synapse List Users Example
  slug: synapse-list-users-example
finops:
- has_sources: true
  method: generated
  name: Synapse Finops
  primary_unit: ''
  service_category: Open-Source Messaging Infrastructure
  slug: synapse-finops
  template: false
image: https://matrix.org/images/matrix-logo.svg
json_schemas:
- name: Synapse User
  property_count: 12
  slug: synapse-user
json_structures:
- name: Synapse Room Structure
  property_count: 0
  slug: synapse-room-structure
jsonld:
- class_count: 0
  name: Synapse Context
  property_count: 31
  slug: synapse-context
layout: provider
modified: '2026-05-19'
name: Synapse
nav: Providers
network: true
overview: 'Synapse publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 9 APIs, including Federation API, Media API, Registration API, and 6 more. Tagged areas include Chat, Collaboration, Decentralized, Federation, and Matrix.


  The Synapse catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  Synapse''s developer surface includes authentication, GitHub presence, documentation, getting-started guide, changelog, engineering blog, and 16 more developer resources.'
plans:
- name: Synapse Plans Pricing
  plan_count: 2
  slug: synapse-plans-pricing
random_paper: 11
rate_limits:
- limit_count: 11
  name: Synapse Rate Limits
  slug: synapse-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Synapse — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 4
  slug: synapse-jsonschema-spectral-rules
- authorship: unmarked
  effective_rule_count: 49
  extends:
  - spectral:oas
  name: Synapse API Rules
  rule_count: 8
  severity_counts:
    error: 2
    hint: 2
    info: 0
    warn: 4
  slug: synapse-rules
score:
  band: thin
  composite: 37.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.59
      facet: regulatory
      mean: 15.1
      score: 25.7
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 36.43
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 37.32
  coverage:
    artifact_dirs: 22
    catalog_earned: 54.5
    catalog_earned_first_party: 0.0
    catalog_gap: 60.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 10.6
    contract_governance: 13.6
    contract_quality: 57.8
    developer_ergonomics: 34.9
    discoverability: 66.1
    operational_transparency: 35.7
  previous_composite: 37.3
  provenance:
    agentic_access: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 8
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 25.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/synapse/synapse-2026-06-20T194821.png
security:
- kind: authentication
  name: Synapse Authentication
  slug: synapse-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Synapse Domain Security
  slug: synapse-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Synapse Vulnerability Disclosure
  slug: synapse-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: synapse
tags:
- Chat
- Collaboration
- Decentralized
- Federation
- Matrix
- Messaging
- Open Source
- Real-Time
---
