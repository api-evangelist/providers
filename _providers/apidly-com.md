---
access_model:
  confidence: high
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: full
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: true
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: verified
    idempotency: verified
    markdown_negotiation: na
    mcp_registry_listing: listed
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: paginated
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: verified
    ratelimit_headers_declared: full
    reversibility_documented: verified
    spec_presence: true
    unattended_agent_grants: na
    usage_api: true
    well_known_catalog: true
  schema_version: '0.2'
  score: 59.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 109
  human_in_the_loop: 11
  name: Apidly Agentic Access
  operation_count: 206
  slug: apidly-com-agentic-access
  summary_line: 206 operations · 109 acting · 11 human-in-the-loop
api_count: 1
apis:
- baseURL: https://apidly.com/api/v1
  baseurl_source: declared
  description: 'The signed-in organization and its owner: profile, settings, launch defaults, team, referrals and the quickstart checklist.'
  name: Apidly Account API
  slug: apidly-com-account-api
- baseURL: https://apidly.com/api/v1
  baseurl_source: declared
  description: Keys that authenticate this API. Create, list, limit and revoke them. A key's scope (`read`, `servers`, `full`) caps what it can do.
  name: Apidly API keys API
  slug: apidly-com-api-keys-api
- baseURL: https://apidly.com/api/v1
  baseurl_source: declared
  description: Balance, top-ups, invoices, usage, statements, spending budgets and billing details.
  name: Apidly Billing API
  slug: apidly-com-billing-api
- baseURL: https://apidly.com/api/v1
  baseurl_source: declared
  description: 'What you can launch: GPU plans with live availability and prices, regions, hardware benchmarks and the public plans feed.'
  name: Apidly Catalogue API
  slug: apidly-com-catalogue-api
- baseURL: https://apidly.com/api/v1
  baseurl_source: declared
  description: 'Serverless endpoints: autoscaled workers behind an HTTPS address, with jobs, rollouts, logs and metrics.'
  name: Apidly Endpoints API
  slug: apidly-com-endpoints-api
- baseURL: https://apidly.com/api/v1
  baseurl_source: declared
  description: Server groups that keep a number of identical servers running and replace the ones that stop.
  name: Apidly Groups API
  slug: apidly-com-groups-api
- baseURL: https://apidly.com/api/v1
  baseurl_source: declared
  description: 'The API itself: this document, health and version information.'
  name: Apidly Meta API
  slug: apidly-com-meta-api
- baseURL: https://apidly.com/api/v1
  baseurl_source: declared
  description: Credentials for private container registries, used when a template or server pulls an image.
  name: Apidly Registries API
  slug: apidly-com-registries-api
- baseURL: https://apidly.com/api/v1
  baseurl_source: declared
  description: 'Launch requests and deployments: the record of each server you asked for, including reviews, failures and alternatives.'
  name: Apidly Requests API
  slug: apidly-com-requests-api
- baseURL: https://apidly.com/api/v1
  baseurl_source: declared
  description: 'Encrypted values that servers and endpoints read as environment variables. Values are write-only: reads return names, never contents.'
  name: Apidly Secrets API
  slug: apidly-com-secrets-api
- baseURL: https://apidly.com/api/v1
  baseurl_source: declared
  description: 'GPU servers: launch, start, stop, restart, destroy, logs, metrics, ports, automation and server groups of related operations.'
  name: Apidly Servers API
  slug: apidly-com-servers-api
- baseURL: https://apidly.com/api/v1
  baseurl_source: declared
  description: Public keys installed on servers you launch. Manage the keys of your organization and the ones a server carries.
  name: Apidly SSH keys API
  slug: apidly-com-ssh-keys-api
- baseURL: https://apidly.com/api/v1
  baseurl_source: declared
  description: Volumes that outlive a server, and copies between servers.
  name: Apidly Storage API
  slug: apidly-com-storage-api
- baseURL: https://apidly.com/api/v1
  baseurl_source: declared
  description: Support tickets and the activity log of your organization.
  name: Apidly Support API
  slug: apidly-com-support-api
- baseURL: https://apidly.com/api/v1
  baseurl_source: declared
  description: Ready-made server setups (image, ports, start command) from the public catalogue, plus your organization's own templates and sharing links.
  name: Apidly Templates API
  slug: apidly-com-templates-api
- baseURL: https://apidly.com/api/v1
  baseurl_source: declared
  description: Signed HTTP callbacks for events in your organization, with delivery history and test sends.
  name: Apidly Webhooks API
  slug: apidly-com-webhooks-api
artifact_total: 36
asyncapis:
- description: ''
  name: Apidly Com Webhooks
  slug: apidly-com-webhooks
