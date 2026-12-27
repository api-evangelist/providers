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
    agent_skills: partial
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
    mcp_server: documented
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
- acting_count: 13
  human_in_the_loop: 3
  name: Upbound Agentic Access
  operation_count: 23
  slug: upbound-agentic-access
  summary_line: 23 operations · 13 acting · 3 human-in-the-loop
api_count: 1
apis:
- baseURL: https://api.upbound.io/v1
  baseurl_source: declared
  description: Managed control plane lifecycle
  name: Upbound Control Planes API
  slug: upbound-control-planes-api
- baseURL: https://api.upbound.io/v1
  baseurl_source: declared
  description: Organization management
  name: Upbound Organizations API
  slug: upbound-organizations-api
- baseURL: https://api.upbound.io/v1
  baseurl_source: declared
  description: Package registry and repository management
  name: Upbound Repositories API
  slug: upbound-repositories-api
- baseURL: https://api.upbound.io/v1
  baseurl_source: declared
  description: Robot account and token management
  name: Upbound Robots API
  slug: upbound-robots-api
- baseURL: https://api.upbound.io/v1
  baseurl_source: declared
  description: Team and membership management
  name: Upbound Teams API
  slug: upbound-teams-api
artifact_total: 26
collections:
- collection_type: open
  name: Upbound Control Planes API
  slug: open-upbound-control-planes-api
- collection_type: open
  name: Upbound Control Planes Organizations API
  slug: open-upbound-organizations-api
- collection_type: open
  name: Upbound Control Planes Repositories API
  slug: open-upbound-repositories-api
- collection_type: open
  name: Upbound Control Planes Robots API
  slug: open-upbound-robots-api
- collection_type: open
  name: Upbound Control Planes Teams API
  slug: open-upbound-teams-api
- collection_type: open
  name: Upbound API
  slug: open-upbound
common:
- group: commercial
  href: https://artifacts.apis.io/upbound/plans/upbound-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/upbound-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/upbound/rate-limits/upbound-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/upbound-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/upbound/finops/upbound-finops.yml
  title: ''
  type: FinOps
  url: finops/upbound-finops.yml
- group: other
  href: https://artifacts.apis.io/upbound/capabilities/upbound-capability-edges.yml
  title: Upbound Business Capability Map
  type: CapabilityMap
  url: capabilities/upbound-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/upbound/agentic-access/upbound-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/upbound-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/upbound/security/upbound-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/upbound-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/upbound/security/upbound-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/upbound-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/upbound/authentication/upbound-authentication.yml
  title: ''
  type: Authentication
  url: authentication/upbound-authentication.yml
- group: company
  title: ''
  type: Blog
  url: https://www.upbound.io/blog
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/upbound-io
- group: company
  title: ''
  type: Website
  url: https://www.upbound.io
- group: docs
  title: ''
  type: Documentation
  url: https://docs.upbound.io
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/upbound
- group: other
  title: ''
  type: Marketplace
  url: https://marketplace.upbound.io
- group: agent
  title: MCP Server
  type: MCPServer
  url: https://github.com/upbound/marketplace-mcp-server
- group: agent
  title: ''
  type: LlmsText
  url: https://docs.upbound.io/llms.txt
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/upbound/skills
created: '2026-03-27'
description: Upbound is a universal cloud platform built on Crossplane, providing managed control planes and a marketplace for cloud infrastructure APIs. The Upbound API enables programmatic management of organizations, spaces, control planes, package repositories, teams, and robot accounts.
examples:
- key_count: 2
  name: Upbound Create Control Plane Example
  slug: upbound-create-control-plane-example
- key_count: 2
  name: Upbound List Control Planes Example
  slug: upbound-list-control-planes-example
finops:
- has_sources: false
  method: generated
  name: Upbound Finops
  primary_unit: request
  service_category: API
  slug: upbound-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/upbound.png
json_schemas:
- name: Upbound Control Plane
  property_count: 11
  slug: upbound-control-plane
json_structures:
- name: Upbound Control Plane Structure
  property_count: 0
  slug: upbound-control-plane-structure
jsonld:
- class_count: 5
  name: Upbound Context
  property_count: 15
  slug: upbound-context
layout: provider
mcp_servers:
- description: ''
  name: MCP Server
  slug: mcp-server
modified: '2026-05-19'
name: Upbound
nav: Providers
network: true
overview: 'Upbound publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 5 APIs, including Control Planes API, Organizations API, Repositories API, and 2 more. Tagged areas include Cloud Infrastructure, Crossplane, Developer Experience, Internal Developer Platform, and Platform Engineering.


  The Upbound catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  Upbound''s developer surface includes authentication, engineering blog, documentation, and 14 more developer resources.'
plans:
- name: Upbound Plans Pricing
  plan_count: 3
  slug: upbound-plans-pricing
random_paper: 5
rate_limits:
- limit_count: 5
  name: Upbound Rate Limits
  slug: upbound-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Upbound — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: upbound-jsonschema-spectral-rules
- authorship: unmarked
  effective_rule_count: 49
  extends:
  - spectral:oas
  name: Upbound API Rules
  rule_count: 8
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 7
  slug: upbound-rules
score:
  band: thin
  composite: 35.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.29
      facet: regulatory
      mean: 15.1
      score: 17.0
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 35.53
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 35.11
  coverage:
    artifact_dirs: 22
    catalog_earned: 58.5
    catalog_earned_first_party: 0.0
    catalog_gap: 56.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 12.8
    contract_governance: 13.6
    contract_quality: 66.9
    developer_ergonomics: 29.5
    discoverability: 71.7
    operational_transparency: 11.9
  previous_composite: 35.1
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 5
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 17.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/upbound/upbound-2026-06-20T200438.png
security:
- kind: authentication
  name: Upbound Authentication
  slug: upbound-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Upbound Domain Security
  slug: upbound-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: trust-center
  name: Upbound Trust Center
  slug: upbound-trust-center
  summary_line: SOC 2, ISO 27001
slug: upbound
tags:
- Cloud Infrastructure
- Crossplane
- Developer Experience
- Internal Developer Platform
- Platform Engineering
website: https://www.upbound.io
---
