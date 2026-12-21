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
    agent_card: flavored
    agent_skills: partial
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: false
    cli: na
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: na
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: false
    idempotency: na
    markdown_negotiation: true
    mcp_registry_listing: hosted
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    protected_resource_metadata: false
    rate_limit_signal: false
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 42.6
  scored_at: '2026-12-20'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Linker Technology Agentic Access
  operation_count: 5
  slug: de-linker-com-agentic-access
  summary_line: 5 operations
api_count: 1
apis:
- description: Keyless JSON feed providing specifications and compatibility data for solar inverter and battery storage models.
  name: Engineering Feed
  slug: engineering-feed
- baseURL: https://eu-bess-grid-mcp.srchesterjohn.workers.dev
  baseurl_source: declared
  description: Commercial 30 kW - 5 MWh OEM equipment specifications and PDF citations
  name: EU C&I BESS Grid Compliance API - Commercial OEM Catalog
  slug: de-linker-com-commercial-catalog-api
- baseURL: https://eu-bess-grid-mcp.srchesterjohn.workers.dev
  baseurl_source: declared
  description: Two-way OEM inverter-battery compatibility and mandatory meter/STS requirements
  name: EU C&I BESS Grid Compliance API - Inverter-Battery Compatibility
  slug: de-linker-com-compatibility-api
- baseURL: https://eu-bess-grid-mcp.srchesterjohn.workers.dev
  baseurl_source: declared
  description: EU CN 2026 tariff codes and ADR dangerous-goods transport classifications
  name: EU C&I BESS Grid Compliance API - CN 2026 Customs & ADR
  slug: de-linker-com-customs-adr-api
- baseURL: https://eu-bess-grid-mcp.srchesterjohn.workers.dev
  baseurl_source: declared
  description: European DACH & Denmark C&I BESS grid-connection rules and German VDE thresholds
  name: EU C&I BESS Grid Compliance API - Grid Connection Standards
  slug: de-linker-com-grid-compliance-api
- baseURL: https://eu-bess-grid-mcp.srchesterjohn.workers.dev
  baseurl_source: declared
  description: Health and capability status endpoints
  name: EU C&I BESS Grid Compliance API - Health
  slug: de-linker-com-system-api
artifact_total: 18
common:
- group: agent
  href: https://artifacts.apis.io/de-linker-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Linker-Technology-GmbH
- group: operate
  title: ''
  type: Contact
  url: https://de-linker.com/contact/
- group: start
  title: ''
  type: GettingStarted
  url: https://de-linker.com/eu-grid-compliance/
- group: other
  title: ''
  type: AgentCard
  url: https://de-linker.com/.well-known/agent-card.json
- group: agent
  title: ''
  type: MCPServer
  url: https://de-linker.com/.well-known/mcp/server-card.json
- group: agent
  href: https://artifacts.apis.io/de-linker-com/agentic-access/de-linker-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/de-linker-com-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/de-linker-com/rules/de-linker-com-rules.yml
  title: ''
  type: Spectral
  url: rules/de-linker-com-rules.yml
- group: design
  href: https://artifacts.apis.io/de-linker-com/json-ld/de-linker-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/de-linker-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/de-linker-com/vocabulary/de-linker-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/de-linker-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/de-linker-com/data-model/de-linker-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/de-linker-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/de-linker-com/errors/de-linker-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/de-linker-com-problem-types.yml
- group: start
  title: ''
  type: GettingStarted
  url: https://de-linker.com/solar-panels-without-battery/
- group: auth
  href: https://artifacts.apis.io/de-linker-com/security/de-linker-com-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/de-linker-com-vulnerability-disclosure.yml
- group: design
  href: https://artifacts.apis.io/de-linker-com/conformance/de-linker-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/de-linker-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/de-linker-com/llms/de-linker-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/de-linker-com-llms.txt
- group: other
  href: https://artifacts.apis.io/de-linker-com/a2a/de-linker-com-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/de-linker-com-a2a.yml
- group: auth
  href: https://artifacts.apis.io/de-linker-com/well-known/de-linker-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/de-linker-com-security.txt
- group: agent
  href: https://artifacts.apis.io/de-linker-com/well-known/de-linker-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/de-linker-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/de-linker-com/hosts/de-linker-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/de-linker-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/de-linker-com/vendors/de-linker-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/de-linker-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://de-linker.com/terms-of-sale/
- group: start
  title: ''
  type: SignUp
  url: https://de-linker.com/my-account/register/
- group: auth
  href: https://artifacts.apis.io/de-linker-com/security/de-linker-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/de-linker-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/de-linker-com/security/de-linker-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/de-linker-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://de-linker.com
