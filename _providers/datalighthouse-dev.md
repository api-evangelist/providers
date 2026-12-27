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
  dimensions:
    agent_card: near-conformant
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
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: false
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
  score: 37.4
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 1
  human_in_the_loop: 0
  name: Data Lighthouse Agentic Access
  operation_count: 2
  slug: datalighthouse-dev-agentic-access
  summary_line: 2 operations · 1 acting
api_count: 1
apis:
- description: Remote Streamable HTTP MCP server, no auth, that returns the published one-time license price and inclusions, seeded sample dashboard metrics with a demo UI view, and canned demo-dashboard answers. Li
  name: Data Lighthouse Product MCP Server
  slug: product-mcp
- description: Remote Streamable HTTP MCP server, no auth, that searches the published guides, alternatives, comparisons and glossary and returns any published page as markdown. Listed in the official MCP Registry a
  name: Data Lighthouse Docs MCP Server
  slug: docs-mcp
- baseURL: https://datalighthouse.dev
  baseurl_source: declared
  description: The Ask API from Data Lighthouse, for ask.
  name: Data Lighthouse Ask API
  slug: datalighthouse-dev-ask-api
artifact_total: 14
common:
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://datalighthouse.dev/blog/privacy-first-analytics-what-it-means
- group: agent
  href: https://artifacts.apis.io/datalighthouse-dev/agentic-access/datalighthouse-dev-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/datalighthouse-dev-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/datalighthouse-dev/plans/datalighthouse-dev-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/datalighthouse-dev-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/datalighthouse-dev/rules/datalighthouse-dev-rules.yml
  title: ''
  type: Spectral
  url: rules/datalighthouse-dev-rules.yml
- group: design
  href: https://artifacts.apis.io/datalighthouse-dev/json-ld/datalighthouse-dev-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/datalighthouse-dev-context.jsonld
- group: design
  href: https://artifacts.apis.io/datalighthouse-dev/vocabulary/datalighthouse-dev-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/datalighthouse-dev-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/datalighthouse-dev/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/datalighthouse-dev/data-model/datalighthouse-dev-data-model.yml
  title: ''
  type: DataModel
  url: data-model/datalighthouse-dev-data-model.yml
- group: design
  href: https://artifacts.apis.io/datalighthouse-dev/conventions/datalighthouse-dev-conventions.yml
  title: ''
  type: Conventions
  url: conventions/datalighthouse-dev-conventions.yml
- group: auth
  href: https://artifacts.apis.io/datalighthouse-dev/authentication/datalighthouse-dev-authentication.yml
  title: ''
  type: Authentication
  url: authentication/datalighthouse-dev-authentication.yml
- group: design
  href: https://artifacts.apis.io/datalighthouse-dev/errors/datalighthouse-dev-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/datalighthouse-dev-problem-types.yml
- group: design
  href: https://artifacts.apis.io/datalighthouse-dev/conformance/datalighthouse-dev-conformance.yml
  title: ''
  type: Conformance
  url: conformance/datalighthouse-dev-conformance.yml
- group: agent
  href: https://artifacts.apis.io/datalighthouse-dev/llms/datalighthouse-dev-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/datalighthouse-dev-llms.txt
- group: other
  href: https://artifacts.apis.io/datalighthouse-dev/a2a/datalighthouse-dev-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/datalighthouse-dev-a2a.yml
- group: build
  href: https://artifacts.apis.io/datalighthouse-dev/mcp/datalighthouse-dev-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/datalighthouse-dev-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/datalighthouse-dev/well-known/datalighthouse-dev-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/datalighthouse-dev-well-known.yml
- group: other
  href: https://artifacts.apis.io/datalighthouse-dev/hosts/datalighthouse-dev-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/datalighthouse-dev-hosts.yml
- group: build
  href: https://artifacts.apis.io/datalighthouse-dev/integrations/datalighthouse-dev-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/datalighthouse-dev-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/datalighthouse-dev/vendors/datalighthouse-dev-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/datalighthouse-dev-vendors.yml
