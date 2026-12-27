---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Paid · Open access
  onboarding: open
  pricing: paid
  public: true
  source:
  - finops
  - authentication
  - scopes
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: half
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: derived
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
  score: 23.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 16
  human_in_the_loop: 0
  name: Express Gateway Agentic Access
  operation_count: 25
  slug: express-gateway-agentic-access
  summary_line: 25 operations · 16 acting
api_count: 1
apis:
- description: Express Gateway is an API gateway built on Express.js for managing and securing microservices and APIs.
  name: Express Gateway
  slug: express-gateway
- baseURL: http://localhost:9876
  baseurl_source: spec
  description: The Apps API from Express Gateway — 3 operation(s) for apps.
  name: Express Gateway Apps API
  slug: express-gateway-apps-api
- baseURL: http://localhost:9876
  baseurl_source: spec
  description: The Credentials API from Express Gateway — 6 operation(s) for credentials.
  name: Express Gateway Credentials API
  slug: express-gateway-credentials-api
- baseURL: http://localhost:9876
  baseurl_source: spec
  description: The Scopes API from Express Gateway — 2 operation(s) for scopes.
  name: Express Gateway Scopes API
  slug: express-gateway-scopes-api
- baseURL: http://localhost:9876
  baseurl_source: spec
  description: The Users API from Express Gateway — 3 operation(s) for users.
  name: Express Gateway Users API
  slug: express-gateway-users-api
artifact_total: 19
collections:
- collection_type: open
  name: Express Gateway Admin Apps API
  slug: open-express-gateway-apps-api
- collection_type: open
  name: Express Gateway Admin Apps Credentials API
  slug: open-express-gateway-credentials-api
- collection_type: open
  name: Express Gateway Admin Apps Scopes API
  slug: open-express-gateway-scopes-api
- collection_type: open
  name: Express Gateway Admin Apps Users API
  slug: open-express-gateway-users-api
- collection_type: open
  name: Express Gateway Admin API
  slug: open-express-gateway
common:
- group: commercial
  href: https://artifacts.apis.io/express-gateway/finops/express-gateway-finops.yml
  title: ''
  type: FinOps
  url: finops/express-gateway-finops.yml
- group: other
  href: https://artifacts.apis.io/express-gateway/capabilities/express-gateway-capability-edges.yml
  title: Express Gateway Business Capability Map
  type: CapabilityMap
  url: capabilities/express-gateway-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/express-gateway/agentic-access/express-gateway-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/express-gateway-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/express-gateway/security/express-gateway-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/express-gateway-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/express-gateway/authentication/express-gateway-authentication.yml
  title: ''
  type: Authentication
  url: authentication/express-gateway-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://www.express-gateway.io/
- group: docs
  title: ''
  type: Documentation
  url: https://www.express-gateway.io/docs/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/ExpressGateway
- group: docs
  title: ''
  type: APIReference
  url: https://www.express-gateway.io/docs/admin/
- group: start
  title: ''
  type: GettingStarted
  url: https://www.express-gateway.io/getting-started/
- group: operate
  title: ''
  type: Support
  url: https://github.com/ExpressGateway/express-gateway/issues
- group: company
  title: ''
  type: Blog
  url: https://www.express-gateway.io/blog/
- group: operate
  title: ''
  type: Roadmap
  url: https://www.express-gateway.io/docs/roadmap/
- group: build
  href: https://artifacts.apis.io/express-gateway/packages/express-gateway-packages.yml
  title: ''
  type: Packages
  url: packages/express-gateway-packages.yml
- group: build
  href: https://artifacts.apis.io/express-gateway/cli/express-gateway-cli.yml
  title: ''
  type: CLI
  url: cli/express-gateway-cli.yml
- group: operate
  href: https://artifacts.apis.io/express-gateway/changelog/express-gateway-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/express-gateway-changelog.yml
- group: design
  href: https://artifacts.apis.io/express-gateway/lifecycle/express-gateway-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/express-gateway-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/express-gateway/conventions/express-gateway-conventions.yml
  title: ''
  type: Conventions
  url: conventions/express-gateway-conventions.yml
- group: design
  href: https://artifacts.apis.io/express-gateway/conformance/express-gateway-conformance.yml
  title: ''
  type: Conformance
  url: conformance/express-gateway-conformance.yml
