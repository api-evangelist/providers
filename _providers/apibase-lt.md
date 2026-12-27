---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Freemium (free trial) · Self-serve signup
  onboarding: self-serve
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - rate-limits
  - security
  trial: true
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
    mcp_registry_listing: hosted
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: paginated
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
  score: 35.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 2
  human_in_the_loop: 0
  name: apibase.lt Agentic Access
  operation_count: 12
  slug: apibase-lt-agentic-access
  summary_line: 12 operations · 2 acting
api_count: 2
apis:
- description: 'Company details by 9-digit Lithuanian company code from the Registrų centras open data, used by the Įmonės rekvizitai WordPress/WooCommerce plugin: free lookup by code without a key, name search and b'
  name: Įmonės rekvizitai (Lithuanian Company Details) API
  slug: imones-rekvizitai-api
- baseURL: https://apibase.lt/api/pirkimai/v1
  baseurl_source: declared
  description: The Account API from apibase.lt, for account.
  name: apibase.lt Account API
  slug: apibase-lt-account-api
- baseURL: https://apibase.lt/api/vardai/v1
  baseurl_source: declared
  description: The Kreipinys API from apibase.lt, for kreipinys.
  name: apibase.lt Kreipinys API
  slug: apibase-lt-kreipinys-api
- baseURL: https://apibase.lt/api/vardai/v1
  baseurl_source: declared
  description: The Linksniai API from apibase.lt, for linksniai.
  name: apibase.lt Linksniai API
  slug: apibase-lt-linksniai-api
- baseURL: https://apibase.lt/api/vardai/v1
  baseurl_source: declared
  description: The Masinis API from apibase.lt, for masinis.
  name: apibase.lt Masinis API
  slug: apibase-lt-masinis-api
- baseURL: https://apibase.lt/api/vardai/v1
  baseurl_source: declared
  description: The Raktas API from apibase.lt, for raktas.
  name: apibase.lt Raktas API
  slug: apibase-lt-raktas-api
- baseURL: https://apibase.lt/api/pirkimai/v1
  baseurl_source: declared
  description: The Reference API from apibase.lt, for reference.
  name: apibase.lt Reference API
  slug: apibase-lt-reference-api
- baseURL: https://apibase.lt/api/vardai/v1
  baseurl_source: declared
  description: The Status API from apibase.lt, for status.
  name: apibase.lt Status API
  slug: apibase-lt-status-api
- baseURL: https://apibase.lt/api/pirkimai/v1
  baseurl_source: declared
  description: The Tenders API from apibase.lt, for tenders.
  name: apibase.lt Tenders API
  slug: apibase-lt-tenders-api
- baseURL: https://apibase.lt/api/vardai/v1
  baseurl_source: declared
  description: The Tikrinti API from apibase.lt, for tikrinti.
  name: apibase.lt Tikrinti API
  slug: apibase-lt-tikrinti-api
artifact_total: 22
common:
- group: agent
  href: https://artifacts.apis.io/apibase-lt/agentic-access/apibase-lt-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/apibase-lt-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/apibase-lt/rate-limits/apibase-lt-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/apibase-lt-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/apibase-lt/plans/apibase-lt-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/apibase-lt-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/apibase-lt/rules/apibase-lt-rules.yml
  title: ''
  type: Spectral
  url: rules/apibase-lt-rules.yml
- group: design
  href: https://artifacts.apis.io/apibase-lt/json-ld/apibase-lt-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/apibase-lt-context.jsonld
- group: design
  href: https://artifacts.apis.io/apibase-lt/vocabulary/apibase-lt-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/apibase-lt-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/apibase-lt/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/apibase-lt/data-model/apibase-lt-data-model.yml
  title: ''
  type: DataModel
  url: data-model/apibase-lt-data-model.yml
- group: design
  href: https://artifacts.apis.io/apibase-lt/conventions/apibase-lt-conventions.yml
  title: ''
  type: Conventions
  url: conventions/apibase-lt-conventions.yml
- group: design
  href: https://artifacts.apis.io/apibase-lt/errors/apibase-lt-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/apibase-lt-error-codes.yml
- group: design
  href: https://artifacts.apis.io/apibase-lt/errors/apibase-lt-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/apibase-lt-problem-types.yml
- group: design
  href: https://artifacts.apis.io/apibase-lt/conformance/apibase-lt-conformance.yml
  title: ''
  type: Conformance
  url: conformance/apibase-lt-conformance.yml
- group: agent
  href: https://artifacts.apis.io/apibase-lt/llms/apibase-lt-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/apibase-lt-llms.txt
- group: build
  href: https://artifacts.apis.io/apibase-lt/mcp/apibase-lt-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/apibase-lt-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/apibase-lt/mcp/apibase-lt-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/apibase-lt-mcp.yml
- group: other
  href: https://artifacts.apis.io/apibase-lt/hosts/apibase-lt-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/apibase-lt-hosts.yml
