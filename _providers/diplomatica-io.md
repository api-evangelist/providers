---
access_model:
  confidence: high
  label: Free
  onboarding: unknown
  pricing: free
  public: false
  source:
  - plans
  - authentication
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: open
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 33.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 1
  human_in_the_loop: 0
  name: Diplomatica Factbook Agentic Access
  operation_count: 37
  slug: diplomatica-io-agentic-access
  summary_line: 37 operations · 1 acting
api_count: 1
apis:
- description: Remote Model Context Protocol server (Streamable HTTP, no key or sign-up) that lets AI assistants such as Claude and ChatGPT look up cited country facts from the Diplomatica Factbook.
  name: Diplomatica MCP Server
  slug: mcp-server
- baseURL: https://diplomatica.io
  baseurl_source: declared
  description: Business-day calendars and working-day math, with make-up workdays and official notices
  name: Diplomatica Factbook Business days API
  slug: diplomatica-io-business-days-api
- baseURL: https://diplomatica.io
  baseurl_source: declared
  description: Freshness, changed values and the World Monitor event feed
  name: Diplomatica Factbook Changes API
  slug: diplomatica-io-changes-api
- baseURL: https://diplomatica.io
  baseurl_source: declared
  description: Curated country vs country comparisons
  name: Diplomatica Factbook Comparisons API
  slug: diplomatica-io-comparisons-api
- baseURL: https://diplomatica.io
  baseurl_source: declared
  description: Countries, territories and oceans, with all their current facts
  name: Diplomatica Factbook Countries API
  slug: diplomatica-io-countries-api
- baseURL: https://diplomatica.io
  baseurl_source: declared
  description: The field catalog, one field for every country, and rankings
  name: Diplomatica Factbook Fields API
  slug: diplomatica-io-fields-api
- baseURL: https://diplomatica.io
  baseurl_source: declared
  description: Currencies, central bank reference rates and crypto guides
  name: Diplomatica Factbook Finance API
  slug: diplomatica-io-finance-api
- baseURL: https://diplomatica.io
  baseurl_source: declared
  description: Crop and meat production, use, imports and exports by country (USDA FAS PSD)
  name: Diplomatica Factbook Food and agriculture API
  slug: diplomatica-io-food-and-agriculture-api
- baseURL: https://diplomatica.io
  baseurl_source: declared
  description: Sources and licenses, and dead CIA World Factbook links resolved to working pages
  name: Diplomatica Factbook Reference API
  slug: diplomatica-io-reference-api
- baseURL: https://diplomatica.io
  baseurl_source: declared
  description: Risk snapshot and sanctions programs by country
  name: Diplomatica Factbook Security API
  slug: diplomatica-io-security-api
- baseURL: https://diplomatica.io
  baseurl_source: declared
  description: Airports by country and travel advisories from eight governments
  name: Diplomatica Factbook Travel API
  slug: diplomatica-io-travel-api
artifact_total: 27
common:
- group: agent
  href: https://artifacts.apis.io/diplomatica-io/agentic-access/diplomatica-io-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/diplomatica-io-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/diplomatica-io/rate-limits/diplomatica-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/diplomatica-io-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/diplomatica-io/plans/diplomatica-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/diplomatica-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/diplomatica-io/rules/diplomatica-io-rules.yml
  title: ''
  type: Spectral
  url: rules/diplomatica-io-rules.yml
- group: design
  href: https://artifacts.apis.io/diplomatica-io/json-ld/diplomatica-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/diplomatica-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/diplomatica-io/vocabulary/diplomatica-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/diplomatica-io-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/diplomatica-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/diplomatica-io/data-model/diplomatica-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/diplomatica-io-data-model.yml
- group: design
  href: https://artifacts.apis.io/diplomatica-io/components/diplomatica-io-components.yml
  title: ''
  type: Components
  url: components/diplomatica-io-components.yml
- group: design
  href: https://artifacts.apis.io/diplomatica-io/conventions/diplomatica-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/diplomatica-io-conventions.yml
- group: auth
  href: https://artifacts.apis.io/diplomatica-io/authentication/diplomatica-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/diplomatica-io-authentication.yml
- group: operate
  href: https://artifacts.apis.io/diplomatica-io/lifecycle/diplomatica-io-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/diplomatica-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/diplomatica-io/lifecycle/diplomatica-io-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/diplomatica-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/diplomatica-io/errors/diplomatica-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/diplomatica-io-problem-types.yml
- group: design
  href: https://artifacts.apis.io/diplomatica-io/conformance/diplomatica-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/diplomatica-io-conformance.yml
- group: other
  href: https://artifacts.apis.io/diplomatica-io/overlays/diplomatica-io-mcp-tools-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/diplomatica-io-mcp-tools-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/diplomatica-io/llms/diplomatica-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/diplomatica-io-llms.txt
- group: build
  href: https://artifacts.apis.io/diplomatica-io/mcp/diplomatica-io-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/diplomatica-io-tool-crosswalk.yml
- group: auth
  href: https://artifacts.apis.io/diplomatica-io/well-known/diplomatica-io-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/diplomatica-io-security.txt
- group: agent
  href: https://artifacts.apis.io/diplomatica-io/well-known/diplomatica-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/diplomatica-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/diplomatica-io/hosts/diplomatica-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/diplomatica-io-hosts.yml
- group: other
  href: https://artifacts.apis.io/diplomatica-io/vendors/diplomatica-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/diplomatica-io-vendors.yml
- group: auth
  title: ''
  type: Security
  url: https://diplomatica.io/security/
- group: company
  title: ''
  type: Website
  url: https://diplomatica.io/
