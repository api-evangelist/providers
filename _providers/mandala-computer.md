---
access_model:
  confidence: medium
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: verified
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: quarter
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: verified
    idempotency: verified
    markdown_negotiation: na
    mcp_registry_listing: hosted
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: false
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: verified
    ratelimit_headers_declared: partial
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: true
    well_known_catalog: true
  schema_version: '0.2'
  score: 58.4
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 62
  human_in_the_loop: 11
  name: Mandala Computer Agentic Access
  operation_count: 268
  slug: mandala-computer-agentic-access
  summary_line: 268 operations · 62 acting · 11 human-in-the-loop
api_count: 1
apis:
- baseURL: https://app.mandala.computer/api/v1
  baseurl_source: declared
  description: Effective plan ceilings and advisory remaining quota.
  name: Mandala Computer Account API
  slug: mandala-computer-account-api
- baseURL: https://app.mandala.computer/api/v1
  baseurl_source: declared
  description: Safe retained summaries of selected API actions.
  name: Mandala Computer Activities API
  slug: mandala-computer-activities-api
- baseURL: https://app.mandala.computer/api/v1
  baseurl_source: declared
  description: One call that drives a computer until the task is done, the threads that continue it, and runs in the background.
  name: Mandala Computer Agents API
  slug: mandala-computer-agents-api
- baseURL: https://app.mandala.computer/api/v1
  baseurl_source: declared
  description: Who a key is, and minting and revoking keys from a key the dashboard allowed to.
  name: Mandala Computer API keys API
  slug: mandala-computer-api-keys-api
- baseURL: https://app.mandala.computer/api/v1
  baseurl_source: declared
  description: Compiling a template document into an image of your own.
  name: Mandala Computer Builds API
  slug: mandala-computer-builds-api
- baseURL: https://app.mandala.computer/api/v1
  baseurl_source: declared
  description: Creating machines, and their lifecycle.
  name: Mandala Computer Computers API
  slug: mandala-computer-computers-api
- baseURL: https://app.mandala.computer/api/v1
  baseurl_source: declared
  description: 'Driving the desktop: what is on screen, and acting on it.'
  name: Mandala Computer Control API
  slug: mandala-computer-control-api
- baseURL: https://app.mandala.computer/api/v1
  baseurl_source: declared
  description: Moving files in and out of the guest.
  name: Mandala Computer Files API
  slug: mandala-computer-files-api
- baseURL: https://app.mandala.computer/api/v1
  baseurl_source: declared
  description: When a resize needs a bigger host than the one the computer is on.
  name: Mandala Computer Moves API
  slug: mandala-computer-moves-api
- baseURL: https://app.mandala.computer/api/v1
  baseurl_source: declared
  description: One id to wait on for any lifecycle call, whether it finished before answering or runs on after.
  name: Mandala Computer Operations API
  slug: mandala-computer-operations-api
- baseURL: https://app.mandala.computer/api/v1
  baseurl_source: declared
  description: Passive, ephemeral daemon observations with bounded replay.
  name: Mandala Computer Platform signals API
  slug: mandala-computer-platform-signals-api
- baseURL: https://app.mandala.computer/api/v1
  baseurl_source: declared
  description: 'A port inside a computer, served on its own HTTPS address. A deployment can switch the feature off, for every account or for all but some: making or changing one is then a 404 with code PUBLIC_URLS_DI'
  name: Mandala Computer Public URLs API
  slug: mandala-computer-public-urls-api
- baseURL: https://app.mandala.computer/api/v1
  baseurl_source: declared
  description: Explicit immutable output prefixes, independent of volatile execution handles.
  name: Mandala Computer Retained results API
  slug: mandala-computer-retained-results-api
- baseURL: https://app.mandala.computer/api/v1
  baseurl_source: declared
  description: 'Automatic snapshots: when they are taken, and how long they are kept.'
  name: Mandala Computer Schedules API
  slug: mandala-computer-schedules-api
- baseURL: https://app.mandala.computer/api/v1
  baseurl_source: declared
  description: Credentials the account stores once and binds to computers. Values go in and never come out.
  name: Mandala Computer Secrets API
  slug: mandala-computer-secrets-api
- baseURL: https://app.mandala.computer/api/v1
  baseurl_source: declared
  description: Capturing a computer, and building from a capture.
  name: Mandala Computer Snapshots API
  slug: mandala-computer-snapshots-api
- baseURL: https://app.mandala.computer/api/v1
  baseurl_source: declared
  description: Your SSH keys, and which computers accept them.
  name: Mandala Computer SSH API
  slug: mandala-computer-ssh-api
- baseURL: https://app.mandala.computer/api/v1
  baseurl_source: declared
  description: What a computer can be built from, and the sizes it can be built at.
  name: Mandala Computer Templates API
  slug: mandala-computer-templates-api