- group: auth
  href: https://artifacts.apis.io/datalighthouse-dev/security/datalighthouse-dev-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/datalighthouse-dev-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://datalighthouse.dev/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://datalighthouse.dev/developers
- group: docs
  title: ''
  type: Documentation
  url: https://datalighthouse.dev/developers
- group: docs
  title: ''
  type: APIReference
  url: https://datalighthouse.dev/openapi.json
- group: start
  title: ''
  type: GettingStarted
  url: https://datalighthouse.dev/quickstart
- group: operate
  title: ''
  type: Support
  url: https://datalighthouse.dev/contact
- group: company
  title: ''
  type: Blog
  url: https://datalighthouse.dev/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/vadi25
- group: build
  title: ''
  type: SourceCode
  url: https://github.com/vadi25/data-lighthouse-agent
- group: commercial
  title: ''
  type: Pricing
  url: https://datalighthouse.dev/pricing
created: '2026-12-24'
description: 'Data Lighthouse sells a self-hosted Next.js and TypeScript analytics and SaaS metrics dashboard template (Stripe revenue, MRR, real-time visitor analytics, Supabase) as a one-time license, and publishes a research library of guides, alternatives and comparisons. Its public agent surface is read-only and keyless: an NLWeb /ask search endpoint described by OpenAPI, a product MCP server for pricing and sample demo metrics, a docs MCP server for searching and reading published pages, an A2A agent card, an RFC 9727 API catalog and llms.txt.'
image: https://datalighthouse.dev/images/dashboard-preview.png
json_schemas:
- name: AskRequest
  property_count: 2
  slug: datalighthouse-dev-ask-request
- name: AskResponse
  property_count: 3
  slug: datalighthouse-dev-ask-response
jsonld:
- class_count: 2
  name: Datalighthouse Dev Context
  property_count: 5
  slug: datalighthouse-dev-context
layout: provider
mcp_servers:
- description: Remote MCP server at datalighthouse.dev; 5 tools listed.
  name: Data Lighthouse MCP Server
  slug: datalighthouse-dev-mcp-yml
modified: '2026-12-24'
name: Data Lighthouse
nav: Providers
network: true
overview: 'Data Lighthouse publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 3 APIs, including Ask API, and 2 more. Tagged areas include Company, Analytics, SaaS Metrics, Dashboards, and Next.js.


  The Data Lighthouse catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Data Lighthouse''s developer surface includes authentication, documentation, API reference, getting-started guide, support, engineering blog, pricing, and 23 more developer resources.'
plans:
- name: Data Lighthouse Plans Pricing
  plan_count: 1
  slug: datalighthouse-dev-plans-pricing
random_paper: 18
rate_limits:
- limit_count: 0
  name: Data Lighthouse Rate Limits
  slug: datalighthouse-dev-rate-limits
rules:
- authorship: generated
  effective_rule_count: 81
  extends:
  - spectral:oas
  name: Data Lighthouse API Rules
  rule_count: 40
  severity_counts:
    error: 38
    hint: 0
    info: 1
    warn: 1
  slug: datalighthouse-dev-rules
score:
  band: developing
  composite: 47.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.15
      facet: regulatory
      mean: 15.1
      score: 16.1
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 48.39
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 47.84
  coverage:
    artifact_dirs: 25
    catalog_earned: 64.8
    catalog_earned_first_party: 8.0
    catalog_gap: 50.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 34.0
    contract_governance: 35.6
    contract_quality: 66.7
    developer_ergonomics: 57.6
    discoverability: 85.0
    operational_transparency: 4.8
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 1
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 16.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Data Lighthouse Authentication
  slug: datalighthouse-dev-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Data Lighthouse Domain Security
  slug: datalighthouse-dev-domain-security
  summary_line: TLSv1.3 · HSTS
skill_count: 1
skills:
- name: ask-site
  slug: datalighthouse-dev-ask-site
  url: https://artifacts.apis.io/datalighthouse-dev/skills/datalighthouse-dev-ask-site.md
slug: datalighthouse-dev
tags:
- Company
- Analytics
- SaaS Metrics
- Dashboards
- Next.js
- MCP
- NLWeb
- Stripe
website: https://datalighthouse.dev/
---
