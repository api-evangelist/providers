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
  - scopes
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: true
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 54.5
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: A remote Model Context Protocol endpoint served by the Flume Console at /api/v1/context/mcp. It is protected by OAuth 2.0 and advertises RFC 9728 protected-resource metadata, returning a 401 with a WW
  name: Flume Context MCP Server
  slug: flume-context-mcp-server
- baseURL: https://console.flumehealth.com/
  baseurl_source: declared
  description: The Account Contracts API from Flume Health — 2 operation(s) for account contracts.
  name: Flume Health Account Contracts API
  slug: flume-health-account-contracts-api
- baseURL: https://console.flumehealth.com/
  baseurl_source: declared
  description: The Accounts API from Flume Health — 4 operation(s) for accounts.
  name: Flume Health Accounts API
  slug: flume-health-accounts-api
- baseURL: https://console.flumehealth.com/
  baseurl_source: declared
  description: The AutomapJobs API from Flume Health — 3 operation(s) for automapjobs.
  name: Flume Health Automap Jobs API
  slug: flume-health-automapjobs-api
- baseURL: https://console.flumehealth.com/
  baseurl_source: declared
  description: The Connections API from Flume Health — 2 operation(s) for connections.
  name: Flume Health Connections API
  slug: flume-health-connections-api
- baseURL: https://console.flumehealth.com/
  baseurl_source: declared
  description: The Context Discovery API from Flume Health — 17 operation(s) for context discovery.
  name: Flume Health Context Discovery API
  slug: flume-health-context-discovery-api
- baseURL: https://console.flumehealth.com/
  baseurl_source: declared
  description: The Context Graph API from Flume Health — 3 operation(s) for context graph.
  name: Flume Health Context Graph API
  slug: flume-health-context-graph-api
- baseURL: https://console.flumehealth.com/
  baseurl_source: declared
  description: The Context Knowledge API from Flume Health — 25 operation(s) for context knowledge.
  name: Flume Health Context Knowledge API
  slug: flume-health-context-knowledge-api
- baseURL: https://console.flumehealth.com/
  baseurl_source: declared
  description: The Endpoint Maps API from Flume Health — 2 operation(s) for endpoint maps.
  name: Flume Health Endpoint Maps API
  slug: flume-health-endpoint-maps-api
- baseURL: https://console.flumehealth.com/
  baseurl_source: declared
  description: The Endpoints API from Flume Health — 23 operation(s) for endpoints.
  name: Flume Health Endpoints API
  slug: flume-health-endpoints-api
- baseURL: https://console.flumehealth.com/
  baseurl_source: declared
  description: The Flags API from Flume Health — 2 operation(s) for flags.
  name: Flume Health Flags API
  slug: flume-health-flags-api
- baseURL: https://console.flumehealth.com/
  baseurl_source: declared
  description: The Jobs v2 API from Flume Health — 3 operation(s) for jobs v2.
  name: Flume Health Jobs v2 API
  slug: flume-health-jobs-v2-api
- baseURL: https://console.flumehealth.com/
  baseurl_source: declared
  description: The Objects API from Flume Health — 5 operation(s) for objects.
  name: Flume Health Objects API
  slug: flume-health-objects-api
- baseURL: https://console.flumehealth.com/
  baseurl_source: declared
  description: The Reports API from Flume Health — 1 operation(s) for reports.
  name: Flume Health Reports API
  slug: flume-health-reports-api
- baseURL: https://console.flumehealth.com/
  baseurl_source: declared
  description: The Shards API from Flume Health — 2 operation(s) for shards.
  name: Flume Health Shards API
  slug: flume-health-shards-api
- baseURL: https://console.flumehealth.com/
  baseurl_source: declared
  description: The SourceFile API from Flume Health — 4 operation(s) for sourcefile.
  name: Flume Health Source File API
  slug: flume-health-sourcefile-api
- baseURL: https://console.flumehealth.com/
  baseurl_source: declared
  description: The Telemetry API from Flume Health — 1 operation(s) for telemetry.
  name: Flume Health Telemetry API
  slug: flume-health-telemetry-api
- baseURL: https://console.flumehealth.com/
  baseurl_source: declared
  description: The Transactions API from Flume Health — 2 operation(s) for transactions.
  name: Flume Health Transactions API
  slug: flume-health-transactions-api
- baseURL: https://console.flumehealth.com/
  baseurl_source: declared
  description: The Users API from Flume Health — 5 operation(s) for users.
  name: Flume Health Users API
  slug: flume-health-users-api
- baseURL: https://console.flumehealth.com/
  baseurl_source: declared
  description: The WorkerSizes API from Flume Health — 2 operation(s) for workersizes.
  name: Flume Health Worker Sizes API
  slug: flume-health-workersizes-api
- baseURL: https://console.flumehealth.com/api/v1/context/mcp
  baseurl_source: declared
  description: The Account Access API from Flume Health — 4 operation(s) for account access.
  name: Flume Health Account Access API
  slug: flume-health-account-access-api
