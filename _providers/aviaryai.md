---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - security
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
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 52.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 24
  human_in_the_loop: 0
  name: AviaryAI Agentic Access
  operation_count: 46
  slug: aviaryai-agentic-access
  summary_line: 46 operations · 24 acting
api_count: 1
apis:
- baseURL: https://osprey.helloaviary.com/api
  baseurl_source: declared
  description: Audit trail of every configured action that ran on a call. External listings require `call_id` and are scoped to the caller's client; internal listings support broader filters.
  name: AviaryAI Action Logs API
  slug: aviaryai-actionlogs-api
- baseURL: https://osprey.helloaviary.com/api
  baseurl_source: declared
  description: Internal-only CRUD for `configured_actions` — the per-client instantiations of an entry in the `action_definitions` catalog. Create/update validate `action_params` against the linked definition's `par
  name: AviaryAI Actions API
  slug: aviaryai-actions-api
- baseURL: https://osprey.helloaviary.com/api
  baseurl_source: declared
  description: Call lifecycle verbs — pause, unpause, freeze, unfreeze. These are thin wrappers around internal helpers; external callers infer `client_id` from their API key (the body must omit it), internal caller
  name: AviaryAI Call Actions API
  slug: aviaryai-callactions-api
- baseURL: https://osprey.helloaviary.com/api
  baseurl_source: declared
  description: Internal-only observability data for a call (latency percentiles, STT confidence, TTS cache stats, etc.). One row per call, looked up by `call_id`.
  name: AviaryAI Call Metrics API
  slug: aviaryai-callmetrics-api
- baseURL: https://osprey.helloaviary.com/api
  baseurl_source: declared
  description: Individual outbound/inbound call records (calls + calls_auditor). External callers see a curated projection plus a locked auditor allowlist; internal callers see every column on both tables.
  name: AviaryAI Calls API
  slug: aviaryai-calls-api
- baseURL: https://osprey.helloaviary.com/api
  baseurl_source: declared
  description: Single- or multi-record customer ingestion. Served from `/singleAccountCallStart` and `/multipleAccountCallStart`.
  name: AviaryAI Customer Data API
  slug: aviaryai-customer-data-api
- baseURL: https://osprey.helloaviary.com/api
  baseurl_source: declared
  description: Customer records and their dynamic data (customers + customer_data + customer_data_mapping). External callers see friendly-keyed JSON decoded through the per-(client_id, use_case_id) mapping; internal
  name: AviaryAI Customers API
  slug: aviaryai-customers-api
- baseURL: https://osprey.helloaviary.com/api
  baseurl_source: declared
  description: Per-client wirings of third-party connectors (client_integrations joined to integrations). External listings omit the `config` JSONB because it stores vendor credentials.
  name: AviaryAI Integrations API
  slug: aviaryai-integrations-api
- baseURL: https://osprey.helloaviary.com/api
  baseurl_source: declared
  description: Retrieve client and use-case column mappings keyed by API key. Served from `/getMapping`.
  name: AviaryAI Mappings API
  slug: aviaryai-mappings-api
- baseURL: https://osprey.helloaviary.com/api
  baseurl_source: declared
  description: Return CSV-shaped JSON for a given client/use-case or call id. Served from `/getOutputFile` and `/getOutputFileByCallID`.
  name: AviaryAI Output API
  slug: aviaryai-output-api
- baseURL: https://osprey.helloaviary.com/api
  baseurl_source: declared
  description: Cron++ scheduling rules — every "campaign window" is a row in `scheduling_rules`. External callers can manage rules for use cases their API key owns (DELETE soft-deletes via `enabled = false`); intern
  name: AviaryAI Scheduling Rules API
  slug: aviaryai-schedulingrules-api
- baseURL: https://osprey.helloaviary.com/api
  baseurl_source: declared
  description: Client use cases (clients_use_cases table).
  name: AviaryAI Use Cases API
  slug: aviaryai-use-cases-api
