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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: false
    cli: na
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: true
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
    well_known_catalog: false
  schema_version: '0.2'
  score: 22.2
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: 'isitdns API as documented publicly: 12 operations. Contract generated from the documentation by API Evangelist (2026-11-12); not the provider''s own document.'
  name: isitdns API
  slug: isitdns-net-api
artifact_total: 12
common:
- group: design
  href: https://artifacts.apis.io/isitdns-net/rules/isitdns-net-rules.yml
  title: ''
  type: Spectral
  url: rules/isitdns-net-rules.yml
- group: design
  href: https://artifacts.apis.io/isitdns-net/json-ld/isitdns-net-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/isitdns-net-context.jsonld
- group: design
  href: https://artifacts.apis.io/isitdns-net/vocabulary/isitdns-net-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/isitdns-net-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/isitdns-net/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/isitdns-net/data-model/isitdns-net-data-model.yml
  title: ''
  type: DataModel
  url: data-model/isitdns-net-data-model.yml
- group: design
  href: https://artifacts.apis.io/isitdns-net/conformance/isitdns-net-conformance.yml
  title: ''
  type: Conformance
  url: conformance/isitdns-net-conformance.yml
- group: agent
  href: https://artifacts.apis.io/isitdns-net/llms/isitdns-net-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/isitdns-net-llms.txt
- group: agent
  href: https://artifacts.apis.io/isitdns-net/mcp/isitdns-net-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/isitdns-net-mcp.yml
- group: auth
  href: https://artifacts.apis.io/isitdns-net/well-known/isitdns-net-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/isitdns-net-security.txt
- group: agent
  href: https://artifacts.apis.io/isitdns-net/well-known/isitdns-net-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/isitdns-net-well-known.yml
- group: other
  href: https://artifacts.apis.io/isitdns-net/hosts/isitdns-net-hosts.yml
  title: ''
  type: Hosts
  url: hosts/isitdns-net-hosts.yml
- group: other
  href: https://artifacts.apis.io/isitdns-net/vendors/isitdns-net-vendors.yml
  title: ''
  type: Vendors
  url: vendors/isitdns-net-vendors.yml
- group: auth
  title: ''
  type: Security
  url: https://isitdns.net/wiki/security/ddns
- group: auth
  href: https://artifacts.apis.io/isitdns-net/security/isitdns-net-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/isitdns-net-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/isitdns-net/security/isitdns-net-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/isitdns-net-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://isitdns.net/
- group: docs
  title: ''
  type: Documentation
  url: https://isitdns.net/readme
- group: docs
  title: ''
  type: APIReference
  url: https://isitdns.net/api/domains
- group: start
  title: ''
  type: GettingStarted
  url: https://isitdns.net/readme
- group: commercial
  title: ''
  type: TermsOfService
  url: https://isitdns.net/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://isitdns.net/privacy
- group: operate
  title: ''
  type: Support
  url: https://isitdns.net/help
created: '2026-11-12'
description: Isitdns provides free DNS diagnostics and monitoring tools. It offers a web interface and an API to query DNS resolvers, view latency, and compare results across multiple public DNS providers. The service logs queries anonymously, enforces rate limits, and publishes terms and privacy policies. It aims to help users understand DNS performance and reliability without requiring authentication.
image: https://isitdns.net/og.png?v=123
json_schemas:
- name: GetApiQueryResponse
  property_count: 3
  slug: isitdns-net-get-api-query-response
- name: PostApiQueryRequest
  property_count: 13
  slug: isitdns-net-post-api-query-request
- name: PostApiQueryResponse
  property_count: 1
  slug: isitdns-net-post-api-query-response
- name: PostApiSweepRequest
  property_count: 3
  slug: isitdns-net-post-api-sweep-request
- name: PostApiSweepResponse
  property_count: 1
  slug: isitdns-net-post-api-sweep-response
- name: PostApiTraceResponse
  property_count: 1
  slug: isitdns-net-post-api-trace-response
jsonld:
- class_count: 9
  name: Isitdns Net Context
  property_count: 16
  slug: isitdns-net-context
layout: provider
mcp_servers:
- description: Remote MCP server at isitdns.net.
  name: isitdns MCP Server
  slug: isitdns-net-mcp-yml
modified: '2026-11-12'
name: isitdns
nav: Providers
network: true
overview: 'isitdns is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, DNS, Monitoring, and Free.


  The isitdns catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  isitdns'' developer surface includes documentation, API reference, getting-started guide, support, and 18 more developer resources.'
random_paper: 18
rules:
- authorship: generated
  effective_rule_count: 78
  extends:
  - spectral:oas
  name: isitdns API Rules
  rule_count: 37
  severity_counts:
    error: 35
    hint: 0
    info: 1
    warn: 1
  slug: isitdns-net-rules
score:
  band: thin
  composite: 30.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.04
      facet: regulatory
      mean: 15.1
      score: 28.7
      weight: 0.15
    base: 28.39
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 30.43
  coverage:
    artifact_dirs: 19
    catalog_earned: 52.8
    catalog_earned_first_party: 0.0
    catalog_gap: 62.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 22.0
    contract_quality: 26.1
    developer_ergonomics: 38.8
    discoverability: 68.3
    operational_transparency: 9.5
  previous_composite: 30.4
  provenance:
    conformance: derived
    contracts:
      callable: 0.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: first-party
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 28.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/isitdns-net/isitdns-net-2026-12-08T221343.png
security:
- kind: domain-security
  name: isitdns Domain Security
  slug: isitdns-net-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: isitdns Vulnerability Disclosure
  slug: isitdns-net-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: isitdns-net
tags:
- Company
- DNS
- Monitoring
- Free
website: https://isitdns.net/
---