- baseURL: https://console.flumehealth.com/api/v1/context/mcp
  baseurl_source: declared
  description: The Budget API from Flume Health — 3 operation(s) for budget.
  name: Flume Health Budget API
  slug: flume-health-budget-api
- baseURL: https://console.flumehealth.com/api/v1/context/mcp
  baseurl_source: declared
  description: The Context Conversations API from Flume Health — 8 operation(s) for context conversations.
  name: Flume Health Context Conversations API
  slug: flume-health-context-conversations-api
- baseURL: https://console.flumehealth.com/api/v1/context/mcp
  baseurl_source: declared
  description: The Context Grants API from Flume Health — 2 operation(s) for context grants.
  name: Flume Health Context Grants API
  slug: flume-health-context-grants-api
- baseURL: https://console.flumehealth.com/api/v1/context/mcp
  baseurl_source: declared
  description: The Context Workspaces API from Flume Health — 13 operation(s) for context workspaces.
  name: Flume Health Context Workspaces API
  slug: flume-health-context-workspaces-api
- baseURL: https://console.flumehealth.com/api/v1/context/mcp
  baseurl_source: declared
  description: The knowledge API from Flume Health — 3 operation(s) for knowledge.
  name: Flume Health Knowledge API
  slug: flume-health-knowledge-api
artifact_total: 39
common:
- group: other
  href: https://artifacts.apis.io/flume-health/capabilities/flume-health-capability-edges.yml
  title: Flume Health Business Capability Map
  type: CapabilityMap
  url: capabilities/flume-health-capability-edges.yml
- group: auth
  href: https://artifacts.apis.io/flume-health/security/flume-health-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/flume-health-trust-center.yml
- group: company
  title: ''
  type: Website
  url: https://www.flumehealth.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://www.flumehealth.com/developers
- group: docs
  title: ''
  type: Documentation
  url: https://docs.flumehealth.com/
- group: docs
  title: ''
  type: APIReference
  url: https://console.flumehealth.com/api/docs
- group: operate
  title: ''
  type: Support
  url: https://support.flumehealth.com/portal/en/home
- group: operate
  title: ''
  type: StatusPage
  url: https://status.flumehealth.com/
- group: start
  title: ''
  type: Login
  url: https://console.flumehealth.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.flumehealth.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.flumehealth.com/privacy
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/flumehealth
- group: agent
  href: https://artifacts.apis.io/flume-health/mcp/flume-health-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/flume-health-mcp.yml
- group: build
  href: https://artifacts.apis.io/flume-health/mcp/flume-health-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/flume-health-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/flume-health/well-known/flume-health-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/flume-health-well-known.yml
- group: auth
  href: https://artifacts.apis.io/flume-health/authentication/flume-health-authentication.yml
  title: ''
  type: Authentication
  url: authentication/flume-health-authentication.yml
- group: auth
  href: https://artifacts.apis.io/flume-health/scopes/flume-health-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/flume-health-scopes.yml
- group: design
  href: https://artifacts.apis.io/flume-health/conventions/flume-health-conventions.yml
  title: ''
  type: Conventions
  url: conventions/flume-health-conventions.yml
- group: design
  href: https://artifacts.apis.io/flume-health/errors/flume-health-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/flume-health-problem-types.yml
- group: design
  href: https://artifacts.apis.io/flume-health/data-model/flume-health-data-model.yml
  title: ''
  type: DataModel
  url: data-model/flume-health-data-model.yml
- group: design
  href: https://artifacts.apis.io/flume-health/lifecycle/flume-health-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/flume-health-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/flume-health/conformance/flume-health-conformance.yml
  title: ''
  type: Conformance
  url: conformance/flume-health-conformance.yml
- group: auth
  href: https://artifacts.apis.io/flume-health/conformance/flume-health-conformance.yml
  title: ''
  type: Compliance
  url: conformance/flume-health-conformance.yml
- group: auth
  href: https://artifacts.apis.io/flume-health/security/flume-health-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/flume-health-domain-security.yml
- group: other
  href: https://artifacts.apis.io/flume-health/overlays/flume-health-console-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/flume-health-console-api-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/flume-health/llms/flume-health-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/flume-health-llms.txt
- group: agent
  href: https://artifacts.apis.io/flume-health/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: build
  href: https://artifacts.apis.io/flume-health/packages/flume-health-packages.yml
  title: ''
  type: Packages
  url: packages/flume-health-packages.yml
- group: commercial
  href: https://artifacts.apis.io/flume-health/plans/flume-health-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/flume-health-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/flume-health/rate-limits/flume-health-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/flume-health-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/flume-health/terms/flume-health-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/flume-health-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/flume-health/privacy/flume-health-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/flume-health-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/flume-health/compliance/flume-health-compliance.yml
  title: ''
  type: Attestations
  url: compliance/flume-health-compliance.yml
- group: other
  href: https://artifacts.apis.io/flume-health/eligibility/flume-health-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/flume-health-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/flume-health/ai-preferences/flume-health-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/flume-health-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/flume-health/data-license/flume-health-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/flume-health-data-license.yml
