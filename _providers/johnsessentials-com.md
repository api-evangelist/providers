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
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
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
    event_surface_described: verified
    idempotency: verified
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
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 64.4
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 15
  human_in_the_loop: 0
  name: John\'s Essentials Agentic Access
  operation_count: 37
  slug: johnsessentials-com-agentic-access
  summary_line: 37 operations · 15 acting
api_count: 1
apis:
- baseURL: https://api.johnsessentials.com/api/v1
  baseurl_source: declared
  description: AI agent orchestration (tool calls, workflows, streaming)
  name: John\'s Essentials Agent API
  slug: johnsessentials-com-agent-api
- baseURL: https://api.johnsessentials.com/api/v1
  baseurl_source: declared
  description: API key validation probe
  name: John\'s Essentials Authentication API
  slug: johnsessentials-com-authentication-api
- baseURL: https://api.johnsessentials.com/api/v1
  baseurl_source: declared
  description: Upload, list, download, and delete files attached to your account
  name: John\'s Essentials Files API
  slug: johnsessentials-com-files-api
- baseURL: https://api.johnsessentials.com/api/v1
  baseurl_source: declared
  description: Model Context Protocol server. Lets every AI client (Claude Desktop, Cursor, ChatGPT, Gemini, n8n) plug in to the full tool catalogue with one paste. Speaks JSON-RPC 2.0 over HTTP+SSE (remote) or stdi
  name: John\'s Essentials MCP API
  slug: johnsessentials-com-mcp-api
- baseURL: https://api.johnsessentials.com/api/v1
  baseurl_source: declared
  description: Per-user persistent memory anchors and search
  name: John\'s Essentials Memory API
  slug: johnsessentials-com-memory-api