- group: agent
  href: https://artifacts.apis.io/de-linker-com/mcp/de-linker-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/de-linker-com-mcp.yml
- group: start
  title: ''
  type: MCPRegistry
  url: https://registry.modelcontextprotocol.io/v0/servers?search=eu-bess-grid-mcp
- group: docs
  title: ''
  type: Documentation
  url: https://de-linker.com/llms.txt
- group: docs
  title: ''
  type: APIReference
  url: https://de-linker.com/wp-json/linker/v1/engineering-feed
- group: company
  title: ''
  type: Blog
  url: https://de-linker.com/blog/
- group: operate
  title: ''
  type: Support
  url: https://de-linker.com/services-support/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://de-linker.com/privacy-policy/
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://de-linker.com/.well-known/agent-skills/index.json
created: '2026-11-30'
description: Linker Technology GmbH (Barleben, Germany; de-linker.com) supplies European commercial and industrial (C&I) battery energy storage, solar inverters and related equipment from brands such as GoodWe, Pylontech, SAJ and Chint. It publishes two keyless, read-only engineering APIs. The EU C&I BESS Grid Compliance API (OpenAPI 3.0.3, with a Streamable HTTP MCP server) covers 30 kW to 5 MWh systems -- VDE-AR-N 4105/4110 grid-connection thresholds and Germany, Austria, Switzerland and Denmark rules, EU CN 2026 customs codes and ADR transport classification, C&I OEM datasheet specs, and inverter-battery compatibility. The Engineering Feed is a JSON feed of inverter and battery model specifications and compatibility references.
image: https://de-linker.com/wp-content/plugins/linker-commerce/assets/social/cards/hubs/default-en.jpg
json_schemas:
- name: CommercialProductsResponse
  property_count: 8
  slug: de-linker-com-commercial-products-response
- name: CompatibilityResponse
  property_count: 8
  slug: de-linker-com-compatibility-response
- name: CustomsAdrResponse
  property_count: 5
  slug: de-linker-com-customs-adr-response
- name: GridStandardsResponse
  property_count: 7
  slug: de-linker-com-grid-standards-response
- name: HealthResponse
  property_count: 8
  slug: de-linker-com-health-response
jsonld:
- class_count: 12
  name: De Linker Com Context
  property_count: 69
  slug: de-linker-com-context
layout: provider
mcp_servers:
- description: ''
  name: Linker Technology MCP Server
  slug: server-card-json
- description: Remote MCP server at eu-bess-grid-mcp.srchesterjohn.workers.dev; 4 tools listed.
  name: EU C&I BESS Grid Compliance & Datasheet Reference MCP server
  slug: eu-c-i-bess-grid-compliance-datasheet-reference-mcp-server
modified: '2026-12-06'
name: Linker Technology
nav: Providers
network: true
overview: 'Linker Technology publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 6 APIs, including EU C&I BESS Grid Compliance API - Commercial OEM Catalog, EU C&I BESS Grid Compliance API - Inverter-Battery Compatibility, EU C&I BESS Grid Compliance API - CN 2026 Customs & ADR, and 3 more. Tagged areas include Energy, Solar, Storage, Inverters, and Batteries.


  The Linker Technology catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Linker Technology''s developer surface includes getting-started guide, signup flow, documentation, API reference, engineering blog, support, and 28 more developer resources.'
random_paper: 15
rules:
- authorship: generated
  effective_rule_count: 100
  extends:
  - spectral:oas
  name: Linker Technology API Rules
  rule_count: 59
  severity_counts:
    error: 57
    hint: 0
    info: 1
    warn: 1
  slug: de-linker-com-rules
score:
  band: developing
  composite: 47.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.1
      facet: regulatory
      mean: 13.2
      score: 20.5
      weight: 0.15
    base: 46.31
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 47.4
  coverage:
    artifact_dirs: 24
    catalog_earned: 59.2
    catalog_earned_first_party: 0.0
    catalog_gap: 55.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 1.6
  facets:
    access_clarity: 27.7
    contract_governance: 35.6
    contract_quality: 68.9
    developer_ergonomics: 41.2
    discoverability: 91.7
    operational_transparency: 14.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 45.8
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 5
    mcp: first-party
    skills: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 20.5
  schema_version: 0.42.1
  scored_at: '2026-12-20'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
security:
- kind: domain-security
  name: Linker Technology Domain Security
  slug: de-linker-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Linker Technology Vulnerability Disclosure
  slug: de-linker-com-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: de-linker-com
tags:
- Energy
- Solar
- Storage
- Inverters
- Batteries
- Battery Energy Storage
- Grid Compliance
- Regulatory
- MCP
website: https://de-linker.com
---
