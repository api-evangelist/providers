---
access_model:
  confidence: medium
  label: Requires approval
  onboarding: approval
  pricing: unknown
  public: false
  source:
  - plans
  - authentication
  - rate-limits
  - security
  - sandbox
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: three_quarters
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: verified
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
    pagination_ratio: paginated
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 54.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 4
  human_in_the_loop: 2
  name: Amperity Agentic Access
  operation_count: 19
  slug: amperity-agentic-access
  summary_line: 19 operations · 4 acting · 2 human-in-the-loop
api_count: 2
apis:
- description: Amperity's official hosted remote Model Context Protocol server. A single public endpoint at https://mcp.amperity.com routes each request to the Amperity stack holding the calling user's tenant, and e
  name: Amperity MCP Server
  slug: amperity-mcp-server
- description: RESTful API for real-time access to unified customer profiles. List indexes, fetch an index, and read paginated customer profiles (or a single profile) for personalization and downstream activation. J
  name: Amperity Profile API
  slug: amperity-profile-api
- description: Low-latency, high-throughput REST API for real-time ingestion of event data from external systems into Amperity. POST JSON or XML payloads (up to 1 MB) to a tenant-specific stream. JWT bearer auth wit
  name: Amperity Streaming API
  slug: amperity-streaming-api
- baseURL: https://app.amperity.com/api
  baseurl_source: declared
  description: Return records for user activity that occurred in your tenant.
  name: Amperity Audit Events API
  phrasing_intents:
  - id: list-events
    intent: List audit events
    question: Who changed what in my Amperity tenant?
  phrasing_ops: 1
  slug: amperity-audit-events-api
- baseURL: https://app.amperity.com/api
  baseurl_source: declared
  description: Return information about campaigns and campaign drafts.
  name: Amperity Campaigns API
  phrasing_intents:
  - id: list-campaign-draft
    intent: List draft campaigns
    question: Which campaigns are still in draft?
  - id: list-campaign
    intent: List published campaigns
    question: What campaigns have been sent out?
  phrasing_ops: 2
  slug: amperity-campaigns-api
- baseURL: https://app.amperity.com/api
  baseurl_source: declared
  description: Return details about ingest jobs.
  name: Amperity Ingest API
  phrasing_intents:
  - id: list-ingest-jobs
    intent: List recent data ingest jobs
    question: Which data ingest jobs ran in my tenant over the last 7 days?
  - id: get-ingest-job
    intent: Get an ingest job's details
    question: How many records, files and feeds did a specific ingest job process?
  phrasing_ops: 2
  slug: amperity-ingest-api
- baseURL: https://app.amperity.com/api
  baseurl_source: declared
  description: Return a list of segments available in your tenant.
  name: Amperity Segments API
  phrasing_intents:
  - id: list-segment
    intent: List segments in the tenant
    question: Which segments exist in my Amperity tenant?
  phrasing_ops: 1
  slug: amperity-segments-api
- baseURL: https://app.amperity.com/api
  baseurl_source: declared
  description: List, run, and stop workflows.
  name: Amperity Workflow API
  phrasing_intents:
  - id: list-workflows
    intent: List workflow runs
    question: Which workflows ran between two dates?
  - id: run-workflow
    intent: Run a workflow
    question: How do I start a courier group or campaign?
  - id: get-workflow
    intent: Get a workflow run
    question: What state is a workflow in?
  - id: stop-workflow
    intent: Stop a running workflow
    question: How do I stop a workflow that's still running?
  phrasing_ops: 4
  slug: amperity-workflow-api
artifact_total: 23
asyncapis:
- description: ''
  name: Amperity Webhooks
  slug: amperity-webhooks
collections:
- collection_type: open
  name: Amperity API
  slug: open-amperity-control-plane-2024-04-01
- collection_type: open
  name: Amperity API (Unstable)
  slug: open-amperity-control-plane-unstable
common:
- group: company
  title: ''
  type: Blog
  url: https://amperity.com/blog
