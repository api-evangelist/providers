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
    agent_card: conformant
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: false
    cli: na
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: hosted
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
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
  score: 27.3
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Saymon RU Data API - the legal window into the Russian market for AI agents.
  name: Saymon RU Data API
  slug: saymon-ru-data-api
- description: 'Saymon RU Data API - the legal window into the Russian market for AI agents. Russian-language (Runet) data, pay-per-call via x402: company checks by INN (official EGRUL state registry), self-employed '
  name: Saymon RU Data API API
  slug: saymon-ru-data-api-api
artifact_total: 13
common:
- group: design
  href: https://artifacts.apis.io/payforapi-com/rules/payforapi-com-rules.yml
  title: ''
  type: Spectral
  url: rules/payforapi-com-rules.yml
- group: design
  href: https://artifacts.apis.io/payforapi-com/json-ld/payforapi-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/payforapi-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/payforapi-com/vocabulary/payforapi-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/payforapi-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/payforapi-com/data-model/payforapi-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/payforapi-com-data-model.yml
- group: auth
  href: https://artifacts.apis.io/payforapi-com/security/payforapi-com-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/payforapi-com-vulnerability-disclosure.yml
- group: design
  href: https://artifacts.apis.io/payforapi-com/errors/payforapi-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/payforapi-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/payforapi-com/conformance/payforapi-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/payforapi-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/payforapi-com/llms/payforapi-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/payforapi-com-llms.txt
- group: other
  href: https://artifacts.apis.io/payforapi-com/a2a/payforapi-com-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/payforapi-com-a2a.yml
- group: agent
  href: https://artifacts.apis.io/payforapi-com/mcp/payforapi-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/payforapi-com-mcp.yml
- group: auth
  href: https://artifacts.apis.io/payforapi-com/well-known/payforapi-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/payforapi-com-security.txt
- group: agent
  href: https://artifacts.apis.io/payforapi-com/well-known/payforapi-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/payforapi-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/payforapi-com/hosts/payforapi-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/payforapi-com-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://payforapi.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://payforapi.com/privacy
- group: docs
  title: ''
  type: Documentation
  url: https://payforapi.com/docs
- group: docs
  title: ''
  type: APIReference
  url: https://payforapi.com/swagger
- group: auth
  href: https://artifacts.apis.io/payforapi-com/security/payforapi-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/payforapi-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/payforapi-com/security/payforapi-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/payforapi-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://payforapi.com/
created: '2026-11-20'
description: PAYFORAPI.com is a platform that bridges the Russian market with global APIs, offering a unified endpoint for developers to access a catalog of services, data, and AI models. It provides a single payment mechanism, referral incentives, and supports various use cases such as buying, selling, hiring, and task automation. The service emphasizes agentic commerce, handling payments and routing without developer overhead.
image: https://payforapi.com/icon.svg
json_schemas:
- name: CompanyReportRequest
  property_count: 3
  slug: payforapi-com-company-report-request
- name: PochtaDeliveryRequest
  property_count: 8
  slug: payforapi-com-pochta-delivery-request
- name: PochtaDeliveryTimeRequest
  property_count: 4
  slug: payforapi-com-pochta-delivery-time-request
- name: PochtaOfficesRequest
  property_count: 4
  slug: payforapi-com-pochta-offices-request
- name: PochtaTariffRequest
  property_count: 7
  slug: payforapi-com-pochta-tariff-request
- name: RuSearchBulkRequest
  property_count: 2
  slug: payforapi-com-ru-search-bulk-request
jsonld:
- class_count: 25
  name: Payforapi Com Context
  property_count: 46
  slug: payforapi-com-context
layout: provider
mcp_servers:
- description: Remote MCP server at payforapi.com.
  name: PAYFORAPI.com MCP Server
  slug: payforapi-com-mcp-yml
modified: '2026-11-20'
name: PAYFORAPI.com
nav: Providers
network: true
overview: 'PAYFORAPI.com publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs, including Saymon RU Data API API, and 1 more. Tagged areas include Company, Marketplace, Russian, and Agentic Commerce.


  The PAYFORAPI.com catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  PAYFORAPI.com''s developer surface includes documentation, API reference, and 18 more developer resources.'
random_paper: 15
rules:
- authorship: generated
  effective_rule_count: 78
  extends:
  - spectral:oas
  name: PAYFORAPI.com API Rules
  rule_count: 37
  severity_counts:
    error: 34
    hint: 0
    info: 1
    warn: 2
  slug: payforapi-com-rules
score:
  band: thin
  composite: 33.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.71
      facet: regulatory
      mean: 15.1
      score: 26.5
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 32.44
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 33.44
  coverage:
    artifact_dirs: 18
    catalog_earned: 52.8
    catalog_earned_first_party: 0.0
    catalog_gap: 62.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 22.0
    contract_quality: 60.3
    developer_ergonomics: 16.3
    discoverability: 68.3
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 33.4
  provenance:
    conformance: derived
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
    applies: true
    score: 0.0
security:
- kind: domain-security
  name: PAYFORAPI.com Domain Security
  slug: payforapi-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: PAYFORAPI.com Vulnerability Disclosure
  slug: payforapi-com-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: payforapi-com
tags:
- Company
- Marketplace
- Russian
- Agentic Commerce
website: https://payforapi.com/
---
