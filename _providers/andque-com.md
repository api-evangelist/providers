---
access_model:
  confidence: high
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
  - rate-limits
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: conformant
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: self
    auth_clarity: bearer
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
    mcp_registry_listing: hosted
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: false
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: paginated
    per_operation_cost_declared: full
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 41.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 19
  human_in_the_loop: 0
  name: andq Agentic Access
  operation_count: 44
  slug: andque-com-agentic-access
  summary_line: 44 operations · 19 acting
api_count: 2
apis:
- description: Streamable HTTP JSON-RPC MCP server for STRATA. A free first floor (list_data_streams, probe_stream_inventory) needs no key; the query_* tools over corporate registry, securities filings, regulatory r
  name: STRATA Remote MCP Server
  slug: strata-mcp
- description: Remote MCP server for BODY exposing ingredient X-Ray, NIH DSLD search, Japanese OTC generic-equivalent lookup, CAA supplement OEM plant tracing and ingredient demand forecast tools.
  name: BODY MCP Server
  slug: body-mcp
- description: Read-only, unauthenticated MCP server publishing the official andq company profile, live product list, executive brief and contact routes.
  name: andq Official Company MCP Server
  slug: official-mcp
- description: Public read-only JSON API over the ANSWERS observatory, which sends the same fixed questions to Google, OpenAI and Anthropic official APIs every morning and archives verbatim answers, refusals and ret
  name: ANSWERS Read-Only JSON API
  slug: answers-api
- description: 'Public JSON-RPC MCP server for PARRY, the prepaid contact-reception gate: register a company inquiry desk, verify the installation, read desk status and generate integration snippets. PARRY also check'
  name: PARRY Public MCP Server
  slug: parry-mcp
- baseURL: https://body.andque.com
  baseurl_source: declared
  description: The Ask API from andq, for ask.
  name: andq Ask API
  slug: andque-com-ask-api
- baseURL: https://body.andque.com
  baseurl_source: declared
  description: The Gate API from andq, for gate.
  name: andq Gate API
  slug: andque-com-gate-api
- baseURL: https://body.andque.com
  baseurl_source: declared
  description: The Ingredients API from andq, for ingredients.
  name: andq Ingredients API
  slug: andque-com-ingredients-api
- baseURL: https://body.andque.com
  baseurl_source: declared
  description: The Mcp API from andq, for mcp.
  name: andq MCP API
  slug: andque-com-mcp-api
- baseURL: https://body.andque.com
  baseurl_source: declared
  description: The Weather API from andq, for weather.
  name: andq Weather API
  slug: andque-com-weather-api
- baseURL: https://body.andque.com
  baseurl_source: declared
  description: The .well Known API from andq, for .well known.
  name: andq .well Known API
  slug: andque-com-well-known-api
- baseURL: https://strata.andque.com
  baseurl_source: declared
  description: The x402 Paid B2A Streams API from andq, for x402 paid b2a streams.
  name: andq x402 Paid B2A Streams API
  slug: andque-com-x402-paid-b2a-streams-api
artifact_total: 21
common:
- group: agent
  href: https://artifacts.apis.io/andque-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/andque-com/agentic-access/andque-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/andque-com-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/andque-com/rate-limits/andque-com-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/andque-com-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/andque-com/plans/andque-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/andque-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/andque-com/rules/andque-com-rules.yml
  title: ''
  type: Spectral
  url: rules/andque-com-rules.yml
- group: design
  href: https://artifacts.apis.io/andque-com/vocabulary/andque-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/andque-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/andque-com/conventions/andque-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/andque-com-conventions.yml
- group: auth
  href: https://artifacts.apis.io/andque-com/authentication/andque-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/andque-com-authentication.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://strata.andque.com/support
- group: design
  href: https://artifacts.apis.io/andque-com/lifecycle/andque-com-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/andque-com-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/andque-com/errors/andque-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/andque-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/andque-com/conformance/andque-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/andque-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/andque-com/llms/andque-com-strata-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/andque-com-strata-llms.txt
- group: agent
  href: https://artifacts.apis.io/andque-com/llms/andque-com-sec-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/andque-com-sec-llms.txt
- group: agent
  href: https://artifacts.apis.io/andque-com/llms/andque-com-parry-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/andque-com-parry-llms.txt
- group: agent
  href: https://artifacts.apis.io/andque-com/llms/andque-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/andque-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/andque-com/llms/andque-com-body-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/andque-com-body-llms.txt
- group: agent
  href: https://artifacts.apis.io/andque-com/llms/andque-com-answers-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/andque-com-answers-llms.txt
- group: other
  href: https://artifacts.apis.io/andque-com/a2a/andque-com-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/andque-com-a2a.yml