- group: other
  href: https://artifacts.apis.io/amperity/capabilities/amperity-capability-edges.yml
  title: Amperity Business Capability Map
  type: CapabilityMap
  url: capabilities/amperity-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/amperity/agentic-access/amperity-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/amperity-agentic-access.yml
- group: company
  title: ''
  type: Website
  url: https://www.amperity.com
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.amperity.com
- group: docs
  title: ''
  type: Documentation
  url: https://docs.amperity.com
- group: docs
  title: ''
  type: APIReference
  url: https://docs.amperity.com/reference/api.html
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.amperity.com/api/overview.html
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/amperity
- group: operate
  title: ''
  type: StatusPage
  url: https://status.amperity.com
- group: operate
  title: ''
  type: Deprecation
  url: https://docs.amperity.com/api/versioning.html
- group: agent
  href: https://artifacts.apis.io/amperity/llms/amperity-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/amperity-llms.txt
- group: auth
  href: https://artifacts.apis.io/amperity/authentication/amperity-authentication.yml
  title: ''
  type: Authentication
  url: authentication/amperity-authentication.yml
- group: design
  href: https://artifacts.apis.io/amperity/conventions/amperity-conventions.yml
  title: ''
  type: Conventions
  url: conventions/amperity-conventions.yml
- group: design
  href: https://artifacts.apis.io/amperity/errors/amperity-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/amperity-problem-types.yml
- group: design
  href: https://artifacts.apis.io/amperity/lifecycle/amperity-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/amperity-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/amperity/changelog/amperity-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/amperity-changelog.yml
- group: design
  href: https://artifacts.apis.io/amperity/conformance/amperity-conformance.yml
  title: ''
  type: Conformance
  url: conformance/amperity-conformance.yml
- group: design
  href: https://artifacts.apis.io/amperity/data-model/amperity-data-model.yml
  title: ''
  type: DataModel
  url: data-model/amperity-data-model.yml
- group: agent
  href: https://artifacts.apis.io/amperity/mcp/amperity-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/amperity-mcp.yml
- group: agent
  href: https://artifacts.apis.io/amperity/well-known/amperity-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/amperity-well-known.yml
- group: auth
  href: https://artifacts.apis.io/amperity/security/amperity-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/amperity-domain-security.yml
- group: docs
  href: https://artifacts.apis.io/amperity/openapi/_original/amperity-control-plane-2024-04-01-openapi.json
  title: ''
  type: OpenAPI
  url: openapi/_original/amperity-control-plane-2024-04-01-openapi.json
- group: other
  href: https://artifacts.apis.io/amperity/overlays/amperity-control-plane-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/amperity-control-plane-overlay.yaml
- group: build
  href: https://artifacts.apis.io/amperity/mcp/amperity-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/amperity-tool-crosswalk.yml
- group: build
  href: https://artifacts.apis.io/amperity/packages/amperity-packages.yml
  title: ''
  type: Packages
  url: packages/amperity-packages.yml
- group: build
  href: https://artifacts.apis.io/amperity/cli/amperity-cli.yml
  title: ''
  type: CLI
  url: cli/amperity-cli.yml
- group: operate
  href: https://artifacts.apis.io/amperity/rate-limits/amperity-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/amperity-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/amperity/plans/amperity-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/amperity-plans-pricing.yml
- group: start
  href: https://artifacts.apis.io/amperity/sandbox/amperity-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/amperity-sandbox.yml
- group: agent
  href: https://artifacts.apis.io/amperity/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/amperity/asyncapi/amperity-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/amperity-webhooks.yml
- group: auth
  href: https://artifacts.apis.io/amperity/security/amperity-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/amperity-trust-center.yml
- group: auth
  title: ''
  type: Compliance
  url: https://trust.amperity.com/
- group: operate
  href: https://artifacts.apis.io/amperity/deprecation/amperity-deprecation-policy.yml
  title: ''
  type: DeprecationSchedule
  url: deprecation/amperity-deprecation-policy.yml
