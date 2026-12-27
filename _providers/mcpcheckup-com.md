---
access_model:
  confidence: low
  label: Free
  onboarding: unknown
  pricing: free
  public: false
  source:
  - plans
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: partial
    agentic_access: false
    agentic_commerce: false
    auth_clarity: false
    cli: na
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: hosted
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: false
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
  score: 22.4
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: MCP Checkup provides a free online tool to test MCP (Message Control Protocol) servers via its API.
  name: MCP Checkup
  slug: mcp-checkup
- description: 'MCP Checkup API as documented publicly: 40 operations. Contract generated from the documentation by API Evangelist (2026-11-18); not the provider''s own document.'
  name: MCP Checkup API
  slug: mcpcheckup-com-api
artifact_total: 14
common:
- group: commercial
  href: https://artifacts.apis.io/mcpcheckup-com/plans/mcpcheckup-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/mcpcheckup-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/mcpcheckup-com/rules/mcpcheckup-com-rules.yml
  title: ''
  type: Spectral
  url: rules/mcpcheckup-com-rules.yml
- group: design
  href: https://artifacts.apis.io/mcpcheckup-com/json-ld/mcpcheckup-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/mcpcheckup-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/mcpcheckup-com/vocabulary/mcpcheckup-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/mcpcheckup-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/mcpcheckup-com/data-model/mcpcheckup-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/mcpcheckup-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/mcpcheckup-com/conformance/mcpcheckup-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/mcpcheckup-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/mcpcheckup-com/llms/mcpcheckup-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/mcpcheckup-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/mcpcheckup-com/mcp/mcpcheckup-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/mcpcheckup-com-mcp.yml
- group: auth
  href: https://artifacts.apis.io/mcpcheckup-com/well-known/mcpcheckup-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/mcpcheckup-com-security.txt
- group: agent
  href: https://artifacts.apis.io/mcpcheckup-com/well-known/mcpcheckup-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/mcpcheckup-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/mcpcheckup-com/hosts/mcpcheckup-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/mcpcheckup-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/mcpcheckup-com/vendors/mcpcheckup-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/mcpcheckup-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://mcpcheckup.com/terms
- group: operate
  title: ''
  type: Support
  url: https://mcpcheckup.com/check/plcgateway/support
- group: auth
  title: ''
  type: Security
  url: https://mcpcheckup.com/security
- group: start
  title: ''
  type: Sandbox
  url: https://mcpcheckup.com/check/ableandagent/sandbox
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://mcpcheckup.com/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://mcpcheckup.com/pricing
- group: company
  title: ''
  type: Newsroom
  url: https://mcpcheckup.com/check/raydn/news
- group: start
  title: ''
  type: Login
  url: https://mcpcheckup.com/signin
- group: docs
  title: ''
  type: Documentation
  url: https://mcpcheckup.com/check/walt/docs
- group: operate
  title: ''
  type: ChangeLog
  url: https://mcpcheckup.com/check/releases/mcp
- group: company
  title: ''
  type: Blog
  url: https://mcpcheckup.com/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/mcpcheckup
- group: auth
  href: https://artifacts.apis.io/mcpcheckup-com/security/mcpcheckup-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/mcpcheckup-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/mcpcheckup-com/security/mcpcheckup-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/mcpcheckup-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://mcpcheckup.com/
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/mcpcheckup/preflight
coverage:
  checked: '2026-11-18'
  detail: Documentation pages are rendered via JavaScript, preventing machine-readable contract discovery.
  evidence:
  - status: 200
    url: https://mcpcheckup.com/check/walt/docs
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-18'
description: MCP Checkup provides a free online tool to test MCP (Message Control Protocol) servers. Users can paste a server URL and instantly see handshake details, supported tools, and protocol checks without needing to sign up. The service aims to help developers and operators quickly diagnose MCP server configurations and ensure compliance with standards.
image: https://mcpcheckup.com/og/site-en.png
json_schemas:
- name: PostApiPapersIdReportsRequest
  property_count: 8
  slug: mcpcheckup-com-post-api-papers-id-reports-request
- name: PostV1ResponsesRequest
  property_count: 4
  slug: mcpcheckup-com-post-v1-responses-request
- name: PostValidatePhoneRequest
  property_count: 2
  slug: mcpcheckup-com-post-validate-phone-request
- name: PostValidateTaxIdRequest
  property_count: 2
  slug: mcpcheckup-com-post-validate-tax-id-request
- name: PostVatPriceRequest
  property_count: 3
  slug: mcpcheckup-com-post-vat-price-request
- name: PostVatValidateRequest
  property_count: 2
  slug: mcpcheckup-com-post-vat-validate-request
jsonld:
- class_count: 9
  name: Mcpcheckup Com Context
  property_count: 23
  slug: mcpcheckup-com-context
layout: provider
mcp_servers:
- description: Remote MCP server at mcpcheckup.com.
  name: MCP Checkup MCP Server
  slug: mcpcheckup-com-mcp-yml
modified: '2026-11-18'
name: MCP Checkup
nav: Providers
network: true
overview: 'MCP Checkup is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Monitoring, Diagnostics, MCP, and Open Source.


  The MCP Checkup catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  MCP Checkup''s developer surface includes support, sandbox, pricing, documentation, changelog, engineering blog, and 22 more developer resources.'
plans:
- name: MCP Checkup Plans Pricing
  plan_count: 2
  slug: mcpcheckup-com-plans-pricing
random_paper: 23
rules:
- authorship: generated
  effective_rule_count: 79
  extends:
  - spectral:oas
  name: MCP Checkup API Rules
  rule_count: 38
  severity_counts:
    error: 35
    hint: 0
    info: 1
    warn: 2
  slug: mcpcheckup-com-rules
score:
  band: thin
  composite: 39.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.71
      facet: regulatory
      mean: 15.1
      score: 26.5
      weight: 0.15
    base: 37.25
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 38.96
  coverage:
    artifact_dirs: 21
    catalog_earned: 65.8
    catalog_earned_first_party: 8.0
    catalog_gap: 49.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 53.2
    contract_governance: 22.0
    contract_quality: 26.1
    developer_ergonomics: 29.5
    discoverability: 78.3
    operational_transparency: 28.6
  previous_composite: 39.0
  provenance:
    conformance: derived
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
    score: 26.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/mcpcheckup-com/mcpcheckup-com-2026-12-08T230430.png
security:
- kind: domain-security
  name: MCP Checkup Domain Security
  slug: mcpcheckup-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: MCP Checkup Vulnerability Disclosure
  slug: mcpcheckup-com-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: mcpcheckup-com
tags:
- Company
- Monitoring
- Diagnostics
- MCP
- Open Source
- Tool
website: https://mcpcheckup.com/
---