common:
- group: agent
  href: https://artifacts.apis.io/apidly-com/agentic-access/apidly-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/apidly-com-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/apidly-com/rate-limits/apidly-com-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/apidly-com-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/apidly-com/plans/apidly-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/apidly-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/apidly-com/rules/apidly-com-rules.yml
  title: ''
  type: Spectral
  url: rules/apidly-com-rules.yml
- group: design
  href: https://artifacts.apis.io/apidly-com/json-ld/apidly-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/apidly-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/apidly-com/vocabulary/apidly-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/apidly-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/apidly-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/apidly-com/asyncapi/apidly-com-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/apidly-com-webhooks.yml
- group: design
  href: https://artifacts.apis.io/apidly-com/data-model/apidly-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/apidly-com-data-model.yml
- group: build
  href: https://artifacts.apis.io/apidly-com/cli/apidly-com-cli.yml
  title: ''
  type: CLI
  url: cli/apidly-com-cli.yml
- group: operate
  href: https://artifacts.apis.io/apidly-com/changelog/apidly-com-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/apidly-com-changelog.yml
- group: design
  href: https://artifacts.apis.io/apidly-com/conventions/apidly-com-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/apidly-com-conventions.yml
- group: design
  href: https://artifacts.apis.io/apidly-com/conventions/apidly-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/apidly-com-conventions.yml
- group: operate
  href: https://artifacts.apis.io/apidly-com/lifecycle/apidly-com-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/apidly-com-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/apidly-com/lifecycle/apidly-com-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/apidly-com-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/apidly-com/errors/apidly-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/apidly-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/apidly-com/conformance/apidly-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/apidly-com-conformance.yml
- group: other
  href: https://artifacts.apis.io/apidly-com/overlays/apidly-com-mcp-policy-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/apidly-com-mcp-policy-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/apidly-com/llms/apidly-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/apidly-com-llms.txt
- group: build
  href: https://artifacts.apis.io/apidly-com/mcp/apidly-com-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/apidly-com-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/apidly-com/mcp/apidly-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/apidly-com-mcp.yml
- group: auth
  href: https://artifacts.apis.io/apidly-com/well-known/apidly-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/apidly-com-security.txt
- group: agent
  href: https://artifacts.apis.io/apidly-com/well-known/apidly-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/apidly-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/apidly-com/hosts/apidly-com-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/apidly-com-hosts.yml
- group: build
  href: https://artifacts.apis.io/apidly-com/integrations/apidly-com-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/apidly-com-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/apidly-com/vendors/apidly-com-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/apidly-com-vendors.yml
- group: build
  href: https://artifacts.apis.io/apidly-com/packages/apidly-com-packages.yml
  title: ''
  type: SDKs
  url: packages/apidly-com-packages.yml
- group: build
  href: https://artifacts.apis.io/apidly-com/packages/apidly-com-packages.yml
  title: ''
  type: Packages
  url: packages/apidly-com-packages.yml
- group: design
  title: ''
  type: Webhooks
  url: https://apidly.com/glossary/webhook
- group: start
  title: ''
  type: Sandbox
  url: https://apidly.com/console
- group: auth
  href: https://artifacts.apis.io/apidly-com/authentication/apidly-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/apidly-com-authentication.yml
- group: company
  href: https://apidly.com/
  title: ''
  type: Website
  url: https://apidly.com/?utm_source=apis.io&utm_medium=directory&utm_campaign=dir_2612
- group: start
  title: ''
  type: DeveloperPortal
  url: https://apidly.com/developers
- group: docs
  title: ''
  type: Documentation
  url: https://apidly.com/docs
- group: docs
  title: ''
  type: APIReference
  url: https://apidly.com/docs/api-reference
- group: start
  title: ''
  type: GettingStarted
  url: https://apidly.com/docs/quickstart
- group: start
  title: ''
  type: SignUp
  url: https://apidly.com/sign-up
- group: start
  title: ''
  type: Login
  url: https://apidly.com/sign-in
- group: commercial
  title: ''
  type: Pricing
  url: https://apidly.com/pricing
- group: operate
  title: ''
  type: StatusPage
  url: https://apidly.com/status
- group: operate
  title: ''
  type: Support
  url: https://apidly.com/contact
- group: auth
  title: ''
  type: TrustCenter
  url: https://apidly.com/trust
- group: auth
  title: ''
  type: Security
  url: https://apidly.com/security
- group: company
  title: ''
  type: Blog
  url: https://apidly.com/blog
- group: operate
  title: ''
  type: ChangeLog
  url: https://apidly.com/changelog
