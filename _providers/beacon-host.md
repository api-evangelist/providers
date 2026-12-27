---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Open access
  onboarding: open
  pricing: freemium
  public: true
  source:
  - plans
  - authentication
  - rate-limits
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-native
  dimensions:
    agent_card: flavored
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: three_quarters
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: verified
    markdown_negotiation: true
    mcp_registry_listing: hosted
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: paginated
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: verified
    spec_presence: true
    unattended_agent_grants: na
    usage_api: true
    well_known_catalog: true
  schema_version: '0.2'
  score: 52.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 37
  human_in_the_loop: 0
  name: beacon.host Agentic Access
  operation_count: 64
  slug: beacon-host-agentic-access
  summary_line: 64 operations · 37 acting
api_count: 1
apis:
- description: 'Remote Streamable HTTP MCP server (no OAuth) exposing publish_site, get_site and get_docs so MCP clients can publish files to a live beacon.host URL without curl; anonymous by default, or send a chk_ '
  name: beacon.host MCP Server
  slug: beacon-host-mcp
- baseURL: https://beacon.host
  baseurl_source: declared
  description: The signed-in account, its usage, and the service limits.
  name: beacon.host Account API
  slug: beacon-host-account-api
- baseURL: https://beacon.host
  baseurl_source: declared
  description: Email-code sign-in. Sign up and log in are the same two calls; there is no password.
  name: beacon.host Auth API
  slug: beacon-host-auth-api
- baseURL: https://beacon.host
  baseurl_source: declared
  description: 'Beacon Plus ($4 a month; your first month is $1) through Stripe: checkout, billing portal and billing status. Only the account owner subscribes; never start or pay a checkout for them. https://beacon.'
  name: beacon.host Billing API
  slug: beacon-host-billing-api
- baseURL: https://beacon.host
  baseurl_source: declared
  description: Static sites at https://<slug>.beacon.host. Anonymous creates need no auth and return a claim token.
  name: beacon.host Sites API
  slug: beacon-host-sites-api
- baseURL: https://beacon.host
  baseurl_source: declared
  description: 'Worker D1 bindings, migrations, queries, exports and operations. Requires the owning account''s API key. D1 comes with Beacon Plus: check storage.d1 in GET /v1/capabilities.'
  name: beacon.host Storage API
  slug: beacon-host-storage-api
- baseURL: https://beacon.host
  baseurl_source: declared
  description: 'Every publish is a version: create, upload files, finalize to go live, roll back.'
  name: beacon.host Versions API
  slug: beacon-host-versions-api
- baseURL: https://beacon.host
  baseurl_source: declared
  description: 'Cloudflare Workers at https://<slug>.worker.beacon.host: deploy, secrets, live logs, cron triggers. Needs an API key. Error codes: https://beacon.host/docs#error-codes'
  name: beacon.host Workers API
  slug: beacon-host-workers-api
artifact_total: 29
common:
- group: agent
  href: https://artifacts.apis.io/beacon-host/agentic-access/beacon-host-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/beacon-host-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/beacon-host/rate-limits/beacon-host-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/beacon-host-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/beacon-host/plans/beacon-host-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/beacon-host-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/beacon-host/rules/beacon-host-rules.yml
  title: ''
  type: Spectral
  url: rules/beacon-host-rules.yml
- group: design
  href: https://artifacts.apis.io/beacon-host/json-ld/beacon-host-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/beacon-host-context.jsonld
- group: design
  href: https://artifacts.apis.io/beacon-host/vocabulary/beacon-host-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/beacon-host-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/beacon-host/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/beacon-host/data-model/beacon-host-data-model.yml
  title: ''
  type: DataModel
  url: data-model/beacon-host-data-model.yml
- group: build
  href: https://artifacts.apis.io/beacon-host/cli/beacon-host-cli.yml
  title: ''
  type: CLI
  url: cli/beacon-host-cli.yml
- group: design
  href: https://artifacts.apis.io/beacon-host/conventions/beacon-host-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/beacon-host-conventions.yml