- baseURL: https://app.mandala.computer/api/v1
  baseurl_source: declared
  description: What the account has used, and how much of it has settled for billing.
  name: Mandala Computer Usage API
  slug: mandala-computer-usage-api
- baseURL: https://app.mandala.computer/api/v1
  baseurl_source: declared
  description: Being told when something happens, instead of asking. Deliveries are signed with the Standard Webhooks headers (webhook-id, webhook-timestamp, webhook-signature); acknowledge with a 2xx within 10 seco
  name: Mandala Computer Webhooks API
  slug: mandala-computer-webhooks-api
- baseURL: https://app.mandala.computer/api/v1
  baseurl_source: declared
  description: The partitions of the account a key can be confined to, and the people who reach them.
  name: Mandala Computer Workspaces API
  slug: mandala-computer-workspaces-api
artifact_total: 41
asyncapis:
- description: ''
  name: Mandala Computer Webhooks
  slug: mandala-computer-webhooks
common:
- group: other
  href: https://artifacts.apis.io/mandala-computer/capabilities/mandala-computer-capability-edges.yml
  title: Mandala Computer Business Capability Map
  type: CapabilityMap
  url: capabilities/mandala-computer-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/mandala-computer/agentic-access/mandala-computer-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/mandala-computer-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/mandala-computer/plans/mandala-computer-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/mandala-computer-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/mandala-computer/rules/mandala-computer-rules.yml
  title: ''
  type: Spectral
  url: rules/mandala-computer-rules.yml
- group: design
  href: https://artifacts.apis.io/mandala-computer/json-ld/mandala-computer-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/mandala-computer-context.jsonld
- group: design
  href: https://artifacts.apis.io/mandala-computer/vocabulary/mandala-computer-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/mandala-computer-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/mandala-computer/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/mandala-computer/asyncapi/mandala-computer-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/mandala-computer-webhooks.yml
- group: design
  href: https://artifacts.apis.io/mandala-computer/data-model/mandala-computer-data-model.yml
  title: ''
  type: DataModel
  url: data-model/mandala-computer-data-model.yml
- group: build
  href: https://artifacts.apis.io/mandala-computer/cli/mandala-computer-cli.yml
  title: ''
  type: CLI
  url: cli/mandala-computer-cli.yml
- group: design
  href: https://artifacts.apis.io/mandala-computer/conventions/mandala-computer-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/mandala-computer-conventions.yml
- group: design
  href: https://artifacts.apis.io/mandala-computer/conventions/mandala-computer-conventions.yml
  title: ''
  type: Conventions
  url: conventions/mandala-computer-conventions.yml
- group: auth
  title: ''
  type: Security
  url: https://mandala.computer/security#reporting
- group: auth
  href: https://artifacts.apis.io/mandala-computer/authentication/mandala-computer-authentication.yml
  title: ''
  type: Authentication
  url: authentication/mandala-computer-authentication.yml
- group: design
  href: https://artifacts.apis.io/mandala-computer/errors/mandala-computer-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/mandala-computer-problem-types.yml
- group: design
  href: https://artifacts.apis.io/mandala-computer/conformance/mandala-computer-conformance.yml
  title: ''
  type: Conformance
  url: conformance/mandala-computer-conformance.yml
- group: agent
  href: https://artifacts.apis.io/mandala-computer/llms/mandala-computer-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/mandala-computer-llms.txt
- group: agent
  href: https://artifacts.apis.io/mandala-computer/mcp/mandala-computer-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/mandala-computer-mcp.yml
- group: auth
  href: https://artifacts.apis.io/mandala-computer/well-known/mandala-computer-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/mandala-computer-security.txt
- group: agent
  href: https://artifacts.apis.io/mandala-computer/well-known/mandala-computer-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/mandala-computer-well-known.yml
- group: other
  href: https://artifacts.apis.io/mandala-computer/hosts/mandala-computer-hosts.yml
  title: ''
  type: Hosts
  url: hosts/mandala-computer-hosts.yml
- group: other
  href: https://artifacts.apis.io/mandala-computer/vendors/mandala-computer-vendors.yml
  title: ''
  type: Vendors
  url: vendors/mandala-computer-vendors.yml
- group: build
  href: https://artifacts.apis.io/mandala-computer/packages/mandala-computer-packages.yml
  title: ''
  type: SDKs
  url: packages/mandala-computer-packages.yml
- group: build
  href: https://artifacts.apis.io/mandala-computer/packages/mandala-computer-packages.yml
  title: ''
  type: Packages
  url: packages/mandala-computer-packages.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.mandala.computer
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/mandalacomputer
- group: docs
  title: ''
  type: APIReference
  url: https://app.mandala.computer/docs
- group: auth
  href: https://artifacts.apis.io/mandala-computer/security/mandala-computer-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/mandala-computer-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/mandala-computer/security/mandala-computer-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/mandala-computer-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://mandala.computer/