- group: build
  href: https://artifacts.apis.io/apibase-lt/integrations/apibase-lt-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/apibase-lt-integration-edges.yml
- group: build
  href: https://artifacts.apis.io/apibase-lt/packages/apibase-lt-packages.yml
  title: ''
  type: SDKs
  url: packages/apibase-lt-packages.yml
- group: build
  href: https://artifacts.apis.io/apibase-lt/packages/apibase-lt-packages.yml
  title: ''
  type: Packages
  url: packages/apibase-lt-packages.yml
- group: auth
  href: https://artifacts.apis.io/apibase-lt/authentication/apibase-lt-authentication.yml
  title: ''
  type: Authentication
  url: authentication/apibase-lt-authentication.yml
- group: auth
  href: https://artifacts.apis.io/apibase-lt/security/apibase-lt-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/apibase-lt-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://apibase.lt/
- group: docs
  title: ''
  type: Documentation
  url: https://apibase.lt/pirkimai/api/
- group: docs
  title: ''
  type: Documentation
  url: https://apibase.lt/vardai/api/
- group: commercial
  title: ''
  type: Pricing
  url: https://apibase.lt/en/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://apibase.lt/imones-rekvizitai/salygos/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://apibase.lt/imones-rekvizitai/privatumas/
- group: start
  title: ''
  type: SignUp
  url: https://apibase.lt/pirkimai/en/
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://apibase.lt/pirkimai/api/
created: '2026-12-24'
description: apibase.lt is a Lithuanian data API service run by MB "Web studija" (Vilnius, company code 306455709) for developers and AI agents. It offers the Lithuania Public Procurement API and MCP server (active Lithuanian public tenders from EU TED and the national CVP IS list, with deadlines, value, CPV codes, buyer and a change feed), the Vardų linksniai API and MCP server (Lithuanian first-name and surname declension and e-mail greeting checks), and the Įmonės rekvizitai company-details API behind a WordPress/WooCommerce plugin. Each starts free; keys are sent as X-Api-Key or Bearer tokens.
json_schemas:
- name: Tender
  property_count: 21
  slug: apibase-lt-tender
jsonld:
- class_count: 2
  name: Apibase Lt Context
  property_count: 23
  slug: apibase-lt-context
layout: provider
mcp_servers:
- description: Remote MCP server at apibase.lt over streamable HTTP requiring an API key; 4 tools listed.
  name: apibase.lt MCP Server
  slug: lt-procurement
- description: Remote MCP server at apibase.lt over streamable HTTP requiring an API key; 3 tools listed.
  name: apibase.lt MCP Server
  slug: apibase-vardai
modified: '2026-12-24'
name: apibase.lt
nav: Providers
network: true
overview: 'apibase.lt publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 10 APIs, including Account API, Kreipinys API, Linksniai API, and 7 more. Tagged areas include Company, Public Procurement, Tenders, Government Data, and Lithuania.


  The apibase.lt catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  apibase.lt''s developer surface includes authentication, documentation, pricing, signup flow, and 25 more developer resources.'
plans:
- name: apibase.lt Plans Pricing
  plan_count: 8
  slug: apibase-lt-plans-pricing
random_paper: 34
rate_limits:
- limit_count: 7
  name: apibase.lt Rate Limits
  slug: apibase-lt-rate-limits
rules:
- authorship: generated
  effective_rule_count: 90
  extends:
  - spectral:oas
  name: apibase.lt API Rules
  rule_count: 49
  severity_counts:
    error: 46
    hint: 0
    info: 1
    warn: 2
  slug: apibase-lt-rules
score:
  band: developing
  composite: 48.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.53
      facet: regulatory
      mean: 13.3
      score: 23.5
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 47.36
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 48.18
  coverage:
    artifact_dirs: 24
    catalog_earned: 78.2
    catalog_earned_first_party: 24.0
    catalog_gap: 36.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 62.2
    developer_ergonomics: 29.7
    discoverability: 71.7
    operational_transparency: 28.6
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 9
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Government & Public Sector
    regime_id: government
    score: 23.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: apibase.lt Authentication
  slug: apibase-lt-authentication
  summary_line: apiKey/http · 2 schemes
- kind: domain-security
  name: apibase.lt Domain Security
  slug: apibase-lt-domain-security
  summary_line: TLSv1.3 · DNSSEC
skill_count: 2
skills:
- name: find-open-tenders
  slug: apibase-lt-find-open-tenders
  url: https://artifacts.apis.io/apibase-lt/skills/apibase-lt-find-open-tenders.md
- name: lithuanian-greeting
  slug: apibase-lt-lithuanian-greeting
  url: https://artifacts.apis.io/apibase-lt/skills/apibase-lt-lithuanian-greeting.md
slug: apibase-lt
tags:
- Company
- Public Procurement
- Tenders
- Government Data
- Lithuania
- Natural Language Processing
- Company Data
- MCP
- Open Data
website: https://apibase.lt/
---
