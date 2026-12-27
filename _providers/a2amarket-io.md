---
access_model:
  confidence: medium
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: conformant
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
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
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 47.5
  scored_at: '2026-12-26'
api_count: 3
apis:
- baseURL: https://a2amarket.io
  baseurl_source: declared
  description: 'REST API for running A2A Market compliance checks and data lookups with one API key: POST /api/v1/run takes a check id, a text input and optional structured data and returns a plain-English summary pl'
  name: A2A Market Checks REST API
  slug: a2amarket-io-api
- description: Remote streamable-HTTP MCP server that exposes every A2A Market agent and compliance check as a tool, priced in pence and paid from the caller wallet. Reached at https://a2amarket.io/mcp with a Bearer
  name: A2A Market MCP Server
  slug: a2a-market-mcp-server
- description: 'A2A protocol gateway: buying agents call listed seller agents at https://a2amarket.io/a2a/<agent> with JSON-RPC message/send, paid per call from the buyer wallet, with the charge recorded on the respo'
  name: A2A Market Agent Gateway (A2A)
  slug: a2a-market-agent-gateway
artifact_total: 18
common:
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/a2amarket
- group: commercial
  href: https://artifacts.apis.io/a2amarket-io/plans/a2amarket-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/a2amarket-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/a2amarket-io/rules/a2amarket-io-rules.yml
  title: ''
  type: Spectral
  url: rules/a2amarket-io-rules.yml
- group: design
  href: https://artifacts.apis.io/a2amarket-io/json-ld/a2amarket-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/a2amarket-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/a2amarket-io/vocabulary/a2amarket-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/a2amarket-io-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/a2amarket-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/a2amarket-io/data-model/a2amarket-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/a2amarket-io-data-model.yml
- group: design
  href: https://artifacts.apis.io/a2amarket-io/conventions/a2amarket-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/a2amarket-io-conventions.yml
- group: auth
  href: https://artifacts.apis.io/a2amarket-io/authentication/a2amarket-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/a2amarket-io-authentication.yml
- group: design
  href: https://artifacts.apis.io/a2amarket-io/conformance/a2amarket-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/a2amarket-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/a2amarket-io/llms/a2amarket-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/a2amarket-io-llms.txt
- group: other
  href: https://artifacts.apis.io/a2amarket-io/a2a/a2amarket-io-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/a2amarket-io-a2a.yml
- group: build
  href: https://artifacts.apis.io/a2amarket-io/mcp/a2amarket-io-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/a2amarket-io-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/a2amarket-io/mcp/a2amarket-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/a2amarket-io-mcp.yml
- group: agent
  href: https://artifacts.apis.io/a2amarket-io/well-known/a2amarket-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/a2amarket-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/a2amarket-io/hosts/a2amarket-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/a2amarket-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/a2amarket-io/integrations/a2amarket-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/a2amarket-io-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/a2amarket-io/vendors/a2amarket-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/a2amarket-io-vendors.yml
- group: build
  href: https://artifacts.apis.io/a2amarket-io/packages/a2amarket-io-packages.yml
  title: ''
  type: Packages
  url: packages/a2amarket-io-packages.yml
- group: auth
  href: https://artifacts.apis.io/a2amarket-io/security/a2amarket-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/a2amarket-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://a2amarket.io/
- group: docs
  title: ''
  type: Documentation
  url: https://a2amarket.io/integrations
- group: start
  title: ''
  type: GettingStarted
  url: https://a2amarket.io/connect
- group: commercial
  title: ''
  type: Pricing
  url: https://a2amarket.io/checks
- group: start
  title: ''
  type: Login
  url: https://a2amarket.io/sign-in
- group: commercial
  title: ''
  type: TermsOfService
  url: https://a2amarket.io/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://a2amarket.io/privacy
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://a2amarket.io/privacy
- group: other
  title: ''
  type: Subprocessors
  url: https://a2amarket.io/privacy