- baseURL: https://api.johnsessentials.com/api/v1
  baseurl_source: declared
  description: Drop-in replacement for OpenAI's chat completions surface. Set your OpenAI SDK's `base_url` to `https://api.johnsessentials.com/v1` and every existing call works unchanged. `model` accepts `johns-agen
  name: John\'s Essentials OpenAI Compatibility API
  slug: johnsessentials-com-openai-compatibility-api
- baseURL: https://api.johnsessentials.com/api/v1
  baseurl_source: declared
  description: Read-only access to the teams (organizations) your API key's owner belongs to — enumerate your orgs and read the current org's roster. Every response is scoped to the key owner's memberships, so a key
  name: John\'s Essentials Organizations API
  slug: johnsessentials-com-organizations-api
- baseURL: https://api.johnsessentials.com/api/v1
  baseurl_source: declared
  description: API health and uptime
  name: John\'s Essentials Status API
  slug: johnsessentials-com-status-api
- baseURL: https://api.johnsessentials.com/api/v1
  baseurl_source: declared
  description: Tool registry and direct tool execution
  name: John\'s Essentials Tools API
  slug: johnsessentials-com-tools-api
- baseURL: https://api.johnsessentials.com/api/v1
  baseurl_source: declared
  description: Server-to-server event notifications. We POST a JSON payload to your registered URL when a long-running job completes, when a cost threshold is reached, or when org/file/subscription state changes. Si
  name: John\'s Essentials Webhooks API
  slug: johnsessentials-com-webhooks-api
- baseURL: https://api.johnsessentials.com/api/v1
  baseurl_source: declared
  description: Saved multi-step automations
  name: John\'s Essentials Workflows API
  slug: johnsessentials-com-workflows-api
artifact_total: 26
asyncapis:
- description: ''
  name: Johnsessentials Com Webhooks
  slug: johnsessentials-com-webhooks
common:
- group: other
  href: https://artifacts.apis.io/johnsessentials-com/capabilities/johnsessentials-com-capability-edges.yml
  title: John\'s Essentials Business Capability Map
  type: CapabilityMap
  url: capabilities/johnsessentials-com-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/johnsessentials-com/agentic-access/johnsessentials-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/johnsessentials-com-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/johnsessentials-com/plans/johnsessentials-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/johnsessentials-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/johnsessentials-com/rules/johnsessentials-com-rules.yml
  title: ''
  type: Spectral
  url: rules/johnsessentials-com-rules.yml
- group: design
  href: https://artifacts.apis.io/johnsessentials-com/json-ld/johnsessentials-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/johnsessentials-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/johnsessentials-com/vocabulary/johnsessentials-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/johnsessentials-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/johnsessentials-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/johnsessentials-com/asyncapi/johnsessentials-com-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/johnsessentials-com-webhooks.yml
- group: design
  href: https://artifacts.apis.io/johnsessentials-com/data-model/johnsessentials-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/johnsessentials-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/johnsessentials-com/conventions/johnsessentials-com-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/johnsessentials-com-conventions.yml
- group: design
  href: https://artifacts.apis.io/johnsessentials-com/conventions/johnsessentials-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/johnsessentials-com-conventions.yml
- group: design
  href: https://artifacts.apis.io/johnsessentials-com/errors/johnsessentials-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/johnsessentials-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/johnsessentials-com/conformance/johnsessentials-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/johnsessentials-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/johnsessentials-com/llms/johnsessentials-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/johnsessentials-com-llms.txt
- group: auth
  href: https://artifacts.apis.io/johnsessentials-com/well-known/johnsessentials-com-uploadable-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/johnsessentials-com-uploadable-security.txt
- group: auth
  href: https://artifacts.apis.io/johnsessentials-com/well-known/johnsessentials-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/johnsessentials-com-security.txt
- group: auth
  href: https://artifacts.apis.io/johnsessentials-com/well-known/johnsessentials-com-app-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/johnsessentials-com-app-security.txt
- group: auth
  href: https://artifacts.apis.io/johnsessentials-com/well-known/johnsessentials-com-api-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/johnsessentials-com-api-security.txt
- group: agent
  href: https://artifacts.apis.io/johnsessentials-com/well-known/johnsessentials-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/johnsessentials-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/johnsessentials-com/hosts/johnsessentials-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/johnsessentials-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/johnsessentials-com/vendors/johnsessentials-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/johnsessentials-com-vendors.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://johnsessentials.com/status
- group: start
  title: ''
  type: SignUp
  url: https://johnsessentials.com/register
- group: auth
  title: ''
  type: Security
  url: https://johnsessentials.com/security
- group: company
  title: ''
  type: Newsroom
  url: https://johnsessentials.com/media
- group: operate
  title: ''
  type: ChangeLog
  url: https://johnsessentials.com/changelog
- group: auth
  href: https://artifacts.apis.io/johnsessentials-com/authentication/johnsessentials-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/johnsessentials-com-authentication.yml
- group: auth
  href: https://artifacts.apis.io/johnsessentials-com/security/johnsessentials-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/johnsessentials-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/johnsessentials-com/security/johnsessentials-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/johnsessentials-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://johnsessentials.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://johnsessentials.com/api
- group: docs
  title: ''
  type: Documentation
  url: https://johnsessentials.com/docs
- group: docs
  title: ''
  type: APIReference
  url: https://johnsessentials.com/api/v1/openapi.yaml
- group: start
  title: ''
  type: GettingStarted
  url: https://johnsessentials.com/docs/mcp
- group: operate
  title: ''
  type: Support
  url: https://johnsessentials.com/contact
- group: commercial
  title: ''
  type: Pricing
  url: https://johnsessentials.com/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://johnsessentials.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://johnsessentials.com/privacy
created: '2026-11-13'
description: John's Essentials is a file-processing platform offering deterministic tools for AI agents and users. It provides a suite of over 130 tools to compress PDFs, add watermarks, extract audio, remove backgrounds, generate QR codes, and more. The service focuses on automating exacting media and document tasks, integrating with workflows, APIs, and various integrations to streamline file handling for developers and enterprises.
image: https://johnsessentials.com/og-default.png
json_schemas:
- name: JobEvent
  property_count: 8
  slug: johnsessentials-com-job-event
- name: JSONRPCRequest
  property_count: 4
  slug: johnsessentials-com-jsonrpcrequest
- name: OAIChatRequest
  property_count: 9
  slug: johnsessentials-com-oaichat-request
- name: OrganizationMemberPublic
  property_count: 5
  slug: johnsessentials-com-organization-member-public
- name: OrganizationSummary
  property_count: 5
  slug: johnsessentials-com-organization-summary
- name: Tool
  property_count: 8
  slug: johnsessentials-com-tool
jsonld:
- class_count: 34
  name: Johnsessentials Com Context
  property_count: 94
  slug: johnsessentials-com-context
layout: provider
modified: '2026-11-13'
name: John\'s Essentials
nav: Providers
network: true
overview: 'John\''s Essentials publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 11 APIs, including Agent API, Authentication API, Files API, and 8 more. Tagged areas include File Processing, AI Tools, Automation, Document Management, and Media Conversion.


  The John\''s Essentials catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  John\''s Essentials'' developer surface includes signup flow, changelog, authentication, documentation, API reference, getting-started guide, support, and 31 more developer resources.'
plans:
- name: John\'s Essentials Plans Pricing
  plan_count: 3
  slug: johnsessentials-com-plans-pricing
random_paper: 33
rules:
- authorship: generated
  effective_rule_count: 105
  extends:
  - spectral:oas
  name: John\'s Essentials API Rules
  rule_count: 64
  severity_counts:
    error: 58
    hint: 0
    info: 2
    warn: 4
  slug: johnsessentials-com-rules
score:
  band: strong
  composite: 61.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.53
      facet: regulatory
      mean: 15.1
      score: 32.0
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 59.32
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 61.15
  coverage:
    artifact_dirs: 26
    catalog_earned: 74.8
    catalog_earned_first_party: 12.0
    catalog_gap: 40.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 75.4
    developer_ergonomics: 55.2
    discoverability: 85.7
    operational_transparency: 45.2
  previous_composite: 61.1
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 11
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 32.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/johnsessentials-com/johnsessentials-com-2026-12-08T221941.png
security:
- kind: authentication
  name: John\'s Essentials Authentication
  slug: johnsessentials-com-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: John\'s Essentials Domain Security
  slug: johnsessentials-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: John\'s Essentials Vulnerability Disclosure
  slug: johnsessentials-com-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 1
skills:
- name: file-tools
  slug: johnsessentials-com-file-tools
  url: https://artifacts.apis.io/johnsessentials-com/skills/johnsessentials-com-file-tools.md
slug: johnsessentials-com
tags:
- File Processing
- AI Tools
- Automation
- Document Management
- Media Conversion
website: https://johnsessentials.com/
---
