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
  band: agent-ready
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
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 36.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 5
  human_in_the_loop: 0
  name: FreightUtils Agentic Access
  operation_count: 40
  slug: freightutils-com-agentic-access
  summary_line: 40 operations · 5 acting
api_count: 1
apis:
- baseURL: https://www.freightutils.com
  baseurl_source: declared
  description: The ADR API from FreightUtils — 6 operation(s) for adr.
  name: FreightUtils ADR API
  slug: freightutils-com-adr-api
- baseURL: https://www.freightutils.com
  baseurl_source: declared
  description: The Calculators API from FreightUtils — 10 operation(s) for calculators.
  name: FreightUtils Calculators API
  slug: freightutils-com-calculators-api
- baseURL: https://www.freightutils.com
  baseurl_source: declared
  description: The Composite API from FreightUtils — 1 operation(s) for composite.
  name: FreightUtils Composite API
  slug: freightutils-com-composite-api
- baseURL: https://www.freightutils.com
  baseurl_source: declared
  description: The Consignment API from FreightUtils — 1 operation(s) for consignment.
  name: FreightUtils Consignment API
  slug: freightutils-com-consignment-api
- baseURL: https://www.freightutils.com
  baseurl_source: declared
  description: The Customs API from FreightUtils — 1 operation(s) for customs.
  name: FreightUtils Customs API
  slug: freightutils-com-customs-api
- baseURL: https://www.freightutils.com
  baseurl_source: declared
  description: The Reference API from FreightUtils — 1 operation(s) for reference.
  name: FreightUtils Reference API
  slug: freightutils-com-reference-api
- baseURL: https://www.freightutils.com
  baseurl_source: declared
  description: The Reference Data API from FreightUtils — 17 operation(s) for reference data.
  name: FreightUtils Reference Data API
  slug: freightutils-com-reference-data-api
artifact_total: 23
common:
- group: other
  href: https://artifacts.apis.io/freightutils-com/capabilities/freightutils-com-capability-edges.yml
  title: FreightUtils Business Capability Map
  type: CapabilityMap
  url: capabilities/freightutils-com-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/freightutils-com/agentic-access/freightutils-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/freightutils-com-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/freightutils-com/plans/freightutils-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/freightutils-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/freightutils-com/rules/freightutils-com-rules.yml
  title: ''
  type: Spectral
  url: rules/freightutils-com-rules.yml
- group: design
  href: https://artifacts.apis.io/freightutils-com/json-ld/freightutils-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/freightutils-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/freightutils-com/vocabulary/freightutils-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/freightutils-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/freightutils-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/freightutils-com/data-model/freightutils-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/freightutils-com-data-model.yml
- group: operate
  href: https://artifacts.apis.io/freightutils-com/changelog/freightutils-com-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/freightutils-com-changelog.yml
- group: auth
  title: ''
  type: Security
  url: https://www.freightutils.com/for-it
- group: operate
  title: ''
  type: Deprecation
  url: https://www.freightutils.com/docs/deprecation
- group: design
  href: https://artifacts.apis.io/freightutils-com/lifecycle/freightutils-com-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/freightutils-com-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/freightutils-com/errors/freightutils-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/freightutils-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/freightutils-com/conformance/freightutils-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/freightutils-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/freightutils-com/llms/freightutils-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/freightutils-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/freightutils-com/mcp/freightutils-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/freightutils-com-mcp.yml
- group: auth
  href: https://artifacts.apis.io/freightutils-com/well-known/freightutils-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/freightutils-com-security.txt
- group: auth
  href: https://artifacts.apis.io/freightutils-com/well-known/freightutils-com-freightutils-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/freightutils-com-freightutils-security.txt
- group: agent
  href: https://artifacts.apis.io/freightutils-com/well-known/freightutils-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/freightutils-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/freightutils-com/hosts/freightutils-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/freightutils-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/freightutils-com/vendors/freightutils-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/freightutils-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.freightutils.com/terms
- group: operate
  title: ''
  type: StatusPage
  url: https://www.freightutils.com/status
- group: operate
  title: ''
  type: Roadmap
  url: https://www.freightutils.com/roadmap
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.freightutils.com/privacy
- group: operate
  title: ''
  type: ChangeLog
  url: https://www.freightutils.com/changelog