- group: docs
  title: ''
  type: Documentation
  url: https://diplomatica.io/country-facts-api-for-ai/
- group: docs
  title: ''
  type: APIReference
  url: https://diplomatica.io/data/
- group: docs
  title: ''
  type: Guides
  url: https://diplomatica.io/guides/
- group: agent
  title: ''
  type: MCPServer
  url: https://diplomatica.io/mcp-server/
- group: agent
  title: ''
  type: LLMsTxt
  url: https://diplomatica.io/llms.txt
- group: operate
  title: ''
  type: Support
  url: https://diplomatica.io/contact/
- group: company
  title: ''
  type: About
  url: https://diplomatica.io/about/
- group: company
  title: ''
  type: Newsroom
  url: https://diplomatica.io/press/
- group: docs
  title: ''
  type: BrandGuide
  url: https://diplomatica.io/brand/
- group: build
  title: ''
  type: GitHubRepository
  url: https://github.com/pdxreader/diplomatica
- group: other
  title: ''
  type: RapidAPI
  url: https://rapidapi.com/jedduffield/api/diplomatica-factbook1
- group: company
  title: ''
  type: Twitter
  url: https://x.com/DiplomaticaIO
- group: commercial
  title: ''
  type: TermsOfService
  url: https://diplomatica.io/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://diplomatica.io/privacy/
- group: auth
  href: https://artifacts.apis.io/diplomatica-io/security/diplomatica-io-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/diplomatica-io-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/diplomatica-io/security/diplomatica-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/diplomatica-io-domain-security.yml
created: '2026-12-24'
description: Diplomatica Factbook (diplomatica.io) presents itself as a successor to the CIA World Factbook. It publishes cited facts on countries, territories and oceans, covering population, GDP, leaders, geography, security, holidays and travel advisories, and every figure carries its source, license, period and a ready-made citation string. The data is also served as a free, keyless JSON API under /v1/ and through a remote Streamable HTTP MCP server for AI assistants. It is run independently by its founder, Jedidiah Duffield, and is not affiliated with the CIA.
image: https://diplomatica.io/og.png
json_schemas:
- name: Fact
  property_count: 15
  slug: diplomatica-io-fact
jsonld:
- class_count: 1
  name: Diplomatica Io Context
  property_count: 15
  slug: diplomatica-io-context
layout: provider
mcp_servers:
- description: ''
  name: Diplomatica Factbook MCP Server
  slug: https-diplomatica-io-mcp-server
- description: Remote MCP server at diplomatica.io; 16 tools listed.
  name: Diplomatica Factbook MCP Server
  slug: diplomatica-factbook
modified: '2026-12-24'
name: Diplomatica Factbook
nav: Providers
network: true
overview: 'Diplomatica Factbook publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 11 APIs, including Business days API, Changes API, Comparisons API, and 8 more. Tagged areas include Company, Country Data, Open Data, Reference Data, and Geography.


  The Diplomatica Factbook catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Diplomatica Factbook''s developer surface includes authentication, documentation, API reference, support, and 36 more developer resources.'
plans:
- name: Diplomatica Factbook Plans Pricing
  plan_count: 1
  slug: diplomatica-io-plans-pricing
random_paper: 20
rate_limits:
- limit_count: 1
  name: Diplomatica Factbook Rate Limits
  slug: diplomatica-io-rate-limits
rules:
- authorship: generated
  effective_rule_count: 93
  extends:
  - spectral:oas
  name: Diplomatica Factbook API Rules
  rule_count: 52
  severity_counts:
    error: 48
    hint: 0
    info: 1
    warn: 3
  slug: diplomatica-io-rules
score:
  band: developing
  composite: 50.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.64
      facet: regulatory
      mean: 13.3
      score: 30.9
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 48.14
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 50.08
  coverage:
    artifact_dirs: 29
    catalog_earned: 72.2
    catalog_earned_first_party: 16.0
    catalog_gap: 42.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 34.0
    contract_governance: 35.6
    contract_quality: 65.1
    developer_ergonomics: 34.3
    discoverability: 86.7
    operational_transparency: 40.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 10
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Government & Public Sector
    regime_id: government
    score: 30.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Diplomatica Factbook Authentication
  slug: diplomatica-io-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Diplomatica Factbook Domain Security
  slug: diplomatica-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Diplomatica Factbook Vulnerability Disclosure
  slug: diplomatica-io-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 5
skills:
- name: business-day-math
  slug: diplomatica-io-business-day-math
  url: https://artifacts.apis.io/diplomatica-io/skills/diplomatica-io-business-day-math.md
- name: check-travel-advisories
  slug: diplomatica-io-check-travel-advisories
  url: https://artifacts.apis.io/diplomatica-io/skills/diplomatica-io-check-travel-advisories.md
- name: fix-cia-factbook-link
  slug: diplomatica-io-fix-cia-factbook-link
  url: https://artifacts.apis.io/diplomatica-io/skills/diplomatica-io-fix-cia-factbook-link.md
- name: look-up-country-facts
  slug: diplomatica-io-look-up-country-facts
  url: https://artifacts.apis.io/diplomatica-io/skills/diplomatica-io-look-up-country-facts.md
- name: rank-countries-by-field
  slug: diplomatica-io-rank-countries-by-field
  url: https://artifacts.apis.io/diplomatica-io/skills/diplomatica-io-rank-countries-by-field.md
slug: diplomatica-io
tags:
- Company
- Country Data
- Open Data
- Reference Data
- Geography
- Demographics
- MCP
- JSON:API
- AI Agents
website: https://diplomatica.io/
---