created: '2026-08-16'
description: Flume Health is a New York based healthcare data platform for the payer ecosystem. Its Relay product is an integration platform (iPaaS) that maps eligibility, claims, and other health plan data between source and destination Endpoints — SFTP, cloud storage, databases, Snowflake, and APIs — through a canonical Flume Data Model, with Connections, Shards, Transactions, and mapping jobs managed from the Flume Console. A newer Context layer adds a knowledge graph over a customer's data estate, natural-language query, and domain agents for actuarial, claims, coding, and compliance work, exposed to AI clients through an OAuth-protected Model Context Protocol endpoint. The public Flume Console API is a 153-operation Swagger 2.0 contract served from console.flumehealth.com, authenticated with OpenID Connect / OAuth 2.0 at auth.flumehealth.com. Flume sold its third-party administrator operations to Vitori Health in 2023 to focus on the software platform.
finops:
- has_sources: true
  method: derived
  name: Flume Health Finops
  primary_unit: ''
  service_category: ''
  slug: flume-health-finops
  template: true
image: https://flumehealth.com/og-image.png
layout: provider
mcp_servers:
- description: 'Flume Health runs a remote Model Context Protocol server at https://console.flumehealth.com/api/v1/context/mcp. It was not found in any directory, registry, docs page, or llms.txt — it was discovered '
  name: Flume Context MCP Server
  slug: flume-context-mcp-server
modified: '2026-09-16'
name: Flume Health
nav: Providers
network: true
overview: 'Flume Health publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 26 APIs, including Account Contracts API, Accounts API, Automap Jobs API, and 23 more. Tagged areas include Healthcare, Health Plans, Payers, Healthcare Data, and Data Integration.


  The Flume Health catalog on APIs.io includes 1 Spectral governance ruleset.


  Flume Health''s developer surface includes documentation, API reference, support, authentication, and 32 more developer resources.'
plans:
- name: Flume Health Plans Pricing
  plan_count: 0
  slug: flume-health-plans-pricing
random_paper: 12
rate_limits:
- limit_count: 0
  name: Flume Health Rate Limits
  slug: flume-health-rate-limits
rules:
- authorship: generated
  effective_rule_count: 99
  extends:
  - spectral:oas
  name: Flume Health API Rules
  rule_count: 58
  severity_counts:
    error: 41
    hint: 0
    info: 5
    warn: 12
  slug: flume-health-rules
scopes:
- name: Flume Health Scopes
  scope_count: 14
  slug: flume-health-scopes
  summary_line: 14 scopes · implicit
score:
  band: developing
  composite: 50.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.4
      facet: regulatory
      mean: 12.1
      score: 28.1
      weight: 0.15
    - against: peer mean
      contribution: 0.4
      facet: upsert
      mean: 7.06
      score: 11.1
      weight: 0.1
    base: 47.68
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 50.49
  coverage:
    artifact_dirs: 36
    catalog_earned: 41.5
    catalog_earned_first_party: 0.0
    catalog_gap: 73.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 59.6
    contract_governance: 31.8
    contract_quality: 55.7
    developer_ergonomics: 43.6
    discoverability: 68.3
    operational_transparency: 19.0
  previous_composite: 50.5
  provenance:
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 25
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 28.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 11.1
screenshot: https://apis.io/screenshots/flume-health/flume-health-2026-08-17T080932.png
security:
- kind: authentication
  name: Flume Health Authentication
  slug: flume-health-authentication
  summary_line: oauth2/openIdConnect · 3 schemes
- kind: domain-security
  name: Flume Health Domain Security
  slug: flume-health-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: trust-center
  name: Flume Health Trust Center
  slug: flume-health-trust-center
  summary_line: SOC 2 Type II, HITRUST CSF, HIPAA
skill_count: 4
skills:
- name: flume-health-curate-context-knowledge
  slug: flume-health-curate-context-knowledge
  url: https://artifacts.apis.io/flume-health/skills/flume-health-curate-context-knowledge.md
- name: flume-health-govern-discovery-access
  slug: flume-health-govern-discovery-access
  url: https://artifacts.apis.io/flume-health/skills/flume-health-govern-discovery-access.md
- name: flume-health-onboard-data-endpoint
  slug: flume-health-onboard-data-endpoint
  url: https://artifacts.apis.io/flume-health/skills/flume-health-onboard-data-endpoint.md
- name: flume-health-run-mapping-job
  slug: flume-health-run-mapping-job
  url: https://artifacts.apis.io/flume-health/skills/flume-health-run-mapping-job.md
slug: flume-health
tags:
- Healthcare
- Health Plans
- Payers
- Healthcare Data
- Data Integration
- iPaaS
- Eligibility
- Claims
- Knowledge Graph
- MCP
- Agent-Native
- OAuth
- Data Engineering
- Interoperability
- Authentication
website: https://www.flumehealth.com/
---