artifact_total: 30
common:
- group: agent
  href: https://artifacts.apis.io/aviaryai/agentic-access/aviaryai-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/aviaryai-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/aviaryai/rules/aviaryai-rules.yml
  title: ''
  type: Spectral
  url: rules/aviaryai-rules.yml
- group: design
  href: https://artifacts.apis.io/aviaryai/json-ld/aviaryai-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/aviaryai-context.jsonld
- group: design
  href: https://artifacts.apis.io/aviaryai/vocabulary/aviaryai-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/aviaryai-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/aviaryai/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/aviaryai/data-model/aviaryai-data-model.yml
  title: ''
  type: DataModel
  url: data-model/aviaryai-data-model.yml
- group: design
  href: https://artifacts.apis.io/aviaryai/conventions/aviaryai-conventions.yml
  title: ''
  type: Conventions
  url: conventions/aviaryai-conventions.yml
- group: start
  href: https://artifacts.apis.io/aviaryai/sandbox/aviaryai-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/aviaryai-sandbox.yml
- group: operate
  href: https://artifacts.apis.io/aviaryai/lifecycle/aviaryai-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/aviaryai-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/aviaryai/lifecycle/aviaryai-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/aviaryai-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/aviaryai/errors/aviaryai-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/aviaryai-error-codes.yml
- group: design
  href: https://artifacts.apis.io/aviaryai/errors/aviaryai-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/aviaryai-problem-types.yml
- group: design
  href: https://artifacts.apis.io/aviaryai/conformance/aviaryai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/aviaryai-conformance.yml
- group: other
  href: https://artifacts.apis.io/aviaryai/overlays/aviaryai-v1-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/aviaryai-v1-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/aviaryai/llms/aviaryai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/aviaryai-llms.txt
- group: build
  href: https://artifacts.apis.io/aviaryai/mcp/aviaryai-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/aviaryai-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/aviaryai/mcp/aviaryai-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/aviaryai-mcp.yml
- group: auth
  href: https://artifacts.apis.io/aviaryai/well-known/aviaryai-docs-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/aviaryai-docs-security.txt
- group: agent
  href: https://artifacts.apis.io/aviaryai/well-known/aviaryai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/aviaryai-well-known.yml
- group: other
  href: https://artifacts.apis.io/aviaryai/hosts/aviaryai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/aviaryai-hosts.yml
- group: build
  href: https://artifacts.apis.io/aviaryai/integrations/aviaryai-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/aviaryai-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/aviaryai/vendors/aviaryai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/aviaryai-vendors.yml
- group: auth
  href: https://artifacts.apis.io/aviaryai/authentication/aviaryai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/aviaryai-authentication.yml
- group: auth
  href: https://artifacts.apis.io/aviaryai/security/aviaryai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/aviaryai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.helloaviary.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://api-docs.helloaviary.ai/
- group: agent
  title: ''
  type: LLMsTxt
  url: https://api-docs.helloaviary.ai/llms.txt
- group: company
  title: ''
  type: Blog
  url: https://www.helloaviary.ai/blog
- group: company
  title: ''
  type: About
  url: https://www.helloaviary.ai/about-us
- group: auth
  title: ''
  type: Compliance
  url: https://www.helloaviary.ai/compliance-and-security
- group: auth
  title: ''
  type: TrustCenter
  url: https://trust.helloaviary.ai/
- group: build
  title: ''
  type: Integrations
  url: https://www.helloaviary.ai/integrations
- group: company
  title: ''
  type: Careers
  url: https://jobs.gem.com/aviary
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.helloaviary.ai/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.helloaviary.ai/privacy-policy
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/helloaviary/
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/@AviaryAI
- group: other
  title: ''
  type: YCombinator
  url: https://www.ycombinator.com/companies/aviaryai
