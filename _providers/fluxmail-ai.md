---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Paid (free trial) · Self-serve signup
  onboarding: self-serve
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - scopes
  - rate-limits
  - security
  trial: true
  try_now: true
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: full
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: documented
    event_surface_described: false
    idempotency: documented
    markdown_negotiation: na
    mcp_registry_listing: hosted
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
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 46.9
  scored_at: '2026-12-26'
api_count: 3
apis:
- description: Hosted remote MCP server for Fluxmail Cloud. Agents connect over Streamable HTTP with OAuth 2.1 (PKCE, dynamic client registration) and are granted mail.read, mail.drafts, mail.organize, mail.trash an
  name: Fluxmail Cloud MCP Server
  slug: fluxmail-cloud-mcp
- baseURL: https://cloud.fluxmail.ai/api/mail
  baseurl_source: declared
  description: 'REST interface to Fluxmail Cloud: POST a JSON body to https://cloud.fluxmail.ai/api/mail/{operation} with a Cloud agent key as a Bearer token. REST and MCP use the same mail operations, mailbox grants'
  name: Fluxmail Cloud REST API
  slug: fluxmail-cloud-rest-api
- baseURL: http://localhost:8977/api/v1
  baseurl_source: declared
  description: Versioned REST API served by a self-hosted Fluxmail server (fluxmail serve, default http://localhost:8977/api/v1) for accounts, messages, threads, drafts, sending and scheduled sends, folders, labels,
  name: Fluxmail Self-Hosted REST API
  slug: fluxmail-self-hosted-rest-api
artifact_total: 20
common:
- group: operate
  href: https://artifacts.apis.io/fluxmail-ai/rate-limits/fluxmail-ai-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/fluxmail-ai-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/fluxmail-ai/plans/fluxmail-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/fluxmail-ai-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/fluxmail-ai/rules/fluxmail-ai-rules.yml
  title: ''
  type: Spectral
  url: rules/fluxmail-ai-rules.yml
- group: design
  href: https://artifacts.apis.io/fluxmail-ai/json-ld/fluxmail-ai-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/fluxmail-ai-context.jsonld
- group: design
  href: https://artifacts.apis.io/fluxmail-ai/vocabulary/fluxmail-ai-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/fluxmail-ai-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/fluxmail-ai/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/fluxmail-ai/data-model/fluxmail-ai-data-model.yml
  title: ''
  type: DataModel
  url: data-model/fluxmail-ai-data-model.yml
- group: build
  href: https://artifacts.apis.io/fluxmail-ai/cli/fluxmail-ai-cli.yml
  title: ''
  type: CLI
  url: cli/fluxmail-ai-cli.yml
- group: operate
  href: https://artifacts.apis.io/fluxmail-ai/changelog/fluxmail-ai-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/fluxmail-ai-changelog.yml
- group: design
  href: https://artifacts.apis.io/fluxmail-ai/conventions/fluxmail-ai-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/fluxmail-ai-conventions.yml
- group: design
  href: https://artifacts.apis.io/fluxmail-ai/conventions/fluxmail-ai-conventions.yml
  title: ''
  type: Conventions
  url: conventions/fluxmail-ai-conventions.yml
- group: auth
  href: https://artifacts.apis.io/fluxmail-ai/security/fluxmail-ai-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/fluxmail-ai-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/fluxmail-ai/authentication/fluxmail-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/fluxmail-ai-authentication.yml
- group: auth
  href: https://artifacts.apis.io/fluxmail-ai/scopes/fluxmail-ai-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/fluxmail-ai-scopes.yml
- group: design
  href: https://artifacts.apis.io/fluxmail-ai/lifecycle/fluxmail-ai-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/fluxmail-ai-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/fluxmail-ai/errors/fluxmail-ai-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/fluxmail-ai-error-codes.yml
- group: design
  href: https://artifacts.apis.io/fluxmail-ai/conformance/fluxmail-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/fluxmail-ai-conformance.yml
- group: agent
  href: https://artifacts.apis.io/fluxmail-ai/llms/fluxmail-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/fluxmail-ai-llms.txt
- group: build
  href: https://artifacts.apis.io/fluxmail-ai/mcp/fluxmail-ai-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/fluxmail-ai-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/fluxmail-ai/mcp/fluxmail-ai-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/fluxmail-ai-mcp.yml
- group: agent
  href: https://artifacts.apis.io/fluxmail-ai/well-known/fluxmail-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/fluxmail-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/fluxmail-ai/hosts/fluxmail-ai-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/fluxmail-ai-hosts.yml
- group: build
  href: https://artifacts.apis.io/fluxmail-ai/integrations/fluxmail-ai-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/fluxmail-ai-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/fluxmail-ai/vendors/fluxmail-ai-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/fluxmail-ai-vendors.yml
- group: build
  href: https://artifacts.apis.io/fluxmail-ai/packages/fluxmail-ai-packages.yml
  title: ''
  type: SDKs
  url: packages/fluxmail-ai-packages.yml
- group: build
  href: https://artifacts.apis.io/fluxmail-ai/packages/fluxmail-ai-packages.yml
  title: ''
  type: Packages
  url: packages/fluxmail-ai-packages.yml
- group: auth
  href: https://artifacts.apis.io/fluxmail-ai/security/fluxmail-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/fluxmail-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://fluxmail.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://fluxmail.ai/docs
- group: start
  title: ''
  type: GettingStarted
  url: https://fluxmail.ai/docs/quickstart
- group: docs
  title: ''
  type: APIReference
  url: https://fluxmail.ai/docs/rest-api
- group: company
  title: ''
  type: Blog
  url: https://fluxmail.ai/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/fluxmailai
- group: build
  title: ''
  type: SourceCode
  url: https://github.com/fluxmailai/fluxmail
- group: start
  title: ''
  type: Login
  url: https://cloud.fluxmail.ai
- group: start
  title: ''
  type: SignUp
  url: https://cloud.fluxmail.ai/sign-up
- group: commercial
  title: ''
  type: Pricing
  url: https://fluxmail.ai/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://fluxmail.ai/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://fluxmail.ai/privacy
- group: auth
  title: ''
  type: Security
  url: https://fluxmail.ai/security
- group: build
  title: ''
  type: Integrations
  url: https://fluxmail.ai/integrations
- group: other
  title: ''
  type: Subprocessors
  url: https://fluxmail.ai/subprocessors
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://fluxmail.ai/privacy
- group: operate
  title: ''
  type: IncidentNotification
  url: https://fluxmail.ai/dpa
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: 401
    url: https://cloud.fluxmail.ai/mcp
  - status: 200
    url: https://fluxmail.ai/
  reason: partner-login
  state: gated
created: '2026-12-24'
description: Fluxmail gives AI agents and apps access to existing Gmail, Google Workspace, Outlook, Microsoft 365 and IMAP/SMTP mailboxes, so they can search, read, draft, send, schedule and organize email under the permissions a person approves. It ships as Fluxmail Cloud, a hosted service at cloud.fluxmail.ai offering a remote MCP server (Streamable HTTP, OAuth 2.1 with PKCE and dynamic client registration) and a REST interface that shares the same mail operations and scopes; as Fluxmail Self-Hosted, the fluxmail npm package and Docker image that run a CLI, a stdio or Streamable HTTP MCP server and a versioned REST API on your own computer or server; and as Fluxmail Desktop, an open-source macOS email client.
image: https://fluxmail.ai/favicon.ico
json_schemas:
- name: GetApiV1AccountsAccountidThreadsThreadidResponse
  property_count: 1
  slug: fluxmail-ai-get-api-v1-accounts-accountid-threads-threadid-response
- name: GetApiV1OpenapiJsonResponse
  property_count: 1
  slug: fluxmail-ai-get-api-v1-openapi-json-response
- name: GetApiV1Response
  property_count: 1
  slug: fluxmail-ai-get-api-v1-response
- name: GetApiV1StatusResponse
  property_count: 1
  slug: fluxmail-ai-get-api-v1-status-response
- name: PostApiMailOperationResponse
  property_count: 3
  slug: fluxmail-ai-post-api-mail-operation-response
jsonld:
- class_count: 4
  name: Fluxmail Ai Context
  property_count: 1
  slug: fluxmail-ai-context
layout: provider
mcp_servers:
- description: Remote MCP server at cloud.fluxmail.ai requiring OAuth; 74 tools listed.
  name: Fluxmail MCP servers
  slug: fluxmail-mcp-servers
modified: '2026-12-24'
name: Fluxmail
nav: Providers
network: true
overview: 'Fluxmail is listed with 3 APIs on the [APIs.io](https://apis.io/) network, including Cloud REST API, Self-Hosted REST API, and 1 more. Tagged areas include Company, Email, MCP, AI Agents, and Gmail.


  The Fluxmail catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Fluxmail''s developer surface includes CLI, changelog, authentication, documentation, getting-started guide, API reference, engineering blog, and 37 more developer resources.'
plans:
- name: Fluxmail Plans Pricing
  plan_count: 2
  slug: fluxmail-ai-plans-pricing
random_paper: 33
rate_limits:
- limit_count: 5
  name: Fluxmail Rate Limits
  slug: fluxmail-ai-rate-limits
rules:
- authorship: generated
  effective_rule_count: 82
  extends:
  - spectral:oas
  name: Fluxmail API Rules
  rule_count: 41
  severity_counts:
    error: 38
    hint: 0
    info: 1
    warn: 2
  slug: fluxmail-ai-rules
scopes:
- name: Fluxmail Scopes
  scope_count: 12
  slug: fluxmail-ai-scopes
  summary_line: 12 scopes
score:
  band: developing
  composite: 51.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 5.6
      facet: regulatory
      mean: 15.1
      score: 52.4
      weight: 0.15
    base: 45.65
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 51.25
  coverage:
    artifact_dirs: 27
    catalog_earned: 74.8
    catalog_earned_first_party: 20.0
    catalog_gap: 40.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 53.2
    contract_governance: 22.0
    contract_quality: 23.2
    developer_ergonomics: 59.9
    discoverability: 71.7
    operational_transparency: 57.1
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 2
      marker_coverage: 100.0
      total: 2
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 52.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Fluxmail Authentication
  slug: fluxmail-ai-authentication
  summary_line: 5 schemes
- kind: domain-security
  name: Fluxmail Domain Security
  slug: fluxmail-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Fluxmail Vulnerability Disclosure
  slug: fluxmail-ai-vulnerability-disclosure
  summary_line: contact published
skill_count: 3
skills:
- name: fluxmail-ai-schedule-and-cancel-send
  slug: fluxmail-ai-schedule-and-cancel-send
  url: https://artifacts.apis.io/fluxmail-ai/skills/fluxmail-ai-schedule-and-cancel-send.md
- name: fluxmail-ai-search-and-read-thread
  slug: fluxmail-ai-search-and-read-thread
  url: https://artifacts.apis.io/fluxmail-ai/skills/fluxmail-ai-search-and-read-thread.md
- name: fluxmail-ai-send-email-safely
  slug: fluxmail-ai-send-email-safely
  url: https://artifacts.apis.io/fluxmail-ai/skills/fluxmail-ai-send-email-safely.md
slug: fluxmail-ai
tags:
- Company
- Email
- MCP
- AI Agents
- Gmail
- Outlook
- IMAP
- Self-Hosted
- Productivity
website: https://fluxmail.ai/
---