- group: design
  href: https://artifacts.apis.io/beacon-host/conventions/beacon-host-conventions.yml
  title: ''
  type: Conventions
  url: conventions/beacon-host-conventions.yml
- group: design
  href: https://artifacts.apis.io/beacon-host/lifecycle/beacon-host-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/beacon-host-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/beacon-host/errors/beacon-host-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/beacon-host-error-codes.yml
- group: design
  href: https://artifacts.apis.io/beacon-host/errors/beacon-host-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/beacon-host-problem-types.yml
- group: design
  href: https://artifacts.apis.io/beacon-host/conformance/beacon-host-conformance.yml
  title: ''
  type: Conformance
  url: conformance/beacon-host-conformance.yml
- group: agent
  href: https://artifacts.apis.io/beacon-host/llms/beacon-host-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/beacon-host-llms.txt
- group: other
  href: https://artifacts.apis.io/beacon-host/a2a/beacon-host-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/beacon-host-a2a.yml
- group: build
  href: https://artifacts.apis.io/beacon-host/mcp/beacon-host-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/beacon-host-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/beacon-host/mcp/beacon-host-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/beacon-host-mcp.yml
- group: agent
  href: https://artifacts.apis.io/beacon-host/well-known/beacon-host-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/beacon-host-well-known.yml
- group: other
  href: https://artifacts.apis.io/beacon-host/hosts/beacon-host-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/beacon-host-hosts.yml
- group: build
  href: https://artifacts.apis.io/beacon-host/integrations/beacon-host-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/beacon-host-integration-edges.yml
- group: build
  href: https://artifacts.apis.io/beacon-host/packages/beacon-host-packages.yml
  title: ''
  type: SDKs
  url: packages/beacon-host-packages.yml
- group: build
  href: https://artifacts.apis.io/beacon-host/packages/beacon-host-packages.yml
  title: ''
  type: Packages
  url: packages/beacon-host-packages.yml
- group: auth
  href: https://artifacts.apis.io/beacon-host/authentication/beacon-host-authentication.yml
  title: ''
  type: Authentication
  url: authentication/beacon-host-authentication.yml
- group: auth
  href: https://artifacts.apis.io/beacon-host/security/beacon-host-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/beacon-host-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://beacon.host/
- group: docs
  title: ''
  type: Documentation
  url: https://beacon.host/docs
- group: docs
  title: ''
  type: APIReference
  url: https://beacon.host/docs
- group: start
  title: ''
  type: GettingStarted
  url: https://beacon.host/guides
- group: commercial
  title: ''
  type: Pricing
  url: https://beacon.host/pricing
- group: start
  title: ''
  type: Login
  url: https://beacon.host/dashboard
- group: commercial
  title: ''
  type: TermsOfService
  url: https://beacon.host/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://beacon.host/privacy
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/beacon-host
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://beacon.host/privacy
- group: other
  title: ''
  type: Subprocessors
  url: https://beacon.host/privacy
created: '2026-12-23'
description: 'beacon.host is web hosting built for AI agents: an agent can publish an HTML report, dashboard, PDF, image or static site to a live HTTPS URL at <slug>.beacon.host in one call with no account (anonymous sites last 24 hours and carry a claim link), or sign in with an emailed code to get an API key for permanent sites, versions, rollback, password protection and expiry. It also deploys Cloudflare Workers as API backends and webhook receivers at <slug>.worker.beacon.host, with secrets, cron triggers, logs and, on the Beacon Plus plan, D1 SQL databases. It publishes an OpenAPI 3.1 contract, an llms.txt, an agent skill, a remote MCP server and a CLI. Listed in the A2A registry under the provider name Block Proof Tools; the site footer''s Company link points to Vibecode (vibecode.dev).'
image: https://beacon.host/og.png
json_schemas:
- name: Billing
  property_count: 8
  slug: beacon-host-billing
- name: PlanLimits
  property_count: 9
  slug: beacon-host-plan-limits
- name: StorageBinding
  property_count: 21
  slug: beacon-host-storage-binding
- name: WorkerDeployment
  property_count: 16
  slug: beacon-host-worker-deployment
