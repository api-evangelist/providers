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
    error_semantics: derived
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: hosted
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 41.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 8
  human_in_the_loop: 0
  name: SendaFax.ai Agentic Access
  operation_count: 14
  slug: sendafax-ai-agentic-access
  summary_line: 14 operations · 8 acting
api_count: 1
apis:
- baseURL: https://sendafax.ai
  baseurl_source: declared
  description: The Coverage API from SendaFax.ai — 1 operation(s) for coverage.
  name: SendaFax.ai Coverage API
  slug: sendafax-ai-coverage-api
- baseURL: https://sendafax.ai
  baseurl_source: declared
  description: The Faxes API from SendaFax.ai — 3 operation(s) for faxes.
  name: SendaFax.ai Faxes API
  slug: sendafax-ai-faxes-api
- baseURL: https://sendafax.ai
  baseurl_source: declared
  description: The Invoices API from SendaFax.ai — 2 operation(s) for invoices.
  name: SendaFax.ai Invoices API
  slug: sendafax-ai-invoices-api
- baseURL: https://sendafax.ai
  baseurl_source: declared
  description: The Mcp API from SendaFax.ai — 1 operation(s) for mcp.
  name: SendaFax.ai MCP API
  slug: sendafax-ai-mcp-api
artifact_total: 12
common:
- group: other
  href: https://artifacts.apis.io/sendafax-ai/capabilities/sendafax-ai-capability-edges.yml
  title: SendaFax.ai Business Capability Map
  type: CapabilityMap
  url: capabilities/sendafax-ai-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/sendafax-ai/agentic-access/sendafax-ai-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/sendafax-ai-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/sendafax-ai/rules/sendafax-ai-rules.yml
  title: ''
  type: Spectral
  url: rules/sendafax-ai-rules.yml
- group: design
  href: https://artifacts.apis.io/sendafax-ai/json-ld/sendafax-ai-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/sendafax-ai-context.jsonld
- group: design
  href: https://artifacts.apis.io/sendafax-ai/vocabulary/sendafax-ai-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/sendafax-ai-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/sendafax-ai/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/sendafax-ai/data-model/sendafax-ai-data-model.yml
  title: ''
  type: DataModel
  url: data-model/sendafax-ai-data-model.yml
- group: design
  href: https://artifacts.apis.io/sendafax-ai/errors/sendafax-ai-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/sendafax-ai-problem-types.yml
- group: design
  href: https://artifacts.apis.io/sendafax-ai/conformance/sendafax-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/sendafax-ai-conformance.yml
- group: agent
  href: https://artifacts.apis.io/sendafax-ai/llms/sendafax-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/sendafax-ai-llms.txt
- group: build
  href: https://artifacts.apis.io/sendafax-ai/mcp/sendafax-ai-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/sendafax-ai-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/sendafax-ai/mcp/sendafax-ai-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/sendafax-ai-mcp.yml
- group: agent
  href: https://artifacts.apis.io/sendafax-ai/well-known/sendafax-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/sendafax-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/sendafax-ai/hosts/sendafax-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/sendafax-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/sendafax-ai/vendors/sendafax-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/sendafax-ai-vendors.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://sendafax.ai/privacy
- group: start
  title: ''
  type: Login
  url: https://sendafax.ai/login
- group: auth
  href: https://artifacts.apis.io/sendafax-ai/authentication/sendafax-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/sendafax-ai-authentication.yml
- group: auth
  href: https://artifacts.apis.io/sendafax-ai/security/sendafax-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/sendafax-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://sendafax.ai/
created: '2026-11-24'
description: SendaFax.ai provides an API to send faxes programmatically. Users can sign in with Google or email code, upload a document or text, and pay per page only if the fax is successfully delivered. The service offers clear error messages for unsupported destinations, delivers email receipts, and integrates with AI tools like Claude and ChatGPT. Pricing is $1 per page or a discounted $10 for 11 pages, with no default number of pages. The platform emphasizes delivery confirmation before charging.
json_schemas:
- name: SendFaxRequest
  property_count: 8
  slug: sendafax-ai-send-fax-request
jsonld:
- class_count: 1
  name: Sendafax Ai Context
  property_count: 8
  slug: sendafax-ai-context
layout: provider
mcp_servers:
- description: Remote MCP server at sendafax.ai requiring OAuth.
  name: SendaFax.ai MCP Server
  slug: sendafax-ai-mcp-yml
modified: '2026-11-24'
name: SendaFax.ai
nav: Providers
network: true
overview: 'SendaFax.ai publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 4 APIs, including Coverage API, Faxes API, Invoices API, and 1 more. Tagged areas include Fax, Artificial Intelligence, Payments, and Messaging.


  The SendaFax.ai catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  SendaFax.ai''s developer surface includes authentication and 19 more developer resources.'
random_paper: 9
rules:
- authorship: generated
  effective_rule_count: 89
  extends:
  - spectral:oas
  name: SendaFax.ai API Rules
  rule_count: 48
  severity_counts:
    error: 45
    hint: 0
    info: 2
    warn: 1
  slug: sendafax-ai-rules
score:
  band: thin
  composite: 29.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.99
      facet: regulatory
      mean: 19.5
      score: 12.9
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 31.0
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 29.3
  coverage:
    artifact_dirs: 21
    catalog_earned: 46.2
    catalog_earned_first_party: 0.0
    catalog_gap: 68.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 19.1
    contract_governance: 22.0
    contract_quality: 62.1
    developer_ergonomics: 13.4
    discoverability: 63.3
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 29.3
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 4
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 12.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: SendaFax.ai Authentication
  slug: sendafax-ai-authentication
  summary_line: apiKey/http · 2 schemes
- kind: domain-security
  name: SendaFax.ai Domain Security
  slug: sendafax-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 1
skills:
- name: send-fax
  slug: sendafax-ai-send-fax
  url: https://artifacts.apis.io/sendafax-ai/skills/sendafax-ai-send-fax.md
slug: sendafax-ai
tags:
- Fax
- Artificial Intelligence
- Payments
- Messaging
website: https://sendafax.ai/
---
