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
    agent_skills: verified
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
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
  score: 50.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 20
  human_in_the_loop: 0
  name: Xano Agentic Access
  operation_count: 37
  slug: xano-agentic-access
  summary_line: 37 operations · 20 acting
api_count: 1
apis:
- description: The REST APIs that Xano users build visually. Each API group is served at its own /api:{token} path on the instance and auto-generates its own OpenAPI/Swagger document; surface, paths, and auth are de
  name: Xano Generated User APIs
  slug: xano-generated-user-apis
- baseURL: https://{instance}.xano.io/api:meta
  baseurl_source: declared
  description: API groups, their endpoints, and generated OpenAPI.
  name: Xano API Groups API
  slug: xano-api-groups-api
- baseURL: https://{instance}.xano.io/api:meta
  baseurl_source: declared
  description: Authenticated user and accessible workspaces.
  name: Xano Auth API
  slug: xano-auth-api
- baseURL: https://{instance}.xano.io/api:meta
  baseurl_source: declared
  description: Table records (database content) CRUD and search.
  name: Xano Content API
  slug: xano-content-api
- baseURL: https://{instance}.xano.io/api:meta
  baseurl_source: declared
  description: Workspace file library.
  name: Xano Files API
  slug: xano-files-api
- baseURL: https://{instance}.xano.io/api:meta
  baseurl_source: declared
  description: Database tables, schema, and indexes.
  name: Xano Tables API
  slug: xano-tables-api
- baseURL: https://{instance}.xano.io/api:meta
  baseurl_source: declared
  description: Workspace details, branches, import/export.
  name: Xano Workspace API
  slug: xano-workspace-api
artifact_total: 24
collections:
- collection_type: open
  name: Xano Metadata API Groups API
  slug: open-xano-api-groups-api
- collection_type: open
  name: Xano Metadata API Groups Auth API
  slug: open-xano-auth-api
- collection_type: open
  name: Xano Metadata API Groups Content API
  slug: open-xano-content-api
- collection_type: open
  name: Xano Metadata API Groups Files API
  slug: open-xano-files-api
- collection_type: open
  name: Xano Metadata API Groups Tables API
  slug: open-xano-tables-api
- collection_type: open
  name: Xano Metadata API Groups Workspace API
  slug: open-xano-workspace-api
- collection_type: open
  name: Xano Metadata API
  slug: open-xano
common:
- group: company
  title: ''
  type: Blog
  url: https://www.xano.com/blog/
- group: agent
  href: https://artifacts.apis.io/xano/agentic-access/xano-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/xano-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/xano/security/xano-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/xano-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/xano/security/xano-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/xano-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/xano/security/xano-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/xano-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/xano/authentication/xano-authentication.yml
  title: ''
  type: Authentication
  url: authentication/xano-authentication.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/xano-inc
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/xano
- group: company
  title: ''
  type: Website
  url: https://www.xano.com
- group: docs
  title: ''
  type: Documentation
  url: https://docs.xano.com
- group: commercial
  href: https://artifacts.apis.io/xano/plans/xano-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/xano-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/xano/rate-limits/xano-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/xano-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/xano/finops/xano-finops.yml
  title: ''
  type: FinOps
  url: finops/xano-finops.yml
- group: other
  href: https://artifacts.apis.io/xano/compliance/xano-compliance.yml
  title: ''
  type: Attestations
  url: compliance/xano-compliance.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/xano-inc/xano-developer-mcp
created: '2026-06-20'
description: Xano is a no-code backend / backend-as-a-service that lets users visually build production REST APIs backed by a managed PostgreSQL database and serverless functions. Each workspace auto-generates its own OpenAPI/Swagger for the user-built API groups, and a separate per-instance Metadata API lets you manage tables, schema, records, files, and branches programmatically with Bearer auth.
finops:
- has_sources: true
  method: generated
  name: Xano Finops
  primary_unit: ''
  service_category: Developer Tools and Backend Platform
  slug: xano-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/xano.png
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.xano.com over HTTP.
  name: Xano MCP Server
  slug: xano
modified: '2026-10-06'
name: Xano
nav: Providers
network: true
overview: 'Xano publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 7 APIs, including API Groups API, Auth API, Content API, and 4 more. Tagged areas include No-Code, Backend-as-a-Service, API Builder, Database, and Serverless.


  The Xano catalog on APIs.io includes 1 Spectral governance ruleset.


  Xano''s developer surface includes engineering blog, authentication, documentation, and 12 more developer resources.'
plans:
- name: Xano Plans Pricing
  plan_count: 4
  slug: xano-plans-pricing
random_paper: 38
rate_limits:
- limit_count: 4
  name: Xano Rate Limits
  slug: xano-rate-limits
rules:
- authorship: generated
  effective_rule_count: 103
  extends:
  - spectral:oas
  name: Xano API Rules
  rule_count: 62
  severity_counts:
    error: 56
    hint: 0
    info: 2
    warn: 4
  slug: xano-rules
score:
  band: thin
  composite: 35.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.43
      facet: regulatory
      mean: 15.1
      score: 24.6
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 35.15
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 35.87
  coverage:
    artifact_dirs: 19
    catalog_earned: 47.5
    catalog_earned_first_party: 0.0
    catalog_gap: 67.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 13.6
    contract_quality: 49.2
    developer_ergonomics: 37.7
    discoverability: 75.0
    operational_transparency: 21.4
  previous_composite: 35.9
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
    score: 24.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/xano/xano-2026-06-20T201653.png
security:
- kind: authentication
  name: Xano Authentication
  slug: xano-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Xano Domain Security
  slug: xano-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Xano Vulnerability Disclosure
  slug: xano-vulnerability-disclosure
  summary_line: no policy recorded
- kind: trust-center
  name: Xano Trust Center
  slug: xano-trust-center
  summary_line: SOC 2, ISO 27001, PCI DSS, HIPAA, GDPR
slug: xano
tags:
- No-Code
- Backend-as-a-Service
- API Builder
- Database
- Serverless
website: https://www.xano.com
---
