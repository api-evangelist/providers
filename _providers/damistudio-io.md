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
    error_semantics: documented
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
  score: 31.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 3
  human_in_the_loop: 0
  name: Dami's Studio Agentic Access
  operation_count: 3
  slug: damistudio-io-agentic-access
  summary_line: 3 operations · 3 acting
api_count: 2
apis:
- baseURL: https://api.apify.com/v2
  baseurl_source: declared
  description: The Run Actor API from Dami's Studio, for run actor.
  name: Dami's Studio Run Actor API
  slug: damistudio-io-run-actor-api
artifact_total: 13
common:
- group: agent
  href: https://artifacts.apis.io/damistudio-io/mcp/damistudio-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/damistudio-io-mcp.yml
- group: agent
  href: https://artifacts.apis.io/damistudio-io/agentic-access/damistudio-io-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/damistudio-io-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/damistudio-io/plans/damistudio-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/damistudio-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/damistudio-io/rules/damistudio-io-rules.yml
  title: ''
  type: Spectral
  url: rules/damistudio-io-rules.yml
- group: design
  href: https://artifacts.apis.io/damistudio-io/json-ld/damistudio-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/damistudio-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/damistudio-io/vocabulary/damistudio-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/damistudio-io-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/damistudio-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/damistudio-io/data-model/damistudio-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/damistudio-io-data-model.yml
- group: operate
  href: https://artifacts.apis.io/damistudio-io/changelog/damistudio-io-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/damistudio-io-changelog.yml
- group: design
  href: https://artifacts.apis.io/damistudio-io/conventions/damistudio-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/damistudio-io-conventions.yml
- group: auth
  href: https://artifacts.apis.io/damistudio-io/authentication/damistudio-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/damistudio-io-authentication.yml
- group: design
  href: https://artifacts.apis.io/damistudio-io/errors/damistudio-io-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/damistudio-io-error-codes.yml
- group: design
  href: https://artifacts.apis.io/damistudio-io/conformance/damistudio-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/damistudio-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/damistudio-io/llms/damistudio-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/damistudio-io-llms.txt
- group: build
  href: https://artifacts.apis.io/damistudio-io/mcp/damistudio-io-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/damistudio-io-tool-crosswalk.yml
- group: other
  href: https://artifacts.apis.io/damistudio-io/hosts/damistudio-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/damistudio-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/damistudio-io/integrations/damistudio-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/damistudio-io-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/damistudio-io/vendors/damistudio-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/damistudio-io-vendors.yml
- group: auth
  href: https://artifacts.apis.io/damistudio-io/security/damistudio-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/damistudio-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://damistudio.io/
- group: docs
  title: ''
  type: Documentation
  url: https://damistudio.io/tools/
- group: start
  title: ''
  type: GettingStarted
  url: https://damistudio.io/ai/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://damistudio.io/en/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://damistudio.io/en/privacy/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://apify.com/dami_studio
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://damistudio.io/en/privacy/
created: '2026-12-24'
description: 'Dami''s Studio builds ready-to-run data tools that run on Apify as Actors under the dami_studio account: scrapers for research papers, public records, news, finance, e-commerce prices and websites, plus AI video and voice tools. Its Research MCP Server is a remote Streamable HTTP MCP server, listed in the official MCP registry as io.damistudio/research-mcp-server, that gives Claude, ChatGPT, Cursor or n8n live research tools such as arXiv, OpenAlex, Crossref, GitHub, Hacker News, Wikipedia, news, web search, page reading and SEC filings, authenticated with the caller''s Apify token and billed per scraper run.'
image: https://damistudio.io/assets/og.png
json_schemas:
- name: inputSchema
  property_count: 1
  slug: damistudio-io-input-schema
- name: runsResponseSchema
  property_count: 1
  slug: damistudio-io-runs-response-schema
jsonld:
- class_count: 2
  name: Damistudio Io Context
  property_count: 2
  slug: damistudio-io-context
layout: provider
mcp_servers:
- description: Remote MCP server at dami-studio--research-mcp-server.apify.actor over streamable HTTP requiring an API key; 23 tools listed.
  name: Research MCP Server
  slug: research-mcp-server
modified: '2026-12-24'
name: Dami's Studio
nav: Providers
network: true
overview: 'Dami''s Studio publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 1 API: Run Actor API. Tagged areas include Company, MCP, Research, Web Scraping, and Apify.


  The Dami''s Studio catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Dami''s Studio''s developer surface includes changelog, authentication, documentation, getting-started guide, and 22 more developer resources.'
plans:
- name: Dami's Studio Plans Pricing
  plan_count: 4
  slug: damistudio-io-plans-pricing
random_paper: 16
rate_limits:
- limit_count: 0
  name: Dami's Studio Rate Limits
  slug: damistudio-io-rate-limits
rules:
- authorship: generated
  effective_rule_count: 76
  extends:
  - spectral:oas
  name: Dami's Studio API Rules
  rule_count: 35
  severity_counts:
    error: 33
    hint: 0
    info: 1
    warn: 1
  slug: damistudio-io-rules
score:
  band: developing
  composite: 43.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.36
      facet: regulatory
      mean: 13.3
      score: 22.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 43.25
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 43.91
  coverage:
    artifact_dirs: 24
    catalog_earned: 68.8
    catalog_earned_first_party: 12.0
    catalog_gap: 46.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 42.6
    contract_governance: 22.0
    contract_quality: 51.9
    developer_ergonomics: 48.8
    discoverability: 75.0
    operational_transparency: 14.3
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 1
    mcp: first-party
    skills: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Government & Public Sector
    regime_id: government
    score: 22.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Dami's Studio Authentication
  slug: damistudio-io-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Dami's Studio Domain Security
  slug: damistudio-io-domain-security
  summary_line: TLSv1.3 · DMARC
skill_count: 2
skills:
- name: apify-open-data-research
  slug: damistudio-io-apify-open-data-research
  url: https://artifacts.apis.io/damistudio-io/skills/damistudio-io-apify-open-data-research.md
- name: apify-us-public-records
  slug: damistudio-io-apify-us-public-records
  url: https://artifacts.apis.io/damistudio-io/skills/damistudio-io-apify-us-public-records.md
slug: damistudio-io
tags:
- Company
- MCP
- Research
- Web Scraping
- Apify
- Open Data
- Public Records
- AI Agents
website: https://damistudio.io/
---