- group: company
  title: ''
  type: Newsroom
  url: https://apidly.com/press
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/apidly-ltd
- group: commercial
  title: ''
  type: TermsOfService
  url: https://apidly.com/legal/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://apidly.com/legal/privacy
- group: auth
  href: https://artifacts.apis.io/apidly-com/security/apidly-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/apidly-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/apidly-com/security/apidly-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/apidly-com-domain-security.yml
created: '2026-12-24'
description: Apidly is an AI developer platform operated by APIDLY LTD (England and Wales, company number 17042735) that rents managed GPU servers billed by the second. The platform offers ready-made templates, serverless HTTPS endpoints for inference, persistent storage volumes, scheduled auto-stop and spending limits, a REST API with an OpenAPI description and scoped API keys, webhooks, a command-line tool, JavaScript/TypeScript and Python SDKs, an MCP server and a Terraform provider.
image: https://apidly.com/og/en/home.6c2f22a6.png
json_schemas:
- name: Deployment
  property_count: 31
  slug: apidly-com-deployment
- name: Endpoint
  property_count: 47
  slug: apidly-com-endpoint
- name: Plan
  property_count: 31
  slug: apidly-com-plan
- name: Server
  property_count: 50
  slug: apidly-com-server
- name: Statement
  property_count: 24
  slug: apidly-com-statement
- name: Template
  property_count: 29
  slug: apidly-com-template
jsonld:
- class_count: 61
  name: Apidly Com Context
  property_count: 443
  slug: apidly-com-context
layout: provider
mcp_servers:
- description: Local (stdio) MCP server requiring an API key; 107 tools listed.
  name: Apidly MCP Server
  slug: apidly
modified: '2026-12-24'
name: Apidly
nav: Providers
network: true
overview: 'Apidly publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 16 APIs, including Account API, API keys API, Billing API, and 13 more. Tagged areas include GPU, Artificial Intelligence, Inference, Serverless, and GPU Hosting.


  The Apidly catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Apidly''s developer surface includes CLI, changelog, sandbox, authentication, documentation, API reference, getting-started guide, and 44 more developer resources.'
plans:
- name: Apidly Plans Pricing
  plan_count: 5
  slug: apidly-com-plans-pricing
random_paper: 7
rate_limits:
- limit_count: 12
  name: Apidly Rate Limits
  slug: apidly-com-rate-limits
rules:
- authorship: generated
  effective_rule_count: 123
  extends:
  - spectral:oas
  name: Apidly API Rules
  rule_count: 82
  severity_counts:
    error: 70
    hint: 0
    info: 2
    warn: 10
  slug: apidly-com-rules
score:
  band: exemplar
  composite: 79.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.85
      facet: regulatory
      mean: 15.1
      score: 34.1
      weight: 0.15
    - against: peer mean
      contribution: 3.18
      facet: upsert
      mean: 7.06
      score: 38.9
      weight: 0.1
    base: 73.69
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 79.73
  coverage:
    artifact_dirs: 29
    catalog_earned: 86.8
    catalog_earned_first_party: 24.0
    catalog_gap: 28.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 68.1
    contract_governance: 22.0
    contract_quality: 87.2
    developer_ergonomics: 80.8
    discoverability: 83.3
    operational_transparency: 85.7
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 16
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 34.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 38.9
security:
- kind: authentication
  name: Apidly Authentication
  slug: apidly-com-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Apidly Domain Security
  slug: apidly-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Apidly Vulnerability Disclosure
  slug: apidly-com-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 4
skills:
- name: apidly-com-launch-gpu-server-with-spending-cap
  slug: apidly-com-launch-gpu-server-with-spending-cap
  url: https://artifacts.apis.io/apidly-com/skills/apidly-com-launch-gpu-server-with-spending-cap.md
- name: apidly-com-manage-webhook-subscription
  slug: apidly-com-manage-webhook-subscription
  url: https://artifacts.apis.io/apidly-com/skills/apidly-com-manage-webhook-subscription.md
- name: apidly-com-stop-every-running-server
  slug: apidly-com-stop-every-running-server
  url: https://artifacts.apis.io/apidly-com/skills/apidly-com-stop-every-running-server.md
- name: apidly-com-submit-serverless-endpoint-job
  slug: apidly-com-submit-serverless-endpoint-job
  url: https://artifacts.apis.io/apidly-com/skills/apidly-com-submit-serverless-endpoint-job.md
slug: apidly-com
tags:
- GPU
- Artificial Intelligence
- Inference
- Serverless
- GPU Hosting
- MCP
- Developer Platform
- Compute
website: https://apidly.com/
---
