---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Free · Self-serve signup
  onboarding: self-serve
  pricing: free
  public: false
  source:
  - plans
  - authentication
  - rate-limits
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: documented
    idempotency: false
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
  score: 26.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 24
  human_in_the_loop: 0
  name: nana800 Agentic Access
  operation_count: 43
  slug: nana800-io-agentic-access
  summary_line: 43 operations · 24 acting
api_count: 2
apis:
- description: Open-source local (stdio) Model Context Protocol server, published on npm as nana800-mcp-server, that lets AI assistants such as Claude, Cursor and VS Code manage nana800 projects, schemes, blocks, ru
  name: nana800 MCP Server
  slug: nana800-mcp-server
- baseURL: https://api.nana800.io
  baseurl_source: declared
  description: The node API from nana800, for node.
  name: nana800 Node API
  slug: nana800-io-node-api
- baseURL: https://api.nana800.io
  baseurl_source: declared
  description: The node-process API from nana800, for node-process.
  name: nana800 Node Process API
  slug: nana800-io-node-process-api
- baseURL: https://api.nana800.io
  baseurl_source: declared
  description: The payment_account API from nana800, for payment_account.
  name: nana800 Payment Account API
  slug: nana800-io-payment-account-api
- baseURL: https://api.nana800.io
  baseurl_source: declared
  description: The project API from nana800, for project.
  name: nana800 Project API
  slug: nana800-io-project-api
- baseURL: https://api.nana800.io
  baseurl_source: declared
  description: The scheme API from nana800, for scheme.
  name: nana800 Scheme API
  slug: nana800-io-scheme-api
- baseURL: https://api.nana800.io
  baseurl_source: declared
  description: The scheme-process API from nana800, for scheme-process.
  name: nana800 Scheme Process API
  slug: nana800-io-scheme-process-api
artifact_total: 24
common:
- group: design
  title: ''
  type: Webhooks
  url: https://nana800.io/integrations/webhook/
- group: agent
  href: https://artifacts.apis.io/nana800-io/agentic-access/nana800-io-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/nana800-io-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/nana800-io/rate-limits/nana800-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/nana800-io-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/nana800-io/plans/nana800-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/nana800-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/nana800-io/rules/nana800-io-rules.yml
  title: ''
  type: Spectral
  url: rules/nana800-io-rules.yml
- group: design
  href: https://artifacts.apis.io/nana800-io/json-ld/nana800-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/nana800-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/nana800-io/vocabulary/nana800-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/nana800-io-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/nana800-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/nana800-io/data-model/nana800-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/nana800-io-data-model.yml
- group: design
  href: https://artifacts.apis.io/nana800-io/conventions/nana800-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/nana800-io-conventions.yml
- group: design
  href: https://artifacts.apis.io/nana800-io/lifecycle/nana800-io-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/nana800-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/nana800-io/errors/nana800-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/nana800-io-problem-types.yml
- group: design
  href: https://artifacts.apis.io/nana800-io/conformance/nana800-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/nana800-io-conformance.yml
- group: other
  href: https://artifacts.apis.io/nana800-io/overlays/nana800-io-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/nana800-io-openapi-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/nana800-io/llms/nana800-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/nana800-io-llms.txt
- group: build
  href: https://artifacts.apis.io/nana800-io/mcp/nana800-io-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/nana800-io-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/nana800-io/mcp/nana800-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/nana800-io-mcp.yml
- group: other
  href: https://artifacts.apis.io/nana800-io/hosts/nana800-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/nana800-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/nana800-io/integrations/nana800-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/nana800-io-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/nana800-io/vendors/nana800-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/nana800-io-vendors.yml
- group: build
  href: https://artifacts.apis.io/nana800-io/packages/nana800-io-packages.yml
  title: ''
  type: SDKs
  url: packages/nana800-io-packages.yml
- group: build
  href: https://artifacts.apis.io/nana800-io/packages/nana800-io-packages.yml
  title: ''
  type: Packages
  url: packages/nana800-io-packages.yml
- group: auth
  href: https://artifacts.apis.io/nana800-io/authentication/nana800-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/nana800-io-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://nana800.io/
- group: docs
  title: ''
  type: Documentation
  url: https://nana800.gitbook.io/doc
- group: docs
  title: ''
  type: APIReference
  url: https://api.nana800.io/public-api
- group: start
  title: ''
  type: Portal
  url: https://cloud.nana800.io/
- group: start
  title: ''
  type: SignUp
  url: https://cloud.nana800.io/
- group: commercial
  title: ''
  type: Pricing
  url: https://nana800.gitbook.io/doc/akkaunt-i-oplata/ceny-i-balans.md