- name: WorkerOperation
  property_count: 13
  slug: beacon-host-worker-operation
- name: WorkerState
  property_count: 6
  slug: beacon-host-worker-state
jsonld:
- class_count: 22
  name: Beacon Host Context
  property_count: 136
  slug: beacon-host-context
layout: provider
mcp_servers:
- description: Remote MCP server at beacon.host over streamable HTTP; 3 tools listed.
  name: beacon.host MCP Server
  slug: beacon-host
modified: '2026-12-23'
name: beacon.host
nav: Providers
network: true
overview: 'beacon.host publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 8 APIs, including Account API, Auth API, Billing API, and 5 more. Tagged areas include Company, Web Hosting, Static Sites, Serverless, and AI Agents.


  The beacon.host catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  beacon.host''s developer surface includes CLI, authentication, documentation, API reference, getting-started guide, pricing, and 31 more developer resources.'
plans:
- name: beacon.host Plans Pricing
  plan_count: 2
  slug: beacon-host-plans-pricing
random_paper: 27
rate_limits:
- limit_count: 11
  name: beacon.host Rate Limits
  slug: beacon-host-rate-limits
rules:
- authorship: generated
  effective_rule_count: 102
  extends:
  - spectral:oas
  name: beacon.host API Rules
  rule_count: 61
  severity_counts:
    error: 49
    hint: 0
    info: 2
    warn: 10
  slug: beacon-host-rules
score:
  band: strong
  composite: 62.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.65
      facet: regulatory
      mean: 15.1
      score: 26.1
      weight: 0.15
    - against: peer mean
      contribution: 3.18
      facet: upsert
      mean: 7.06
      score: 38.9
      weight: 0.1
    base: 57.25
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 62.09
  coverage:
    artifact_dirs: 27
    catalog_earned: 82.8
    catalog_earned_first_party: 20.0
    catalog_gap: 32.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 53.2
    contract_governance: 22.0
    contract_quality: 78.5
    developer_ergonomics: 57.6
    discoverability: 85.0
    operational_transparency: 33.3
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 7
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 26.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 38.9
security:
- kind: authentication
  name: beacon.host Authentication
  slug: beacon-host-authentication
  summary_line: apiKey/http · 2 schemes
- kind: domain-security
  name: beacon.host Domain Security
  slug: beacon-host-domain-security
  summary_line: TLSv1.3 · DMARC
skill_count: 7
skills:
- name: beacon-host-billing-portal
  slug: beacon-host-billing-portal
  url: https://artifacts.apis.io/beacon-host/skills/beacon-host-billing-portal.md
- name: beacon-host-create-site-and-publish
  slug: beacon-host-create-site-and-publish
  url: https://artifacts.apis.io/beacon-host/skills/beacon-host-create-site-and-publish.md
- name: beacon-host-delete-detached-d1-database
  slug: beacon-host-delete-detached-d1-database
  url: https://artifacts.apis.io/beacon-host/skills/beacon-host-delete-detached-d1-database.md
- name: beacon-host-deploy-a-worker-backend
  slug: beacon-host-deploy-a-worker-backend
  url: https://artifacts.apis.io/beacon-host/skills/beacon-host-deploy-a-worker-backend.md
- name: beacon-host-deploy-worker
  slug: beacon-host-deploy-worker
  url: https://artifacts.apis.io/beacon-host/skills/beacon-host-deploy-worker.md
- name: beacon-host-publish-a-site-anonymously
  slug: beacon-host-publish-a-site-anonymously
  url: https://artifacts.apis.io/beacon-host/skills/beacon-host-publish-a-site-anonymously.md
- name: beacon-host-update-and-roll-back-a-site
  slug: beacon-host-update-and-roll-back-a-site
  url: https://artifacts.apis.io/beacon-host/skills/beacon-host-update-and-roll-back-a-site.md
slug: beacon-host
tags:
- Company
- Web Hosting
- Static Sites
- Serverless
- AI Agents
- MCP
- Cloudflare Workers
- Developer Tools
website: https://beacon.host/
---
