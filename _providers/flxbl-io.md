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
  - scopes
  - security
  - sandbox
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: full
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: listed
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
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
  score: 25.5
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: Server-side control plane for sfp — the REST API that codev and the sfp CLI both call. Version 53.1.0 documents 584 endpoints across 60+ areas (AI Reports, Analysis, Application Tokens, Audit, Authent
  name: sfp server REST API
  slug: sfp-server-rest-api
- description: FLXBL API as documented publicly. Contract generated from the documentation by API Evangelist (2026-12-25); not the provider's own document.
  name: FLXBL API
  slug: flxbl-io-api
artifact_total: 16
common:
- group: commercial
  href: https://artifacts.apis.io/flxbl-io/plans/flxbl-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/flxbl-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/flxbl-io/rules/flxbl-io-rules.yml
  title: ''
  type: Spectral
  url: rules/flxbl-io-rules.yml
- group: design
  href: https://artifacts.apis.io/flxbl-io/json-ld/flxbl-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/flxbl-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/flxbl-io/vocabulary/flxbl-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/flxbl-io-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/flxbl-io/data-model/flxbl-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/flxbl-io-data-model.yml
- group: build
  href: https://artifacts.apis.io/flxbl-io/cli/flxbl-io-cli.yml
  title: ''
  type: CLI
  url: cli/flxbl-io-cli.yml
- group: operate
  href: https://artifacts.apis.io/flxbl-io/changelog/flxbl-io-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/flxbl-io-changelog.yml
- group: design
  href: https://artifacts.apis.io/flxbl-io/conventions/flxbl-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/flxbl-io-conventions.yml
- group: start
  href: https://artifacts.apis.io/flxbl-io/sandbox/flxbl-io-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/flxbl-io-sandbox.yml
- group: auth
  href: https://artifacts.apis.io/flxbl-io/authentication/flxbl-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/flxbl-io-authentication.yml
- group: auth
  href: https://artifacts.apis.io/flxbl-io/scopes/flxbl-io-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/flxbl-io-scopes.yml
- group: operate
  href: https://artifacts.apis.io/flxbl-io/lifecycle/flxbl-io-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/flxbl-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/flxbl-io/lifecycle/flxbl-io-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/flxbl-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/flxbl-io/conformance/flxbl-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/flxbl-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/flxbl-io/llms/flxbl-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/flxbl-io-llms.txt
- group: agent
  href: https://artifacts.apis.io/flxbl-io/mcp/flxbl-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/flxbl-io-mcp.yml
- group: other
  href: https://artifacts.apis.io/flxbl-io/hosts/flxbl-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/flxbl-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/flxbl-io/integrations/flxbl-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/flxbl-io-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/flxbl-io/vendors/flxbl-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/flxbl-io-vendors.yml
- group: auth
  href: https://artifacts.apis.io/flxbl-io/security/flxbl-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/flxbl-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.flxbl.io/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.flxbl.io
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.flxbl.io/codev/ci-cd/getting-started
- group: operate
  title: ''
  type: ChangeLog
  url: https://docs.flxbl.io/codev/changelog
- group: commercial
  title: ''
  type: Pricing
  url: https://www.flxbl.io/pricing
- group: operate
  title: ''
  type: Support
  url: https://www.flxbl.io/contact-us
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.flxbl.io/privacy-policy
- group: operate
  title: ''
  type: StatusPage
  url: https://status.flxbl.io
- group: auth
  title: ''
  type: TrustCenter
  url: https://trust.flxbl.io/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/flxbl-io
coverage:
  checked: '2026-12-25'
  detail: The sfp server REST API is publicly documented at docs.flxbl.io/sfp-server/api-reference (584 endpoints, version 53.1.0, served at /sfp/api on each self-hosted tenant). The API-reference pages carry a build-time comment stating they are "Generated by scripts/generate-api-reference.mjs from openapi/sfp-server.json", confirming an internal OpenAPI exists — but the spec file is not exposed on the docs host and the source monorepo at github.com/flxbl-io/docs is private (404), so no machine-readable contract is reachable to an outside reader.
  evidence:
  - status: 200
    url: https://docs.flxbl.io/sfp-server/api-reference
  - status: 200
    url: https://docs.flxbl.io/llms.mdx/sfp-server/api-reference/content.md
  - status: 404
    url: https://docs.flxbl.io/openapi/sfp-server.json
  - status: 404
    url: https://docs.flxbl.io/sfp-server/openapi.json
  - status: 404
    url: https://api.github.com/repos/flxbl-io/docs
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-25'
description: FLXBL builds Salesforce delivery infrastructure. Its flagship product, codev, is a collaborative development stack for Salesforce teams that unifies developing, inspecting, collaborating, building, releasing, operating and observing changes across orgs. codev runs as a desktop and web application, integrates with Git, gives every developer and AI agent an isolated pool org, and replaces diff-based deployments with deterministic package builds. A second product, Workfloor, is in development as an assembly line for agent work. FLXBL (flxbl.io) is the company behind codev; "codev" is the product name under which the platform is sold.
image: https://www.flxbl.io/og-image.png
json_schemas:
- name: GetSfpApiBuildsStatusResponse
  property_count: 3
  slug: flxbl-io-get-sfp-api-builds-status-response
- name: GetSfpApiOrgsMetaResponse
  property_count: 12
  slug: flxbl-io-get-sfp-api-orgs-meta-response
- name: GetSfpApiResponse
  property_count: 9
  slug: flxbl-io-get-sfp-api-response
- name: GetSfpApiSlackWorkspaceResponse
  property_count: 13
  slug: flxbl-io-get-sfp-api-slack-workspace-response
- name: PostSfpApiEnvironmentsResponse
  property_count: 23
  slug: flxbl-io-post-sfp-api-environments-response
- name: PostSfpApiWebhooksResponse
  property_count: 14
  slug: flxbl-io-post-sfp-api-webhooks-response
jsonld:
- class_count: 38
  name: Flxbl Io Context
  property_count: 136
  slug: flxbl-io-context
layout: provider
mcp_servers:
- description: sfp server exposes an MCP server over the Model Context Protocol Streamable HTTP transport at /sfp/api/mcp. Agents list tools via `GET /sfp/api/mcp/tools`, invoke tools with JSON-RPC over `POST /sfp/a
  name: sfp server MCP
  slug: sfp-server-mcp
modified: '2026-12-25'
name: FLXBL
nav: Providers
network: true
overview: 'FLXBL is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Salesforce, DevOps, CI/CD, and Release Management.


  The FLXBL catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  FLXBL''s developer surface includes CLI, changelog, sandbox, authentication, documentation, getting-started guide, pricing, and 23 more developer resources.'
plans:
- name: FLXBL Plans Pricing
  plan_count: 4
  slug: flxbl-io-plans-pricing
random_paper: 37
rate_limits:
- limit_count: 0
  name: FLXBL Rate Limits
  slug: flxbl-io-rate-limits
rules:
- authorship: generated
  effective_rule_count: 79
  extends:
  - spectral:oas
  name: FLXBL API Rules
  rule_count: 38
  severity_counts:
    error: 34
    hint: 0
    info: 1
    warn: 3
  slug: flxbl-io-rules
scopes:
- name: FLXBL Scopes
  scope_count: 1
  slug: flxbl-io-scopes
  summary_line: 1 scope
score:
  band: developing
  composite: 46.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.4
      facet: regulatory
      mean: 15.1
      score: 31.1
      weight: 0.15
    base: 43.91
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 46.31
  coverage:
    artifact_dirs: 28
    catalog_earned: 69.8
    catalog_earned_first_party: 12.0
    catalog_gap: 45.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 48.9
    contract_governance: 35.6
    contract_quality: 28.9
    developer_ergonomics: 53.5
    discoverability: 66.7
    operational_transparency: 40.5
  provenance:
    conformance: first-party
    contracts:
      callable: 0.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 31.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: FLXBL Authentication
  slug: flxbl-io-authentication
  summary_line: 4 schemes
- kind: domain-security
  name: FLXBL Domain Security
  slug: flxbl-io-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: flxbl-io
tags:
- Company
- Salesforce
- DevOps
- CI/CD
- Release Management
- Developer Tools
- Software Delivery
- Collaboration
website: https://www.flxbl.io/
---
