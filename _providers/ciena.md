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
    pagination_ratio: paginated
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
  score: 29.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 2
  human_in_the_loop: 0
  name: Ciena Agentic Access
  operation_count: 9
  slug: ciena-agentic-access
  summary_line: 9 operations · 2 acting
api_count: 1
apis:
- description: Ciena's Manage, Control and Plan (MCP) is a multi-layer Software Defined Networking (SDN) and Network Management System (NMS) platform. The MCP REST and RESTCONF APIs enable network-aware management o
  name: Ciena MCP (Manage, Control and Plan) API
  slug: mcp-api
- description: Ciena Emulation Cloud is an open application development environment enabling developers to create, test, and fine-tune custom applications against full API definitions without requiring physical infr
  name: Ciena Emulation Cloud API
  slug: emulation-cloud-api
- baseURL: https://api.blueplanet.com/bpocore/market/api/v1
  baseurl_source: declared
  description: Network alarm and fault management
  name: Ciena Alarms API
  slug: ciena-alarms-api
- baseURL: https://api.blueplanet.com/bpocore/market/api/v1
  baseurl_source: declared
  description: Performance monitoring and metrics
  name: Ciena Performance API
  slug: ciena-performance-api
- baseURL: https://api.blueplanet.com/bpocore/market/api/v1
  baseurl_source: declared
  description: The Services API from Ciena — 2 operation(s) for services.
  name: Ciena Services API
  slug: ciena-services-api
- baseURL: https://api.blueplanet.com/bpocore/market/api/v1
  baseurl_source: declared
  description: Network topology resources including nodes and links
  name: Ciena Topology API
  slug: ciena-topology-api
artifact_total: 22
collections:
- collection_type: open
  name: Ciena Blue Planet Open Alarms API
  slug: open-ciena-alarms-api
- collection_type: open
  name: Ciena Blue Planet Open API
  slug: open-ciena-blue-planet
- collection_type: open
  name: Ciena Blue Planet Open Alarms Performance API
  slug: open-ciena-performance-api
- collection_type: open
  name: Ciena Blue Planet Open Alarms Services API
  slug: open-ciena-services-api
- collection_type: open
  name: Ciena Blue Planet Open Alarms Topology API
  slug: open-ciena-topology-api
common:
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/ciena/overview
- group: commercial
  href: https://artifacts.apis.io/ciena/plans/ciena-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/ciena-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/ciena/rate-limits/ciena-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/ciena-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/ciena/finops/ciena-finops.yml
  title: ''
  type: FinOps
  url: finops/ciena-finops.yml
- group: other
  href: https://artifacts.apis.io/ciena/capabilities/ciena-capability-edges.yml
  title: Ciena Business Capability Map
  type: CapabilityMap
  url: capabilities/ciena-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/ciena/agentic-access/ciena-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/ciena-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/ciena/security/ciena-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/ciena-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/ciena/security/ciena-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ciena-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/ciena/authentication/ciena-authentication.yml
  title: ''
  type: Authentication
  url: authentication/ciena-authentication.yml
- group: auth
  href: https://artifacts.apis.io/ciena/scopes/ciena-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/ciena-scopes.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/ciena
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/ciena
- group: company
  title: ''
  type: Website
  url: https://www.ciena.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.ciena.com/
- group: start
  title: ''
  type: Portal
  url: https://developer.blueplanet.com
- group: docs
  title: ''
  type: Documentation
  url: https://www.blueplanet.com/technology/open-apis.html
- group: company
  title: ''
  type: Blog
  url: https://www.blueplanet.com/blog
- group: operate
  title: ''
  type: Support
  url: https://www.blueplanet.com/support
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.ciena.com/about/corporate-governance/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.ciena.com/customers/terms-and-conditions
- group: operate
  title: ''
  type: Community
  url: https://my.ciena.com/CienaPortal/s/blue-planet
- group: build
  title: ''
  type: GitHubOrg
  url: https://git.blueplanet.com
- group: docs
  href: https://artifacts.apis.io/ciena/openapi/_original/ciena-blue-planet-openapi.yml
  title: ''
  type: OpenAPI
  url: openapi/_original/ciena-blue-planet-openapi.yml
- group: design
  href: https://artifacts.apis.io/ciena/json-ld/ciena-context.jsonld
  title: ''
  type: JSONLDContext
  url: json-ld/ciena-context.jsonld
