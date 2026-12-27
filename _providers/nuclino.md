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
    openapi_examples: verified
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
  score: 31.4
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 3
  human_in_the_loop: 0
  name: Nuclino Agentic Access
  operation_count: 11
  slug: nuclino-agentic-access
  summary_line: 11 operations · 3 acting
api_count: 1
apis:
- baseURL: https://api.nuclino.com/v0
  baseurl_source: declared
  description: Groups/folders of items
  name: Nuclino Collections API
  slug: nuclino-collections-api
- baseURL: https://api.nuclino.com/v0
  baseurl_source: declared
  description: File management
  name: Nuclino Files API
  slug: nuclino-files-api
- baseURL: https://api.nuclino.com/v0
  baseurl_source: declared
  description: Wiki pages and documents
  name: Nuclino Items API
  slug: nuclino-items-api
- baseURL: https://api.nuclino.com/v0
  baseurl_source: declared
  description: Team management
  name: Nuclino Teams API
  slug: nuclino-teams-api
- baseURL: https://api.nuclino.com/v0
  baseurl_source: declared
  description: User management
  name: Nuclino Users API
  slug: nuclino-users-api
- baseURL: https://api.nuclino.com/v0
  baseurl_source: declared
  description: Workspace management
  name: Nuclino Workspaces API
  slug: nuclino-workspaces-api
artifact_total: 28
collections:
- collection_type: open
  name: Nuclino Collections API
  slug: open-nuclino-collections-api
- collection_type: open
  name: Nuclino Collections Files API
  slug: open-nuclino-files-api
- collection_type: open
  name: Nuclino Collections Items API
  slug: open-nuclino-items-api
- collection_type: open
  name: Nuclino Collections Teams API
  slug: open-nuclino-teams-api
- collection_type: open
  name: Nuclino Collections Users API
  slug: open-nuclino-users-api
- collection_type: open
  name: Nuclino Collections Workspaces API
  slug: open-nuclino-workspaces-api
common:
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/nuclino/overview
- group: company
  title: ''
  type: Blog
  url: https://www.nuclino.com/articles
- group: other
  href: https://artifacts.apis.io/nuclino/capabilities/nuclino-capability-edges.yml
  title: Nuclino Business Capability Map
  type: CapabilityMap
  url: capabilities/nuclino-capability-edges.yml
- group: company
  title: ''
  type: Website
  url: https://www.nuclino.com/
- group: agent
  href: https://artifacts.apis.io/nuclino/agentic-access/nuclino-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/nuclino-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/nuclino/security/nuclino-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/nuclino-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/nuclino/security/nuclino-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/nuclino-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/nuclino/authentication/nuclino-authentication.yml
  title: ''
  type: Authentication
  url: authentication/nuclino-authentication.yml
- group: docs
  title: ''
  type: Documentation
  url: https://help.nuclino.com/d3a29686-api
- group: auth
  title: ''
  type: Authentication
  url: https://help.nuclino.com/8090bb76-authentication
- group: operate
  title: ''
  type: RateLimits
  url: https://help.nuclino.com/b147124e-rate-limiting
- group: commercial
  title: ''
  type: Pricing
  url: https://www.nuclino.com/pricing
- group: company
  title: ''
  type: Blog
  url: https://blog.nuclino.com/
- group: start
  title: ''
  type: Signup
  url: https://app.nuclino.com/signup
- group: start
  title: ''
  type: Login
  url: https://app.nuclino.com/login
- group: auth
  title: ''
  type: APIKeys
  url: https://help.nuclino.com/04598850-manage-api-keys
- group: docs
  title: ''
  type: Documentation
  url: https://help.nuclino.com/70af7f4f-connect-nuclino-to-ai-assistants-with-mcp
- group: commercial
  href: https://artifacts.apis.io/nuclino/plans/nuclino-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/nuclino-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/nuclino/rate-limits/nuclino-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/nuclino-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/nuclino/finops/nuclino-finops.yml
  title: ''
  type: FinOps
  url: finops/nuclino-finops.yml
- group: other
  href: https://artifacts.apis.io/nuclino/compliance/nuclino-compliance.yml
  title: ''
  type: Attestations
  url: compliance/nuclino-compliance.yml
created: '2026-06-13'
description: Nuclino is a unified team workspace that combines wikis, docs, and project management into one collaborative platform. Its REST API enables developers to build integrations and automate tasks by programmatically managing items, collections, workspaces, teams, users, fields, and files using Markdown content. The API covers the full content lifecycle — create, read, update, delete, and search — making it possible to sync knowledge bases with external systems, trigger content updates from CI/CD pipelines, and build custom tooling on top of team documentation.
examples:
- key_count: 3
  name: Create Item
  slug: create-item
- key_count: 3
  name: List Workspaces
  slug: list-workspaces
- key_count: 3
  name: Search Items
  slug: search-items
finops:
- has_sources: false
  method: generated
  name: Nuclino Finops
  primary_unit: ''
  service_category: ''
  slug: nuclino-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/nuclino.png
json_schemas:
- name: Nuclino Item
  property_count: 12
  slug: item
- name: Nuclino Team
  property_count: 3
  slug: team
- name: Nuclino User
  property_count: 6
  slug: user
- name: Nuclino Workspace
  property_count: 8
  slug: workspace
jsonld:
- class_count: 9
  name: Nuclino Context
  property_count: 19
  slug: nuclino-context
layout: provider
modified: '2026-10-06'
name: Nuclino
nav: Providers
network: true
overview: 'Nuclino publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 6 APIs, including Collections API, Files API, Items API, and 3 more. Tagged areas include Knowledge Management, Team Workspace, Documentation, Wiki, and Collaboration.


  The Nuclino catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Nuclino''s developer surface includes engineering blog, authentication, documentation, pricing, signup flow, and 16 more developer resources.'
plans:
- name: Nuclino Plans Pricing
  plan_count: 3
  slug: nuclino-plans-pricing
random_paper: 0
rate_limits:
- limit_count: 1
  name: Nuclino Rate Limits
  slug: nuclino-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Nuclino — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: nuclino-jsonschema-spectral-rules
score:
  band: thin
  composite: 37.7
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
    base: 38.15
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 37.73
  coverage:
    artifact_dirs: 21
    catalog_earned: 56.3
    catalog_earned_first_party: 0.0
    catalog_gap: 58.8
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 36.2
    contract_governance: 9.8
    contract_quality: 70.5
    developer_ergonomics: 24.4
    discoverability: 66.1
    operational_transparency: 4.8
  previous_composite: 37.7
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 6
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
screenshot: https://apis.io/screenshots/nuclino/nuclino-2026-06-20T190507.png
security:
- kind: authentication
  name: Nuclino Authentication
  slug: nuclino-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Nuclino Domain Security
  slug: nuclino-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Nuclino Trust Center
  slug: nuclino-trust-center
  summary_line: SOC 2, ISO 27001, ISO 27018, GDPR
slug: nuclino
tags:
- Knowledge Management
- Team Workspace
- Documentation
- Wiki
- Collaboration
- Project Management
- REST API
website: https://www.nuclino.com/
---