- group: build
  href: https://artifacts.apis.io/andque-com/mcp/andque-com-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/andque-com-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/andque-com/mcp/andque-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/andque-com-mcp.yml
- group: agent
  href: https://artifacts.apis.io/andque-com/well-known/andque-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/andque-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/andque-com/hosts/andque-com-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/andque-com-hosts.yml
- group: build
  href: https://artifacts.apis.io/andque-com/integrations/andque-com-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/andque-com-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/andque-com/vendors/andque-com-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/andque-com-vendors.yml
- group: build
  href: https://artifacts.apis.io/andque-com/packages/andque-com-packages.yml
  title: ''
  type: SDKs
  url: packages/andque-com-packages.yml
- group: build
  href: https://artifacts.apis.io/andque-com/packages/andque-com-packages.yml
  title: ''
  type: Packages
  url: packages/andque-com-packages.yml
- group: auth
  href: https://artifacts.apis.io/andque-com/security/andque-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/andque-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://andque.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://andque.com/en/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://andque.com/en/privacy
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/andquemori
- group: commercial
  title: ''
  type: Pricing
  url: https://strata.andque.com/keys
- group: operate
  title: ''
  type: Support
  url: https://strata.andque.com/support
- group: operate
  title: ''
  type: Contact
  url: https://andque.com/ja/contact
- group: docs
  title: ''
  type: Documentation
  url: https://strata.andque.com/llms.txt
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://andque.com/en/privacy
created: '2026-12-24'
description: andq (株式会社andq / andQ Inc., Corporate Number 6010001269339) is a small Tokyo (Akihabara) studio building tools for humans in the age of AI. Its flagship developer surface is STRATA (DataForAgent), a zero-PII B2A data gate that joins Japanese corporate registry (JCN KYB, NTA qualified invoices, EDINET filings) and MHLW/METI/CAA regulatory datasets by corporate number, CAS number and municipality code, served as a Remote MCP server and an HTTP 402 (x402) micro-billed REST API with free inventory probes, API-key plans and Apify Store actors. It also runs BODY, a primary-source supplement and OTC ingredient X-Ray API and MCP server, ANSWERS, a read-only JSON archive of daily AI model answers, PARRY, a prepaid contact-reception gate with a public MCP server, and an official company-profile MCP server at mcp.andque.com.
image: https://strata.andque.com/og.jpg
layout: provider
mcp_servers:
- description: Remote MCP server at strata.andque.com requiring an API key; 18 tools listed.
  name: andq MCP Server
  slug: andque-strata-b2a-mcp
modified: '2026-12-24'
name: andq
nav: Providers
network: true
overview: 'andq publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 12 APIs, including Ask API, Gate API, Ingredients API, and 9 more. Tagged areas include Company, Japan, Corporate Registry, KYB, and Regulatory Data.


  The andq catalog on APIs.io includes 1 Spectral governance ruleset.


  andq''s developer surface includes authentication, pricing, support, documentation, and 33 more developer resources.'
plans:
- name: andq Plans Pricing
  plan_count: 6
  slug: andque-com-plans-pricing
random_paper: 2
rate_limits:
- limit_count: 2
  name: andq Rate Limits
  slug: andque-com-rate-limits
rules:
- authorship: generated
  effective_rule_count: 80
  extends:
  - spectral:oas
  name: andq API Rules
  rule_count: 39
  severity_counts:
    error: 32
    hint: 0
    info: 1
    warn: 6
  slug: andque-com-rules
score:
  band: developing
  composite: 46.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.17
      facet: regulatory
      mean: 12.1
      score: 19.9
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 45.52
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 45.99
  coverage:
    artifact_dirs: 23
    catalog_earned: 62.8
    catalog_earned_first_party: 20.0
    catalog_gap: 52.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 51.1
    contract_governance: 22.0
    contract_quality: 53.4
    developer_ergonomics: 34.3
    discoverability: 75.0
    operational_transparency: 38.1
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 85.7
      total: 7
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 19.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: andq Authentication
  slug: andque-com-authentication
  summary_line: 4 schemes
- kind: domain-security
  name: andq Domain Security
  slug: andque-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 2
skills:
- name: andque-com-japan-company-kyb-check
  slug: andque-com-japan-company-kyb-check
  url: https://artifacts.apis.io/andque-com/skills/andque-com-japan-company-kyb-check.md
- name: andque-com-supplement-ingredient-xray
  slug: andque-com-supplement-ingredient-xray
  url: https://artifacts.apis.io/andque-com/skills/andque-com-supplement-ingredient-xray.md
slug: andque-com
tags:
- Company
- Japan
- Corporate Registry
- KYB
- Regulatory Data
- MCP
- x402
- Agentic Commerce
- Health
- Supplements
- Open Data
- AI Agents
website: https://andque.com/
---
