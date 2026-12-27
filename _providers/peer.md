---
access_model:
  confidence: medium
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
  public: false
  source:
  - authentication
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: documented
    event_surface_described: false
    idempotency: derived
    markdown_negotiation: na
    mcp_registry_listing: na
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
  score: 26.5
  scored_at: '2026-12-26'
api_count: 2
apis:
- baseURL: https://peerfreight.ai
  baseurl_source: declared
  description: HTTP API for submitting domestic US freight quote requests (RFQs) to Peer Freight from an ERP, script or agent. Validate a submission without saving it, submit one or many loads with an idempotency ke
  name: Peer Freight Quote Request API
  slug: quote-request-api
- description: 'Remote Model Context Protocol server over Streamable HTTP with no authentication, letting Claude, ChatGPT or a code editor read the quote request contract, validate and submit freight quote requests, '
  name: Peer Freight MCP Server
  slug: mcp-server
artifact_total: 12
common:
- group: operate
  href: https://artifacts.apis.io/peer/rate-limits/peer-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/peer-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/peer/rules/peer-rules.yml
  title: ''
  type: Spectral
  url: rules/peer-rules.yml
- group: design
  href: https://artifacts.apis.io/peer/json-ld/peer-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/peer-context.jsonld
- group: design
  href: https://artifacts.apis.io/peer/vocabulary/peer-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/peer-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/peer/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/peer/data-model/peer-data-model.yml
  title: ''
  type: DataModel
  url: data-model/peer-data-model.yml
- group: design
  href: https://artifacts.apis.io/peer/conventions/peer-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/peer-conventions.yml
- group: design
  href: https://artifacts.apis.io/peer/conventions/peer-conventions.yml
  title: ''
  type: Conventions
  url: conventions/peer-conventions.yml
- group: auth
  href: https://artifacts.apis.io/peer/authentication/peer-authentication.yml
  title: ''
  type: Authentication
  url: authentication/peer-authentication.yml
- group: design
  href: https://artifacts.apis.io/peer/errors/peer-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/peer-error-codes.yml
- group: design
  href: https://artifacts.apis.io/peer/conformance/peer-conformance.yml
  title: ''
  type: Conformance
  url: conformance/peer-conformance.yml
- group: agent
  href: https://artifacts.apis.io/peer/llms/peer-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/peer-llms.txt
- group: build
  href: https://artifacts.apis.io/peer/mcp/peer-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/peer-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/peer/mcp/peer-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/peer-mcp.yml
- group: other
  href: https://artifacts.apis.io/peer/hosts/peer-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/peer-hosts.yml
- group: other
  href: https://artifacts.apis.io/peer/vendors/peer-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/peer-vendors.yml
- group: auth
  href: https://artifacts.apis.io/peer/security/peer-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/peer-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://peerfreight.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://peerfreight.ai/learn
- group: docs
  title: ''
  type: APIReference
  url: https://peerfreight.ai/mcp.md
- group: start
  title: ''
  type: DeveloperPortal
  url: https://peerfreight.ai/mcp
- group: start
  title: ''
  type: SignUp
  url: https://peerfreight.ai/interest
- group: commercial
  title: ''
  type: TermsOfService
  url: https://peerfreight.ai/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://peerfreight.ai/privacy
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/peerfreight
- group: commercial
  title: ''
  type: GlobalPrivacyControl
  url: https://peerfreight.ai/privacy
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://peerfreight.ai/privacy
created: '2026-12-23'
description: Peer Freight (PeerCV, Inc., a Y Combinator company) is an AI-native freight broker of record for domestic US full truckload shipments, licensed as an FMCSA Broker of Property (MC 45653022, USDOT 5766712). Shippers hand Peer a load and Peer quotes it, sources and vets the carrier, tracks it and handles exceptions through delivery. Peer publishes a no-key Quote Request API and a remote MCP server so ERPs, scripts and AI agents can validate and submit freight quote requests, answer follow-up questions and check submission status.
image: https://peerfreight.ai/site/favicon.png
json_schemas:
- name: Peer Quote Request Contract
  property_count: 0
  slug: peer-quote-request-contract
jsonld:
- class_count: 6
  name: Peer Context
  property_count: 9
  slug: peer-context
layout: provider
mcp_servers:
- description: Remote MCP server at peerfreight.ai; 6 tools listed.
  name: Peer Freight MCP Server
  slug: peer-freight-mcp-server
modified: '2026-12-23'
name: Peer Freight
nav: Providers
network: true
overview: 'Peer Freight is listed with 2 APIs on the [APIs.io](https://apis.io/) network, including Quote Request API, and 1 more. Tagged areas include Company, Freight, Logistics, Trucking, and Freight Brokerage.


  The Peer Freight catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Peer Freight''s developer surface includes authentication, documentation, API reference, signup flow, and 23 more developer resources.'
plans:
- name: Peer Freight Plans Pricing
  plan_count: 0
  slug: peer-plans-pricing
random_paper: 28
rate_limits:
- limit_count: 6
  name: Peer Freight Rate Limits
  slug: peer-rate-limits
rules:
- authorship: generated
  effective_rule_count: 80
  extends:
  - spectral:oas
  name: Peer Freight API Rules
  rule_count: 39
  severity_counts:
    error: 37
    hint: 0
    info: 1
    warn: 1
  slug: peer-rules
score:
  band: thin
  composite: 34.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.84
      facet: regulatory
      mean: 15.1
      score: 27.4
      weight: 0.15
    base: 32.87
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 34.72
  coverage:
    artifact_dirs: 22
    catalog_earned: 68.2
    catalog_earned_first_party: 12.0
    catalog_gap: 46.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 27.7
    contract_governance: 22.0
    contract_quality: 22.7
    developer_ergonomics: 39.0
    discoverability: 75.0
    operational_transparency: 28.6
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 27.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Peer Freight Authentication
  slug: peer-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Peer Freight Domain Security
  slug: peer-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 2
skills:
- name: peer-follow-up-quote-request
  slug: peer-follow-up-quote-request
  url: https://artifacts.apis.io/peer/skills/peer-follow-up-quote-request.md
- name: peer-submit-quote-request
  slug: peer-submit-quote-request
  url: https://artifacts.apis.io/peer/skills/peer-submit-quote-request.md
slug: peer
tags:
- Company
- Freight
- Logistics
- Trucking
- Freight Brokerage
- Shipping
- Quotes
- MCP
- Artificial Intelligence
- Transportation
website: https://peerfreight.ai/
---