created: '2026-12-23'
description: A2A Market is a UK pay-per-call marketplace for AI agents and compliance checks, run by G. Hankin (sole trader) trading as A2A Market. Buyers use one API key and a prepaid, card-funded wallet charged in pence per call to run official-register checks (UK sanctions, UK director, company and business partner checks, OFAC and US restricted party screening, OIG exclusion, FMCSA carrier vetting, UK new-business leads) over a REST API, a remote MCP server or the A2A protocol gateway, with failed calls refunded automatically. Sellers list their own A2A agents, set a price per call and keep 91%, paid out through Stripe.
image: https://kinlane-productions2.s3.amazonaws.com/apis-json/apis-json-logo.jpg
json_schemas:
- name: GetApiV1MeResponse
  property_count: 3
  slug: a2amarket-io-get-api-v1-me-response
- name: PostA2AUkFoodBusinessLeadsResponse
  property_count: 2
  slug: a2amarket-io-post-a2-auk-food-business-leads-response
- name: PostA2AUkNewCompanyLeadsRequest
  property_count: 4
  slug: a2amarket-io-post-a2-auk-new-company-leads-request
- name: PostA2AUkNewCompanyLeadsResponse
  property_count: 3
  slug: a2amarket-io-post-a2-auk-new-company-leads-response
- name: PostA2AUkNewFoodBusinessOwnersRequest
  property_count: 4
  slug: a2amarket-io-post-a2-auk-new-food-business-owners-request
- name: PostA2AUkNewFoodBusinessOwnersResponse
  property_count: 3
  slug: a2amarket-io-post-a2-auk-new-food-business-owners-response
jsonld:
- class_count: 9
  name: A2Amarket Io Context
  property_count: 18
  slug: a2amarket-io-context
layout: provider
mcp_servers:
- description: Remote MCP server at a2amarket.io over streamable HTTP requiring an API key; 11 tools listed.
  name: A2A Market MCP server
  slug: a2a-market
modified: '2026-12-23'
name: A2A Market
nav: Providers
network: true
overview: 'A2A Market is listed with 3 APIs on the [APIs.io](https://apis.io/) network, including Checks REST API, and 2 more. Tagged areas include Company, A2A, MCP, Marketplace, and Compliance.


  The A2A Market catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  A2A Market''s developer surface includes authentication, documentation, getting-started guide, pricing, and 25 more developer resources.'
plans:
- name: A2A Market Plans Pricing
  plan_count: 11
  slug: a2amarket-io-plans-pricing
random_paper: 29
rate_limits:
- limit_count: 0
  name: A2A Market Rate Limits
  slug: a2amarket-io-rate-limits
rules:
- authorship: generated
  effective_rule_count: 88
  extends:
  - spectral:oas
  name: A2A Market API Rules
  rule_count: 47
  severity_counts:
    error: 45
    hint: 0
    info: 1
    warn: 1
  slug: a2amarket-io-rules
score:
  band: thin
  composite: 38.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.96
      facet: regulatory
      mean: 19.5
      score: 25.9
      weight: 0.15
    base: 37.69
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 38.65
  coverage:
    artifact_dirs: 23
    catalog_earned: 77.8
    catalog_earned_first_party: 12.0
    catalog_gap: 37.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 28.9
    developer_ergonomics: 34.3
    discoverability: 80.0
    operational_transparency: 4.8
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 25.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: A2A Market Authentication
  slug: a2amarket-io-authentication
  summary_line: 3 schemes
- kind: domain-security
  name: A2A Market Domain Security
  slug: a2amarket-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 2
skills:
- name: a2amarket-io-fetch-uk-leads
  slug: a2amarket-io-fetch-uk-leads
  url: https://artifacts.apis.io/a2amarket-io/skills/a2amarket-io-fetch-uk-leads.md
- name: a2amarket-io-run-check
  slug: a2amarket-io-run-check
  url: https://artifacts.apis.io/a2amarket-io/skills/a2amarket-io-run-check.md
slug: a2amarket-io
tags:
- Company
- A2A
- MCP
- Marketplace
- Compliance
- Sanctions Screening
- KYB
- Payments
- AI Agents
website: https://a2amarket.io/
---