created: '2026-07-17'
description: 'Amperity is a Seattle-based customer data platform (CDP) that helps consumer brands build accurate, unified customer profiles by stitching together fragmented first-party data from across their systems. Using AI-powered identity resolution (its patented Stitch technology), Amperity assembles a durable Customer 360 that powers segmentation, marketing campaigns, personalization, analytics, and activation to downstream destinations. For developers, Amperity exposes three public REST APIs: the Amperity API for programmatic access to tenant resources (campaigns, segments, ingest jobs, audit events, and workflow runs), the Profile API for real-time access to unified customer profiles by index, and the Streaming API for low-latency, high-throughput ingestion of events from external systems. Amperity publishes a downloadable OpenAPI 3.0.3 document for the Amperity API plus a separate unstable preview spec, and it hosts an official remote Model Context Protocol server at mcp.amperity.com
  exposing more than 200 tools across databases, queries, Stitch identity resolution, couriers, destinations, campaigns, journeys and predictive models, gated by OAuth2 authorization-code with PKCE and per-session safety modes. The REST APIs use OAuth2 client-credentials tokens (JWT bearer), cursor pagination, date-based versioning via an api-version header, and an RFC 8594 deprecation/sunset policy. Amperity serves retail, travel, hospitality, financial services, and other consumer-facing verticals.'
finops:
- has_sources: true
  method: derived
  name: Amperity Finops
  primary_unit: ''
  service_category: ''
  slug: amperity-finops
  template: true
image: https://docs.amperity.com/_static/icon-light.svg
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.amperity.com over HTTP; 227 tools listed.
  name: Amperity MCP Server
  slug: amperity
modified: '2026-10-06'
name: Amperity
nav: Providers
network: true
overview: 'Amperity publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 8 APIs, including Audit Events API, Campaigns API, Ingest API, and 5 more. Tagged areas include Company, Enterprise, Customer Data Platform, CDP, and Identity Resolution.


  The Amperity catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Amperity''s developer surface includes engineering blog, documentation, API reference, getting-started guide, authentication, changelog, CLI, and 28 more developer resources.'
plans:
- name: Amperity Plans Pricing
  plan_count: 0
  slug: amperity-plans-pricing
random_paper: 35
rate_limits:
- limit_count: 4
  name: Amperity Rate Limits
  slug: amperity-rate-limits
rules:
- authorship: generated
  effective_rule_count: 108
  extends:
  - spectral:oas
  name: Amperity API Rules
  rule_count: 67
  severity_counts:
    error: 63
    hint: 0
    info: 2
    warn: 2
  slug: amperity-rules
score:
  band: developing
  composite: 53.5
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
    base: 53.95
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 53.53
  coverage:
    artifact_dirs: 38
    catalog_earned: 53.5
    catalog_earned_first_party: 12.0
    catalog_gap: 61.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 12.8
    contract_governance: 31.8
    contract_quality: 61.1
    developer_ergonomics: 69.2
    discoverability: 73.2
    operational_transparency: 85.7
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 53.5
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 5
    mcp: first-party
    skills: derived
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
screenshot: https://apis.io/screenshots/amperity/amperity-2026-07-25T200122.png
security:
- kind: authentication
  name: Amperity Authentication
  slug: amperity-authentication
  summary_line: oauth2/http · 2 schemes
- kind: domain-security
  name: Amperity Domain Security
  slug: amperity-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Amperity Trust Center
  slug: amperity-trust-center
  summary_line: trust center published
skill_count: 3
skills:
- name: Operate Amperity safely over MCP
  slug: amperity-mcp-safe-operation
  url: https://artifacts.apis.io/amperity/skills/amperity-mcp-safe-operation.md
- name: Paginate any Amperity list endpoint
  slug: amperity-paginate-list-endpoints
  url: https://artifacts.apis.io/amperity/skills/amperity-paginate-list-endpoints.md
- name: Run and monitor an Amperity workflow
  slug: amperity-run-and-monitor-workflow
  url: https://artifacts.apis.io/amperity/skills/amperity-run-and-monitor-workflow.md
slug: amperity
tags:
- Company
- Enterprise
- Customer Data Platform
- CDP
- Identity Resolution
- Customer 360
- Marketing
- Data
- Profiles
- Analytics
- MCP
- Agents
- Retail
- Identity
website: https://www.amperity.com
---
