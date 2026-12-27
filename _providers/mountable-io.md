---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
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
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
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
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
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
  score: 43.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 47
  human_in_the_loop: 5
  name: mountable.io Agentic Access
  operation_count: 65
  slug: mountable-io-agentic-access
  summary_line: 65 operations · 47 acting · 5 human-in-the-loop
api_count: 2
apis:
- description: Read, write, delete, list and follow changes to files in a filesystem over HTTPS without mounting, authenticated with an mtblst_ session token from a token mount session. Documented on its own page an
  name: mountable.io Files API
  slug: mountable-io-files-api
- description: Every filesystem is also an S3 bucket named by its filesystem ID at the S3-compatible endpoint, for the AWS CLI, boto3, rclone, DuckDB and other S3 clients, using per-filesystem S3 keys.
  name: mountable.io S3 API
  slug: mountable-io-s3-api
- description: The mountable CLI serves the management operations as MCP tools over stdio (mountable mcp), authenticated with MOUNTABLE_API_KEY or a CLI login; mounting stays a local command.
  name: mountable.io MCP Server
  slug: mountable-io-mcp-server
- baseURL: https://mountable.io
  baseurl_source: declared
  description: Browser sign-in and sign-out. The method list, email start and this-browser sign-out are public. Email completion rejects an unknown link before it creates a session. Google start and callback are bro
  name: mountable.io Browser Auth API
  slug: mountable-io-browser-auth-api
- baseURL: https://mountable.io
  baseurl_source: declared
  description: 'Supported CLI, MCP and SDK contract: the caller''s identity, filesystems, API keys, grants, S3 keys, mount sessions, webhooks, and the device login that issues a CLI token. API keys and management keys'
  name: mountable.io Client API
  slug: mountable-io-client-api
- baseURL: https://mountable.io
  baseurl_source: declared
  description: 'Browser administration of organisations, members, groups, invitations, management keys, device-login approval and billing. People only: a key is refused. This is not the CLI, MCP or SDK contract.'
  name: mountable.io Console API
  slug: mountable-io-console-api
- baseURL: https://mountable.io
  baseurl_source: declared
  description: Public liveness check. It does not take a user credential.
  name: mountable.io Diagnostics API
  slug: mountable-io-diagnostics-api
artifact_total: 25
asyncapis:
- description: ''
  name: Mountable Io Webhooks
  slug: mountable-io-webhooks
common:
- group: agent
  href: https://artifacts.apis.io/mountable-io/agentic-access/mountable-io-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/mountable-io-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/mountable-io/rate-limits/mountable-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/mountable-io-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/mountable-io/plans/mountable-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/mountable-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/mountable-io/rules/mountable-io-rules.yml
  title: ''
  type: Spectral
  url: rules/mountable-io-rules.yml
- group: design
  href: https://artifacts.apis.io/mountable-io/json-ld/mountable-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/mountable-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/mountable-io/vocabulary/mountable-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/mountable-io-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/mountable-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/mountable-io/asyncapi/mountable-io-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/mountable-io-webhooks.yml
- group: design
  href: https://artifacts.apis.io/mountable-io/data-model/mountable-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/mountable-io-data-model.yml
- group: build
  href: https://artifacts.apis.io/mountable-io/cli/mountable-io-cli.yml
  title: ''
  type: CLI
  url: cli/mountable-io-cli.yml
- group: operate
  href: https://artifacts.apis.io/mountable-io/changelog/mountable-io-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/mountable-io-changelog.yml
- group: design
  href: https://artifacts.apis.io/mountable-io/conventions/mountable-io-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/mountable-io-conventions.yml
- group: design
  href: https://artifacts.apis.io/mountable-io/conventions/mountable-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/mountable-io-conventions.yml
- group: design
  href: https://artifacts.apis.io/mountable-io/lifecycle/mountable-io-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/mountable-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/mountable-io/errors/mountable-io-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/mountable-io-error-codes.yml
- group: design
  href: https://artifacts.apis.io/mountable-io/errors/mountable-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/mountable-io-problem-types.yml
- group: design
  href: https://artifacts.apis.io/mountable-io/conformance/mountable-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/mountable-io-conformance.yml
- group: other
  href: https://artifacts.apis.io/mountable-io/overlays/mountable-io-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/mountable-io-openapi-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/mountable-io/llms/mountable-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/mountable-io-llms.txt
- group: build
  href: https://artifacts.apis.io/mountable-io/mcp/mountable-io-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/mountable-io-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/mountable-io/mcp/mountable-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/mountable-io-mcp.yml
- group: other
  href: https://artifacts.apis.io/mountable-io/hosts/mountable-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/mountable-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/mountable-io/integrations/mountable-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/mountable-io-integration-edges.yml
- group: build
  href: https://artifacts.apis.io/mountable-io/packages/mountable-io-packages.yml
  title: ''
  type: SDKs
  url: packages/mountable-io-packages.yml
- group: build
  href: https://artifacts.apis.io/mountable-io/packages/mountable-io-packages.yml
  title: ''
  type: Packages
  url: packages/mountable-io-packages.yml