created: '2026-12-09'
description: AviaryAI (operated by Cambio Financial Health, Inc., branded Aviary) is a Y Combinator-backed company building AI voice and RCS text agents for credit unions, banks and insurance providers. Its platform runs branded outbound member outreach for collections, deposit growth, loan funding, dormancy and new-member onboarding, plus an AI knowledge base, integrating with cores and CRMs such as Jack Henry Symitar, Fiserv DNA, Corelation KeyStone and Salesforce. The Aviary APIs, documented on GitBook, cover calls, customers, call metrics, actions, scheduling rules, mappings and integrations.
image: https://cdn.prod.website-files.com/65aa5294db0571a7cc381ef0/65ae6ef5107d4bc4e2fe122d_image-1_smaller.png
json_schemas:
- name: ConfiguredActionCreateRequest
  property_count: 9
  slug: aviaryai-configured-action-create-request
- name: CustomerPatchRequest
  property_count: 7
  slug: aviaryai-customer-patch-request
- name: SchedulingRuleCreateRequest
  property_count: 9
  slug: aviaryai-scheduling-rule-create-request
- name: SchedulingRulePatchRequest
  property_count: 9
  slug: aviaryai-scheduling-rule-patch-request
- name: SingleAccountCallStartRequest
  property_count: 0
  slug: aviaryai-single-account-call-start-request
- name: UseCaseInternal
  property_count: 29
  slug: aviaryai-use-case-internal
jsonld:
- class_count: 57
  name: Aviaryai Context
  property_count: 176
  slug: aviaryai-context
layout: provider
mcp_servers:
- description: Remote MCP server at api-docs.helloaviary.ai; 4 tools listed.
  name: Aviary Apis Docs MCP Server
  slug: api-docs-helloaviary-ai-gitbook-mcp
modified: '2026-12-09'
name: AviaryAI
nav: Providers
network: true
overview: 'AviaryAI publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 12 APIs, including Action Logs API, Actions API, Call Actions API, and 9 more. Tagged areas include Company, Artificial Intelligence, Voice Agents, Conversational AI, and Financial Services.


  The AviaryAI catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  AviaryAI''s developer surface includes sandbox, authentication, documentation, engineering blog, YouTube channel, and 33 more developer resources.'
plans:
- name: AviaryAI Plans Pricing
  plan_count: 0
  slug: aviaryai-plans-pricing
random_paper: 14
rate_limits:
- limit_count: 0
  name: AviaryAI Rate Limits
  slug: aviaryai-rate-limits
rules:
- authorship: generated
  effective_rule_count: 100
  extends:
  - spectral:oas
  name: AviaryAI API Rules
  rule_count: 59
  severity_counts:
    error: 43
    hint: 0
    info: 4
    warn: 12
  slug: aviaryai-rules
score:
  band: developing
  composite: 45.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.62
      facet: regulatory
      mean: 20.4
      score: 24.5
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 45.33
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 45.24
  coverage:
    artifact_dirs: 27
    catalog_earned: 62.8
    catalog_earned_first_party: 0.0
    catalog_gap: 52.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 29.8
    contract_governance: 35.6
    contract_quality: 72.1
    developer_ergonomics: 32.0
    discoverability: 85.0
    operational_transparency: 16.7
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 12
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Banking & Open Finance
    regime_id: banking_open_finance
    score: 24.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: AviaryAI Authentication
  slug: aviaryai-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: AviaryAI Domain Security
  slug: aviaryai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 4
skills:
- name: manage-customers-and-calls
  slug: aviaryai-manage-customers-and-calls
  url: https://artifacts.apis.io/aviaryai/skills/aviaryai-manage-customers-and-calls.md
- name: manage-scheduling-rules
  slug: aviaryai-manage-scheduling-rules
  url: https://artifacts.apis.io/aviaryai/skills/aviaryai-manage-scheduling-rules.md
- name: pause-and-freeze-calls
  slug: aviaryai-pause-and-freeze-calls
  url: https://artifacts.apis.io/aviaryai/skills/aviaryai-pause-and-freeze-calls.md
- name: start-outbound-calls
  slug: aviaryai-start-outbound-calls
  url: https://artifacts.apis.io/aviaryai/skills/aviaryai-start-outbound-calls.md
slug: aviaryai
tags:
- Company
- Artificial Intelligence
- Voice Agents
- Conversational AI
- Financial Services
- Credit Union
- Banking
- Collection
website: https://www.helloaviary.ai/
---