- group: operate
  title: ''
  type: Support
  url: https://nana800.gitbook.io/doc/akkaunt-i-oplata/podderzhka.md
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://nana800.io/privacy/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://cloud.nana800.io/terms
- group: build
  title: ''
  type: Integrations
  url: https://nana800.io/en/integrations/
- group: company
  title: Telegram news channel
  type: Blog
  url: https://t.me/nana800io
- group: auth
  href: https://artifacts.apis.io/nana800-io/security/nana800-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/nana800-io-domain-security.yml
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://nana800.io/privacy/
- group: other
  title: ''
  type: DataResidency
  url: https://nana800.io/privacy/
created: '2026-12-25'
description: nana800 (NANA800.io) is a no-code automation builder, positioned as an alternative to Zapier, Make and n8n, operated by the Russian sole proprietor Turchenko Stepan Romanovich. Users connect services such as Telegram, Google Sheets, amoCRM, Bitrix24 and OpenAI with trigger and action blocks in a visual scheme at cloud.nana800.io and pay per block run from a prepaid balance. It also offers product analytics, Remote Config and marketplace-seller functions. A public REST API (documented with Swagger) lets developers create and manage projects, schemes, blocks, run history and the payment account, and an open-source MCP server package lets AI assistants build automations through that API.
image: https://nana800.io/meta_img.png
json_schemas:
- name: ChangeNodesEdgeBodyDto
  property_count: 4
  slug: nana800-io-change-nodes-edge-body-dto
- name: CreateActionNodeDto
  property_count: 6
  slug: nana800-io-create-action-node-dto
- name: CreateTriggerNodeDto
  property_count: 6
  slug: nana800-io-create-trigger-node-dto
- name: UpdateAutoTopupDto
  property_count: 3
  slug: nana800-io-update-auto-topup-dto
- name: UpdateNodeDto
  property_count: 6
  slug: nana800-io-update-node-dto
- name: UpdatePaymentAccountDto
  property_count: 3
  slug: nana800-io-update-payment-account-dto
jsonld:
- class_count: 47
  name: Nana800 Io Context
  property_count: 126
  slug: nana800-io-context
layout: provider
mcp_servers:
- description: Local (stdio) MCP server requiring an API key; 59 tools listed.
  name: nana800 MCP server
  slug: nana800-mcp-server
modified: '2026-12-25'
name: nana800
nav: Providers
network: true
overview: 'nana800 publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 7 APIs, including Node API, Node Process API, Payment Account API, and 4 more. Tagged areas include Company, Automation, No-Code, Workflows, and Integration.


  The nana800 catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  nana800''s developer surface includes authentication, documentation, API reference, developer portal, signup flow, pricing, support, and 30 more developer resources.'
plans:
- name: nana800 Plans Pricing
  plan_count: 2
  slug: nana800-io-plans-pricing
random_paper: 27
rate_limits:
- limit_count: 12
  name: nana800 Rate Limits
  slug: nana800-io-rate-limits
rules:
- authorship: generated
  effective_rule_count: 87
  extends:
  - spectral:oas
  name: nana800 API Rules
  rule_count: 46
  severity_counts:
    error: 42
    hint: 0
    info: 2
    warn: 2
  slug: nana800-io-rules
score:
  band: developing
  composite: 43.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.65
      facet: regulatory
      mean: 15.1
      score: 26.1
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 42.37
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 43.31
  coverage:
    artifact_dirs: 26
    catalog_earned: 82.8
    catalog_earned_first_party: 20.0
    catalog_gap: 32.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 53.2
    contract_governance: 22.0
    contract_quality: 24.3
    developer_ergonomics: 52.9
    discoverability: 71.7
    operational_transparency: 40.5
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 6
      marker_coverage: 100.0
      total: 6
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
    score: 0.0
security:
- kind: authentication
  name: nana800 Authentication
  slug: nana800-io-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: nana800 Domain Security
  slug: nana800-io-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
skill_count: 3
skills:
- name: nana800-io-backup-and-restore-scheme
  slug: nana800-io-backup-and-restore-scheme
  url: https://artifacts.apis.io/nana800-io/skills/nana800-io-backup-and-restore-scheme.md
- name: nana800-io-build-webhook-automation
  slug: nana800-io-build-webhook-automation
  url: https://artifacts.apis.io/nana800-io/skills/nana800-io-build-webhook-automation.md
- name: nana800-io-debug-failed-runs
  slug: nana800-io-debug-failed-runs
  url: https://artifacts.apis.io/nana800-io/skills/nana800-io-debug-failed-runs.md
slug: nana800-io
tags:
- Company
- Automation
- No-Code
- Workflows
- Integration
- Analytics
- MCP
- Russia
website: https://nana800.io/
---