- group: auth
  href: https://artifacts.apis.io/freightutils-com/authentication/freightutils-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/freightutils-com-authentication.yml
- group: auth
  href: https://artifacts.apis.io/freightutils-com/security/freightutils-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/freightutils-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/freightutils-com/security/freightutils-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/freightutils-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.freightutils.com/
- group: docs
  title: ''
  type: APIReference
  url: https://www.freightutils.com/api-docs
- group: start
  title: ''
  type: GettingStarted
  url: https://www.freightutils.com/playground
- group: commercial
  title: ''
  type: Pricing
  url: https://www.freightutils.com/pricing
- group: company
  title: ''
  type: Blog
  url: https://www.freightutils.com/guides
- group: operate
  title: ''
  type: Support
  url: https://www.freightutils.com/contact
created: '2026-11-08'
description: FreightUtils provides a neutral freight reference layer for AI agents, offering source‑backed data on dangerous goods, HS codes, locations and freight calculations. Every answer includes its authority, edition, and verification status, delivered via REST, MCP and GPT interfaces. The service aims to simplify logistics data integration for developers and enterprises.
image: https://www.freightutils.com/api/og
json_schemas:
- name: AdrCalculatorRequest
  property_count: 3
  slug: freightutils-com-adr-calculator-request
- name: AdrCalculatorResponse
  property_count: 26
  slug: freightutils-com-adr-calculator-response
- name: AdrConsignmentCheckResult
  property_count: 19
  slug: freightutils-com-adr-consignment-check-result
- name: ConsignmentRequest
  property_count: 1
  slug: freightutils-com-consignment-request
- name: ContainerSpec
  property_count: 31
  slug: freightutils-com-container-spec
- name: EmissionsResponse
  property_count: 15
  slug: freightutils-com-emissions-response
- name: ResolveResponse
  property_count: 13
  slug: freightutils-com-resolve-response
jsonld:
- class_count: 55
  name: Freightutils Com Context
  property_count: 364
  slug: freightutils-com-context
layout: provider
mcp_servers:
- description: Remote MCP server at www.freightutils.com.
  name: FreightUtils MCP Server
  slug: freightutils-com-mcp-yml
modified: '2026-11-08'
name: FreightUtils
nav: Providers
network: true
overview: 'FreightUtils publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 7 APIs, including ADR API, Calculators API, Composite API, and 4 more. Tagged areas include Company, Logistics, Freight, and Data.


  The FreightUtils catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  FreightUtils'' developer surface includes changelog, authentication, API reference, getting-started guide, pricing, engineering blog, support, and 28 more developer resources.'
plans:
- name: FreightUtils Plans Pricing
  plan_count: 3
  slug: freightutils-com-plans-pricing
random_paper: 30
rules:
- authorship: generated
  effective_rule_count: 105
  extends:
  - spectral:oas
  name: FreightUtils API Rules
  rule_count: 64
  severity_counts:
    error: 52
    hint: 0
    info: 1
    warn: 11
  slug: freightutils-com-rules
score:
  band: strong
  composite: 55.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.37
      facet: regulatory
      mean: 15.1
      score: 30.9
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 53.91
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 55.57
  coverage:
    artifact_dirs: 27
    catalog_earned: 69.8
    catalog_earned_first_party: 12.0
    catalog_gap: 45.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 22.0
    contract_quality: 76.3
    developer_ergonomics: 39.0
    discoverability: 76.7
    operational_transparency: 50.0
  previous_composite: 55.6
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 7
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 30.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/freightutils-com/freightutils-com-2026-12-08T210820.png
security:
- kind: authentication
  name: FreightUtils Authentication
  slug: freightutils-com-authentication
  summary_line: apiKey/http · 2 schemes
- kind: domain-security
  name: FreightUtils Domain Security
  slug: freightutils-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: FreightUtils Vulnerability Disclosure
  slug: freightutils-com-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 1
skills:
- name: freightutils-com-reference-data-retrieval
  slug: freightutils-com-reference-data-retrieval
  url: https://artifacts.apis.io/freightutils-com/skills/freightutils-com-reference-data-retrieval.md
slug: freightutils-com
tags:
- Company
- Logistics
- Freight
- Data
website: https://www.freightutils.com/
---