- group: docs
  href: https://artifacts.apis.io/ciena/json-schema/ciena-network-service-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/ciena-network-service-schema.json
- group: design
  href: https://artifacts.apis.io/ciena/spectral/ciena-spectral.yml
  title: ''
  type: Spectral
  url: spectral/ciena-spectral.yml
- group: agent
  title: ''
  type: LlmsText
  url: https://developer.ciena.com/llms.txt
- group: other
  href: https://artifacts.apis.io/ciena/privacy/ciena-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/ciena-privacy-policy.yml
created: '2025-02-21'
description: Ciena Corporation is a global networking equipment, software, and services vendor focused on optical and packet networking, SDN, and service automation. This index covers Ciena's open APIs across the Blue Planet automation platform, the Ciena MCP (Manage, Control, and Plan) NMS, and the Emulation Cloud developer environment, exposing TM Forum Open APIs, MEF Lifecycle Service Orchestration (LSO) APIs (Legato, Sonata), and ONAP-aligned policy controls for telecom carriers and managed service providers.
finops:
- has_sources: true
  method: generated
  name: Ciena Finops
  primary_unit: ''
  service_category: Network Infrastructure / SDN
  slug: ciena-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/ciena.png
json_schemas:
- name: Ciena Blue Planet Network Service
  property_count: 15
  slug: ciena-network-service
jsonld:
- class_count: 3
  name: Ciena Context
  property_count: 24
  slug: ciena-context
layout: provider
modified: '2026-05-19'
name: Ciena
nav: Providers
network: true
overview: 'Ciena publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 6 APIs, including Alarms API, Performance API, Services API, and 3 more. Tagged areas include MEF, NETCONF, Network Automation, Network Management, and Optical.


  The Ciena catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Ciena''s developer surface includes authentication, developer portal, documentation, engineering blog, support, and 23 more developer resources.'
plans:
- name: Ciena Plans Pricing
  plan_count: 2
  slug: ciena-plans-pricing
press:
- date: ''
  title: Newsroom | Press Releases
  url: https://www.ciena.com/about/newsroom/press-releases
- date: ''
  title: Press Releases
  url: https://www.blueplanet.com/about/press-releases
- date: ''
  title: Newsroom |Latest News from Ciena
  url: https://www.ciena.com/about/newsroom
- date: ''
  title: Ciena Solidifies AI Networking Leadership, Unveils New ...
  url: https://www.businesswire.com/news/home/20260310561860/en/Ciena-Solidifies-AI-Networking-Leadership-Unveils-New-Innovations-for-High-Speed-Connectivity
- date: ''
  title: Ciena Solidifies AI Networking Leadership, Unveils New ...
  url: https://www.ciena.com/about/newsroom/press-releases/ciena-solidifies-ai-networking-leadership-unveils-new-innovations-for-high-speed-connectivity
random_paper: 32
rate_limits:
- limit_count: 3
  name: Ciena Rate Limits
  slug: ciena-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Ciena — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: ciena-jsonschema-spectral-rules
scopes:
- name: Ciena Scopes
  scope_count: 5
  slug: ciena-scopes
  summary_line: 5 scopes · clientCredentials
score:
  band: thin
  composite: 38.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.1
      facet: regulatory
      mean: 20.4
      score: 34.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 37.27
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 38.67
  coverage:
    artifact_dirs: 24
    catalog_earned: 53.3
    catalog_earned_first_party: 0.0
    catalog_gap: 61.8
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 25.5
    contract_governance: 9.8
    contract_quality: 60.3
    developer_ergonomics: 29.1
    discoverability: 73.2
    operational_transparency: 21.4
  previous_composite: 38.7
  provenance:
    agentic_access: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 4
  regulatory:
    applies: true
    matched_via: tags
    regime: Telecommunications
    regime_id: telecommunications
    score: 34.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/ciena/ciena-2026-08-17T123118.png
security:
- kind: authentication
  name: Ciena Authentication
  slug: ciena-authentication
  summary_line: oauth2 · 1 scheme
- kind: domain-security
  name: Ciena Domain Security
  slug: ciena-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: vulnerability-disclosure
  name: Ciena Vulnerability Disclosure
  slug: ciena-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: ciena
tags:
- MEF
- NETCONF
- Network Automation
- Network Management
- Optical
- RESTCONF
- SDN
- Telecommunications
- TM Forum
- Fortune 1000
website: https://www.ciena.com/
---