- group: commercial
  title: ''
  type: Pricing
  url: https://mandala.computer/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://mandala.computer/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://mandala.computer/privacy
- group: operate
  title: ''
  type: Support
  url: https://mandala.computer/security
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/mandalacomputer/mcp
created: '2026-11-17'
description: Mandala Computer provides persistent cloud computers that AI agents can see, control, and operate. These are real Linux, macOS, and Windows desktops running on actual hardware, not headless browsers. Users can run applications, scripts, and interact with a full graphical environment, enabling agents to perform complex tasks such as browsing, image editing, and software compilation. The service emphasizes reliability, low latency, and seamless integration with AI workflows, offering scalable compute resources for a variety of AI-driven workloads.
image: https://mandala.computer/assets/og.png
json_schemas:
- name: AccountQuota
  property_count: 10
  slug: mandala-computer-account-quota
- name: ActivityResults
  property_count: 4
  slug: mandala-computer-activity-results
- name: ApiKey
  property_count: 11
  slug: mandala-computer-api-key
- name: Computer
  property_count: 34
  slug: mandala-computer-computer
- name: ExecStatus
  property_count: 15
  slug: mandala-computer-exec-status
- name: Webhook
  property_count: 16
  slug: mandala-computer-webhook
jsonld:
- class_count: 111
  name: Mandala Computer Context
  property_count: 371
  slug: mandala-computer-context
layout: provider
mcp_servers:
- description: Remote MCP server at app.mandala.computer requiring OAuth.
  name: Mandala Computer MCP Server
  slug: mandala-computer-mcp-yml
modified: '2026-11-17'
name: Mandala Computer
nav: Providers
network: true
overview: 'Mandala Computer publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 21 APIs, including Account API, Activities API, Agents API, and 18 more. Tagged areas include Artificial Intelligence, Cloud Computing, Persistent Desktop, Agents, and Compute.


  The Mandala Computer catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Mandala Computer''s developer surface includes CLI, authentication, API reference, pricing, support, and 30 more developer resources.'
plans:
- name: Mandala Computer Plans Pricing
  plan_count: 4
  slug: mandala-computer-plans-pricing
random_paper: 2
rules:
- authorship: generated
  effective_rule_count: 102
  extends:
  - spectral:oas
  name: Mandala Computer API Rules
  rule_count: 61
  severity_counts:
    error: 49
    hint: 0
    info: 3
    warn: 9
  slug: mandala-computer-rules
score:
  band: strong
  composite: 55.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.91
      facet: regulatory
      mean: 15.1
      score: 27.8
      weight: 0.15
    - against: peer mean
      contribution: 0.4
      facet: upsert
      mean: 7.06
      score: 11.1
      weight: 0.1
    base: 52.96
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 55.27
  coverage:
    artifact_dirs: 28
    catalog_earned: 71.2
    catalog_earned_first_party: 12.0
    catalog_gap: 43.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 22.0
    contract_quality: 74.8
    developer_ergonomics: 41.3
    discoverability: 85.0
    operational_transparency: 35.7
  previous_composite: 55.3
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 21
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 27.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 11.1
screenshot: https://apis.io/screenshots/mandala-computer/mandala-computer-2026-12-08T225907.png
security:
- kind: authentication
  name: Mandala Computer Authentication
  slug: mandala-computer-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Mandala Computer Domain Security
  slug: mandala-computer-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Mandala Computer Vulnerability Disclosure
  slug: mandala-computer-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 5
skills:
- name: mandala-computer-control-screenshot-and-input
  slug: mandala-computer-control-screenshot-and-input
  url: https://artifacts.apis.io/mandala-computer/skills/mandala-computer-control-screenshot-and-input.md
- name: mandala-computer-create-and-retrieve-workspace
  slug: mandala-computer-create-and-retrieve-workspace
  url: https://artifacts.apis.io/mandala-computer/skills/mandala-computer-create-and-retrieve-workspace.md
- name: mandala-computer-create-and-start-computer
  slug: mandala-computer-create-and-start-computer
  url: https://artifacts.apis.io/mandala-computer/skills/mandala-computer-create-and-start-computer.md
- name: mandala-computer-create-and-test-webhook
  slug: mandala-computer-create-and-test-webhook
  url: https://artifacts.apis.io/mandala-computer/skills/mandala-computer-create-and-test-webhook.md
- name: mandala-computer-run-agent-run
  slug: mandala-computer-run-agent-run
  url: https://artifacts.apis.io/mandala-computer/skills/mandala-computer-run-agent-run.md
slug: mandala-computer
tags:
- Artificial Intelligence
- Cloud Computing
- Persistent Desktop
- Agents
- Compute
website: https://mandala.computer/
---
