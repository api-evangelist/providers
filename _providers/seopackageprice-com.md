---
access_model:
  confidence: low
  label: Free
  onboarding: unknown
  pricing: free
  public: false
  source:
  - plans
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: flavored
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: false
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: false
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
  score: 24.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: SEO Package Price Calculator Agentic Access
  operation_count: 3
  slug: seopackageprice-com-agentic-access
  summary_line: 3 operations
api_count: 1
apis:
- description: Stateless remote MCP JSON-RPC 2.0 endpoint exposing the estimate_seo_package_price tool, documented in the provider OpenAPI and answering initialize and tools/list anonymously.
  name: SEO Package Price Calculator MCP Server
  slug: seo-package-price-calculator-mcp
- baseURL: https://seopackageprice.com
  baseurl_source: declared
  description: The Calculate API from SEO Package Price Calculator, for calculate.
  name: SEO Package Price Calculator Calculate API
  slug: seopackageprice-com-calculate-api
- baseURL: https://seopackageprice.com
  baseurl_source: declared
  description: The Mcp API from SEO Package Price Calculator, for mcp.
  name: SEO Package Price Calculator MCP API
  slug: seopackageprice-com-mcp-api
artifact_total: 10
common:
- group: agent
  href: https://artifacts.apis.io/seopackageprice-com/agentic-access/seopackageprice-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/seopackageprice-com-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/seopackageprice-com/plans/seopackageprice-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/seopackageprice-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/seopackageprice-com/rules/seopackageprice-com-rules.yml
  title: ''
  type: Spectral
  url: rules/seopackageprice-com-rules.yml
- group: agent
  href: https://artifacts.apis.io/seopackageprice-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/seopackageprice-com/conventions/seopackageprice-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/seopackageprice-com-conventions.yml
- group: design
  href: https://artifacts.apis.io/seopackageprice-com/conformance/seopackageprice-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/seopackageprice-com-conformance.yml
- group: other
  href: https://artifacts.apis.io/seopackageprice-com/a2a/seopackageprice-com-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/seopackageprice-com-a2a.yml
- group: build
  href: https://artifacts.apis.io/seopackageprice-com/mcp/seopackageprice-com-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/seopackageprice-com-tool-crosswalk.yml
- group: other
  href: https://artifacts.apis.io/seopackageprice-com/hosts/seopackageprice-com-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/seopackageprice-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/seopackageprice-com/vendors/seopackageprice-com-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/seopackageprice-com-vendors.yml
- group: auth
  href: https://artifacts.apis.io/seopackageprice-com/security/seopackageprice-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/seopackageprice-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://seopackageprice.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://seopackageprice.com/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://seopackageprice.com/privacy/
- group: operate
  title: ''
  type: Support
  url: https://seopackageprice.com/contact/
- group: company
  title: ''
  type: About
  url: https://seopackageprice.com/about/
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://seopackageprice.com/privacy/
created: '2026-12-23'
description: SEO Package Price Calculator (seopackageprice.com) is an independent, one-person site run by Jeremy that estimates the monthly and first-year cost of an SEO retainer from the deliverables it includes -- articles, editorial backlinks, technical SEO hours, strategy hours and a one-off audit -- using cited public market data. Alongside the browser builder it publishes a free, keyless public calculator API described by an OpenAPI 3.1 document, a stateless MCP JSON-RPC endpoint and an A2A agent card, so agents can request source-backed price bands for starter, growth and scale presets or custom deliverable mixes.
image: https://seopackageprice.com/apple-touch-icon.png
layout: provider
mcp_servers:
- description: Stateless MCP JSON-RPC 2.0 endpoint documented by the provider in its own OpenAPI (POST /api/v1/mcp, operationId estimate_seo_package_price_mcp). initialize and tools/list were called anonymously on 2
  name: SEO Package Price Calculator MCP Server
  slug: seopackageprice-calc
modified: '2026-12-23'
name: SEO Package Price Calculator
nav: Providers
network: true
overview: 'SEO Package Price Calculator publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 3 APIs, including Calculate API, MCP API, and 1 more. Tagged areas include Company, SEO, Marketing, Pricing, and Calculator.


  The SEO Package Price Calculator catalog on APIs.io includes 1 Spectral governance ruleset.


  SEO Package Price Calculator''s developer surface includes support and 16 more developer resources.'
plans:
- name: SEO Package Price Calculator Plans Pricing
  plan_count: 1
  slug: seopackageprice-com-plans-pricing
random_paper: 18
rate_limits:
- limit_count: 0
  name: SEO Package Price Calculator Rate Limits
  slug: seopackageprice-com-rate-limits
rules:
- authorship: generated
  effective_rule_count: 73
  extends:
  - spectral:oas
  name: SEO Package Price Calculator API Rules
  rule_count: 32
  severity_counts:
    error: 30
    hint: 0
    info: 1
    warn: 1
  slug: seopackageprice-com-rules
score:
  band: thin
  composite: 30.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.44
      facet: regulatory
      mean: 15.1
      score: 18.0
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 30.24
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 29.97
  coverage:
    artifact_dirs: 17
    catalog_earned: 49.5
    catalog_earned_first_party: 8.0
    catalog_gap: 65.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 34.0
    contract_governance: 18.2
    contract_quality: 52.6
    developer_ergonomics: 6.4
    discoverability: 68.3
    operational_transparency: 0.0
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 2
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 18.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: domain-security
  name: SEO Package Price Calculator Domain Security
  slug: seopackageprice-com-domain-security
  summary_line: TLSv1.3 · HSTS
skill_count: 1
skills:
- name: estimate-seo-package-price
  slug: seopackageprice-com-estimate-seo-package-price
  url: https://artifacts.apis.io/seopackageprice-com/skills/seopackageprice-com-estimate-seo-package-price.md
slug: seopackageprice-com
tags:
- Company
- SEO
- Marketing
- Pricing
- Calculator
- Agencies
- MCP
- A2A
website: https://seopackageprice.com/
---