- group: design
  href: https://artifacts.apis.io/express-gateway/errors/express-gateway-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/express-gateway-problem-types.yml
- group: auth
  href: https://artifacts.apis.io/express-gateway/scopes/express-gateway-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/express-gateway-scopes.yml
- group: design
  href: https://artifacts.apis.io/express-gateway/data-model/express-gateway-data-model.yml
  title: ''
  type: DataModel
  url: data-model/express-gateway-data-model.yml
- group: agent
  href: https://artifacts.apis.io/express-gateway/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/express-gateway/llms/express-gateway-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/express-gateway-llms.txt
- group: other
  href: https://artifacts.apis.io/express-gateway/overlays/express-gateway-admin-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/express-gateway-admin-api-overlay.yaml
- group: commercial
  href: https://artifacts.apis.io/express-gateway/plans/express-gateway-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/express-gateway-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/express-gateway/rate-limits/express-gateway-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/express-gateway-rate-limits.yml
- group: agent
  href: https://artifacts.apis.io/express-gateway/mcp/express-gateway-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/express-gateway-mcp.yml
created: '2026-03-27'
description: 'Express Gateway is an open-source (Apache-2.0) microservices and serverless API gateway built on Express.js and Node.js. Operators install it themselves and compose policies — key auth, OAuth 2.0, JWT, CORS, rate limiting, request and response transforms, proxying — into pipelines declared in a single YAML config, fronting their own downstream services. Its own HTTP surface is the Admin API, which manages users, applications, credentials, scopes, schemas, policies, endpoints and pipelines, and which binds by default to localhost:9876 rather than to any host the project runs. The project is dormant: the last release reached npm in April 2021.'
finops:
- has_sources: false
  method: generated
  name: Express Gateway Finops
  primary_unit: request
  service_category: API
  slug: express-gateway-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/express-gateway.png
layout: provider
modified: '2026-09-07'
name: Express Gateway
nav: Providers
network: true
overview: 'Express Gateway publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 5 APIs, including Apps API, Credentials API, Scopes API, and 2 more. Tagged areas include API Composition, API Gateway, BFF, Open Source, and Microservices.


  The Express Gateway catalog on APIs.io includes 1 Spectral governance ruleset.


  Express Gateway''s developer surface includes authentication, documentation, API reference, getting-started guide, support, engineering blog, CLI, and 21 more developer resources.'
plans:
- name: Express Gateway Plans Pricing
  plan_count: 0
  slug: express-gateway-plans-pricing
random_paper: 17
rate_limits:
- limit_count: 0
  name: Express Gateway Rate Limits
  slug: express-gateway-rate-limits
rules:
- authorship: generated
  effective_rule_count: 87
  extends:
  - spectral:oas
  name: Express Gateway API Rules
  rule_count: 46
  severity_counts:
    error: 44
    hint: 0
    info: 1
    warn: 1
  slug: express-gateway-rules
score:
  band: thin
  composite: 36.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.83
      facet: regulatory
      mean: 15.1
      score: 20.6
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 36.57
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 36.68
  coverage:
    artifact_dirs: 31
    catalog_earned: 36.5
    catalog_earned_first_party: 0.0
    catalog_gap: 78.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 31.8
    contract_quality: 49.7
    developer_ergonomics: 57.6
    discoverability: 57.1
    operational_transparency: 23.8
  previous_composite: 36.7
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 4
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 20.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/express-gateway/express-gateway-2026-06-20T180941.png
security:
- kind: authentication
  name: Express Gateway Authentication
  slug: express-gateway-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Express Gateway Domain Security
  slug: express-gateway-domain-security
  summary_line: TLSv1.3 · HSTS
skill_count: 2
skills:
- name: express-gateway-manage-scopes
  slug: express-gateway-manage-scopes
  url: https://artifacts.apis.io/express-gateway/skills/express-gateway-manage-scopes.md
- name: express-gateway-onboard-api-consumer
  slug: express-gateway-onboard-api-consumer
  url: https://artifacts.apis.io/express-gateway/skills/express-gateway-onboard-api-consumer.md
slug: express-gateway
tags:
- API Composition
- API Gateway
- BFF
- Open Source
- Microservices
- Authentication
- Node.js
- Reverse Proxy
website: https://www.express-gateway.io/
---