- group: auth
  href: https://artifacts.apis.io/mountable-io/authentication/mountable-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/mountable-io-authentication.yml
- group: auth
  href: https://artifacts.apis.io/mountable-io/security/mountable-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/mountable-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://mountable.io/
- group: docs
  title: ''
  type: Documentation
  url: https://mountable.io/docs
- group: docs
  title: ''
  type: APIReference
  url: https://mountable.io/docs/api
- group: start
  title: ''
  type: GettingStarted
  url: https://mountable.io/docs/quickstart
- group: company
  title: ''
  type: Blog
  url: https://mountable.io/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/writeitai/mountable
- group: start
  title: ''
  type: Login
  url: https://mountable.io/app/sign-in
- group: commercial
  title: ''
  type: Pricing
  url: https://mountable.io/docs/billing
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://mountable.io/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://mountable.io/terms
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://mountable.io/privacy
- group: other
  title: ''
  type: DataResidency
  url: https://mountable.io/privacy
- group: other
  title: ''
  type: ExitAssistance
  url: https://mountable.io/terms
created: '2026-12-25'
description: mountable.io is a persistent, shared POSIX filesystem for AI agents and their sandboxes, provided by WriteIt.ai s.r.o. (Prague, Czech Republic). A backend holding an API key mints one-time mount tickets, a sandbox mounts the filesystem with the mountable CLI over FUSE on Linux or natively on macOS, and files outlive the sandbox. The same files are reachable through a management JSON API (OpenAPI 3.1), an HTTPS files API, an S3-compatible endpoint, signed webhooks on file changes, Python and TypeScript SDKs, a CLI with a local stdio MCP server, and a published agent skill. Usage is billed per GiB-month stored, per GiB downloaded and per million entries.
image: https://mountable.io/brand/social-card.png
json_schemas:
- name: BillingView
  property_count: 11
  slug: mountable-io-billing-view
- name: CaptureGrantCreated
  property_count: 9
  slug: mountable-io-capture-grant-created
- name: ManagedFilesystemCreate
  property_count: 5
  slug: mountable-io-managed-filesystem-create
- name: SessionCreated
  property_count: 11
  slug: mountable-io-session-created
- name: WebhookCreated
  property_count: 13
  slug: mountable-io-webhook-created
- name: WebhookView
  property_count: 12
  slug: mountable-io-webhook-view
jsonld:
- class_count: 65
  name: Mountable Io Context
  property_count: 107
  slug: mountable-io-context
layout: provider
mcp_servers:
- description: MCP server requiring an API key; 17 tools listed.
  name: mountable.io MCP Server
  slug: mountable-io-mcp-server
modified: '2026-12-25'
name: mountable.io
nav: Providers
network: true
overview: 'mountable.io publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 7 APIs, including Browser Auth API, Client API, Console API, and 4 more. Tagged areas include Company, Filesystem, Storage, AI Agents, and Sandbox.


  The mountable.io catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  mountable.io''s developer surface includes CLI, changelog, authentication, documentation, API reference, getting-started guide, engineering blog, and 33 more developer resources.'
plans:
- name: mountable.io Plans Pricing
  plan_count: 1
  slug: mountable-io-plans-pricing
random_paper: 28
rate_limits:
- limit_count: 1
  name: mountable.io Rate Limits
  slug: mountable-io-rate-limits
rules:
- authorship: generated
  effective_rule_count: 94
  extends:
  - spectral:oas
  name: mountable.io API Rules
  rule_count: 53
  severity_counts:
    error: 43
    hint: 0
    info: 4
    warn: 6
  slug: mountable-io-rules
score:
  band: strong
  composite: 59.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.21
      facet: regulatory
      mean: 15.1
      score: 29.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 57.8
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 59.3
  coverage:
    artifact_dirs: 29
    catalog_earned: 78.8
    catalog_earned_first_party: 16.0
    catalog_gap: 36.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 53.2
    contract_governance: 22.0
    contract_quality: 73.8
    developer_ergonomics: 65.1
    discoverability: 71.7
    operational_transparency: 45.2
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 4
    mcp: first-party
    skills: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 29.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: mountable.io Authentication
  slug: mountable-io-authentication
  summary_line: http/apiKey · 6 schemes
- kind: domain-security
  name: mountable.io Domain Security
  slug: mountable-io-domain-security
  summary_line: TLSv1.3 · DMARC
skill_count: 3
skills:
- name: mountable-io-mount-from-sandbox
  slug: mountable-io-mount-from-sandbox
  url: https://artifacts.apis.io/mountable-io/skills/mountable-io-mount-from-sandbox.md
- name: mountable-io-provision-capped-filesystem
  slug: mountable-io-provision-capped-filesystem
  url: https://artifacts.apis.io/mountable-io/skills/mountable-io-provision-capped-filesystem.md
- name: mountable-io-webhook-on-file-change
  slug: mountable-io-webhook-on-file-change
  url: https://artifacts.apis.io/mountable-io/skills/mountable-io-webhook-on-file-change.md
slug: mountable-io
tags:
- Company
- Filesystem
- Storage
- AI Agents
- Sandbox
- MCP
- S3
- Developer Tools
website: https://mountable.io/
---
