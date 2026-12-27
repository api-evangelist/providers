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
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 40.7
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://themailx.com
  baseurl_source: declared
  description: mailX API as documented publicly. Contract generated from the documentation by API Evangelist (2026-11-26); not the provider's own document.
  name: mailX API
  slug: themailx-com-api
artifact_total: 11
common:
- group: design
  href: https://artifacts.apis.io/themailx-com/rules/themailx-com-rules.yml
  title: ''
  type: Spectral
  url: rules/themailx-com-rules.yml
- group: design
  href: https://artifacts.apis.io/themailx-com/json-ld/themailx-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/themailx-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/themailx-com/vocabulary/themailx-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/themailx-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/themailx-com/data-model/themailx-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/themailx-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/themailx-com/conformance/themailx-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/themailx-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/themailx-com/llms/themailx-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/themailx-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/themailx-com/mcp/themailx-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/themailx-com-mcp.yml
- group: agent
  href: https://artifacts.apis.io/themailx-com/well-known/themailx-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/themailx-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/themailx-com/hosts/themailx-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/themailx-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/themailx-com/vendors/themailx-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/themailx-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://themailx.com/terms-of-use
- group: operate
  title: ''
  type: Support
  url: https://help.themailx.com
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://themailx.com/privacy-policy
- group: company
  title: ''
  type: Blog
  url: https://blog.themailx.com
- group: docs
  title: ''
  type: Documentation
  url: https://help.themailx.com/
- group: auth
  href: https://artifacts.apis.io/themailx-com/security/themailx-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/themailx-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://themailx.com/
coverage:
  checked: '2026-11-26'
  detail: API documentation page returns HTML with no machine‑readable OpenAPI/AsyncAPI spec.
  evidence:
  - status: 200
    url: https://themailx.com/docs/api
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-26'
description: mailX provides free tools to check email DNS records such as SPF, DKIM, DMARC, MX, BIMI and blacklist status, offering clear fixes. It also offers an API and MCP server for AI agents to integrate these checks programmatically. The service aims to simplify email authentication configuration and improve deliverability.
json_schemas:
- name: PostApiV1SmtpCheckRequest
  property_count: 7
  slug: themailx-com-post-api-v1-smtp-check-request
- name: PostMcpRequest
  property_count: 4
  slug: themailx-com-post-mcp-request
- name: PostMcpResponse
  property_count: 4
  slug: themailx-com-post-mcp-response
- name: PostV1MessagesRequest
  property_count: 5
  slug: themailx-com-post-v1-messages-request
- name: PostV1ResponsesRequest
  property_count: 3
  slug: themailx-com-post-v1-responses-request
- name: PostV1ResponsesResponse
  property_count: 3
  slug: themailx-com-post-v1-responses-response
jsonld:
- class_count: 25
  name: Themailx Com Context
  property_count: 32
  slug: themailx-com-context
layout: provider
mcp_servers:
- description: Remote MCP server at themailx.com.
  name: mailX MCP Server
  slug: themailx-com-mcp-yml
modified: '2026-11-26'
name: mailX
nav: Providers
network: true
overview: 'mailX is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Email, DNS, and Authentication.


  The mailX catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  mailX''s developer surface includes support, engineering blog, documentation, and 14 more developer resources.'
random_paper: 24
rules:
- authorship: generated
  effective_rule_count: 82
  extends:
  - spectral:oas
  name: mailX API Rules
  rule_count: 41
  severity_counts:
    error: 39
    hint: 0
    info: 1
    warn: 1
  slug: themailx-com-rules
score:
  band: emerging
  composite: 24.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.71
      facet: regulatory
      mean: 15.1
      score: 19.8
      weight: 0.15
    base: 23.86
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 24.56
  coverage:
    artifact_dirs: 18
    catalog_earned: 55.8
    catalog_earned_first_party: 0.0
    catalog_gap: 59.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 22.0
    contract_quality: 28.9
    developer_ergonomics: 16.3
    discoverability: 73.3
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 24.6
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
    score: 19.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: mailX Domain Security
  slug: themailx-com-domain-security
  summary_line: TLSv1.3 · DMARC
slug: themailx-com
tags:
- Email
- DNS
- Authentication
website: https://themailx.com/
---
