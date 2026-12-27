---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: conformant
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: hosted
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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 30.9
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: API for xNotePadAI providing note management and AI features. Documentation at the developer portal.
  name: xNotePadAI API
  slug: xnotepadai-api
- baseURL: https://www.xnotepadai.com
  baseurl_source: declared
  description: xNotePadAI API as documented publicly. Contract generated from the documentation by API Evangelist (2026-11-29); not the provider's own document.
  name: xNotePadAI API
  slug: xnotepadai-com-api
artifact_total: 12
common:
- group: other
  href: https://artifacts.apis.io/xnotepadai-com/capabilities/xnotepadai-com-capability-edges.yml
  title: xNotePadAI Business Capability Map
  type: CapabilityMap
  url: capabilities/xnotepadai-com-capability-edges.yml
- group: design
  href: https://artifacts.apis.io/xnotepadai-com/rules/xnotepadai-com-rules.yml
  title: ''
  type: Spectral
  url: rules/xnotepadai-com-rules.yml
- group: design
  href: https://artifacts.apis.io/xnotepadai-com/json-ld/xnotepadai-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/xnotepadai-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/xnotepadai-com/vocabulary/xnotepadai-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/xnotepadai-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/xnotepadai-com/data-model/xnotepadai-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/xnotepadai-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/xnotepadai-com/conformance/xnotepadai-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/xnotepadai-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/xnotepadai-com/llms/xnotepadai-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/xnotepadai-com-llms.txt
- group: other
  href: https://artifacts.apis.io/xnotepadai-com/a2a/xnotepadai-com-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/xnotepadai-com-a2a.yml
- group: agent
  href: https://artifacts.apis.io/xnotepadai-com/mcp/xnotepadai-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/xnotepadai-com-mcp.yml
- group: agent
  href: https://artifacts.apis.io/xnotepadai-com/well-known/xnotepadai-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/xnotepadai-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/xnotepadai-com/hosts/xnotepadai-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/xnotepadai-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/xnotepadai-com/vendors/xnotepadai-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/xnotepadai-com-vendors.yml
- group: operate
  title: ''
  type: ChangeLog
  url: https://xnotepadai.com/releases/
- group: auth
  href: https://artifacts.apis.io/xnotepadai-com/security/xnotepadai-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/xnotepadai-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://xnotepadai.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://xnotepadai.com/developers/
- group: docs
  title: ''
  type: Documentation
  url: https://xnotepadai.com/developers/
- group: docs
  title: ''
  type: APIReference
  url: https://xnotepadai.com/developers/
- group: start
  title: ''
  type: GettingStarted
  url: https://xnotepadai.com/how-it-works/
- group: operate
  title: ''
  type: Support
  url: https://xnotepadai.com/contact/
- group: company
  title: ''
  type: Blog
  url: https://xnotepadai.com/blog/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://xnotepadai.com/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://xnotepadai.com/privacy/
coverage:
  checked: '2026-11-29'
  detail: Developer portal provides HTML docs but no OpenAPI, AsyncAPI, GraphQL, or other machine‑readable spec.
  evidence:
  - status: 200
    url: https://xnotepadai.com/developers/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-28'
description: xNotePadAI is a free, instant online notepad built by xSoft Ltd, offering private encrypted AI-driven note taking without signup. All data stays in the browser, leveraging local storage and Web Crypto API for 100% privacy. The service runs on Cloudflare Workers and integrates AI assistance, providing auto‑save, markdown preview, and offline access. It targets users seeking secure, accessible productivity tools, emphasizing no tracking, no cookies, and open‑source‑style transparency.
image: https://www.xnotepadai.com/social-card.svg
json_schemas:
- name: PostApiMcpProtocolRequest
  property_count: 4
  slug: xnotepadai-com-post-api-mcp-protocol-request
- name: PostApiMcpReadRequest
  property_count: 1
  slug: xnotepadai-com-post-api-mcp-read-request
- name: PostApiMcpReadResponse
  property_count: 5
  slug: xnotepadai-com-post-api-mcp-read-response
- name: PostApiMcpRequest
  property_count: 4
  slug: xnotepadai-com-post-api-mcp-request
- name: PostApiMcpRequest2
  property_count: 4
  slug: xnotepadai-com-post-api-mcp-request2
- name: PostApiMcpTransportRequest
  property_count: 1
  slug: xnotepadai-com-post-api-mcp-transport-request
jsonld:
- class_count: 6
  name: Xnotepadai Com Context
  property_count: 8
  slug: xnotepadai-com-context
layout: provider
mcp_servers:
- description: Remote MCP server at www.xnotepadai.com requiring an API key.
  name: xNotePadAI MCP Server
  slug: xnotepadai-com-mcp-yml
modified: '2026-11-28'
name: xNotePadAI
nav: Providers
network: true
overview: 'xNotePadAI is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Notepad, Artificial Intelligence, Privacy, Free, and Productivity.


  The xNotePadAI catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  xNotePadAI''s developer surface includes changelog, documentation, API reference, getting-started guide, support, engineering blog, and 17 more developer resources.'
random_paper: 33
rules:
- authorship: generated
  effective_rule_count: 84
  extends:
  - spectral:oas
  name: xNotePadAI API Rules
  rule_count: 43
  severity_counts:
    error: 41
    hint: 0
    info: 1
    warn: 1
  slug: xnotepadai-com-rules
score:
  band: thin
  composite: 30.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.12
      facet: regulatory
      mean: 15.1
      score: 14.3
      weight: 0.15
    base: 30.88
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 30.76
  coverage:
    artifact_dirs: 21
    catalog_earned: 54.8
    catalog_earned_first_party: 0.0
    catalog_gap: 60.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 22.0
    contract_quality: 25.9
    developer_ergonomics: 44.2
    discoverability: 76.7
    operational_transparency: 14.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 30.8
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 14.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: xNotePadAI Domain Security
  slug: xnotepadai-com-domain-security
  summary_line: TLSv1.3 · DMARC
slug: xnotepadai-com
tags:
- Notepad
- Artificial Intelligence
- Privacy
- Free
- Productivity
website: https://xnotepadai.com/
---
