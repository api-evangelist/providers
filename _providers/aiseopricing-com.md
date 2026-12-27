---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Free · Open access
  onboarding: open
  pricing: free
  public: true
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: true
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
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 24.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 2
  human_in_the_loop: 0
  name: AI SEO Pricing Agentic Access
  operation_count: 4
  slug: aiseopricing-com-agentic-access
  summary_line: 4 operations · 2 acting
api_count: 1
apis:
- baseURL: https://aiseopricing.com
  baseurl_source: declared
  description: The A2a API from AI SEO Pricing, for a2a.
  name: AI SEO Pricing A2a API
  slug: aiseopricing-com-a2a-api
- baseURL: https://aiseopricing.com
  baseurl_source: declared
  description: The Calculate API from AI SEO Pricing, for calculate.
  name: AI SEO Pricing Calculate API
  slug: aiseopricing-com-calculate-api
- baseURL: https://aiseopricing.com
  baseurl_source: declared
  description: The Mcp API from AI SEO Pricing, for mcp.
  name: AI SEO Pricing MCP API
  slug: aiseopricing-com-mcp-api
artifact_total: 11
common:
- group: agent
  href: https://artifacts.apis.io/aiseopricing-com/agentic-access/aiseopricing-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/aiseopricing-com-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/aiseopricing-com/plans/aiseopricing-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/aiseopricing-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/aiseopricing-com/rules/aiseopricing-com-rules.yml
  title: ''
  type: Spectral
  url: rules/aiseopricing-com-rules.yml
- group: agent
  href: https://artifacts.apis.io/aiseopricing-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/aiseopricing-com/conventions/aiseopricing-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/aiseopricing-com-conventions.yml
- group: design
  href: https://artifacts.apis.io/aiseopricing-com/conformance/aiseopricing-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/aiseopricing-com-conformance.yml
- group: other
  href: https://artifacts.apis.io/aiseopricing-com/a2a/aiseopricing-com-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/aiseopricing-com-a2a.yml
- group: build
  href: https://artifacts.apis.io/aiseopricing-com/mcp/aiseopricing-com-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/aiseopricing-com-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/aiseopricing-com/mcp/aiseopricing-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/aiseopricing-com-mcp.yml
- group: other
  href: https://artifacts.apis.io/aiseopricing-com/hosts/aiseopricing-com-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/aiseopricing-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/aiseopricing-com/vendors/aiseopricing-com-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/aiseopricing-com-vendors.yml
- group: auth
  href: https://artifacts.apis.io/aiseopricing-com/security/aiseopricing-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/aiseopricing-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://aiseopricing.com/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://aiseopricing.com/privacy/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://aiseopricing.com/terms/
- group: operate
  title: ''
  type: Support
  url: https://aiseopricing.com/contact/
- group: company
  title: ''
  type: About
  url: https://aiseopricing.com/about/
created: '2026-12-23'
description: 'AI SEO Pricing (aiseopricing.com) is a free, independently run calculator that compares what a year of AI-assisted SEO and GEO costs across three buying routes: AI SEO software you run yourself, freelance writers, and managed agency retainers, using category price bands drawn from public sources. Alongside the browser calculator it publishes a keyless public JSON API, a stateless MCP JSON-RPC endpoint and an A2A agent endpoint that return the same deterministic monthly and annual cost-range estimates per lane.'
image: https://aiseopricing.com/og/home.png
layout: provider
mcp_servers:
- description: Stateless MCP JSON-RPC 2.0 endpoint advertised in the provider's own OpenAPI (operationId mcp_jsonrpc). initialize and tools/list were called anonymously on 2026-12-23 and both returned HTTP 200.
  name: AI SEO Pricing MCP server
  slug: ai-seo-pricing-mcp-server
modified: '2026-12-23'
name: AI SEO Pricing
nav: Providers
network: true
overview: 'AI SEO Pricing publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 3 APIs: A2a API, Calculate API, and MCP API. Tagged areas include Company, SEO, Generative Engine Optimization, Pricing, and Calculators.


  The AI SEO Pricing catalog on APIs.io includes 1 Spectral governance ruleset.


  AI SEO Pricing''s developer surface includes support and 16 more developer resources.'
plans:
- name: AI SEO Pricing Plans Pricing
  plan_count: 1
  slug: aiseopricing-com-plans-pricing
random_paper: 1
rate_limits:
- limit_count: 0
  name: AI SEO Pricing Rate Limits
  slug: aiseopricing-com-rate-limits
rules:
- authorship: generated
  effective_rule_count: 69
  extends:
  - spectral:oas
  name: AI SEO Pricing API Rules
  rule_count: 28
  severity_counts:
    error: 26
    hint: 0
    info: 1
    warn: 1
  slug: aiseopricing-com-rules
score:
  band: thin
  composite: 28.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.12
      facet: regulatory
      mean: 15.1
      score: 14.3
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 29.32
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 28.49
  coverage:
    artifact_dirs: 19
    catalog_earned: 49.5
    catalog_earned_first_party: 8.0
    catalog_gap: 65.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 34.0
    contract_governance: 18.2
    contract_quality: 48.9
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
      total: 3
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 14.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: AI SEO Pricing Authentication
  slug: aiseopricing-com-authentication
  summary_line: 0 schemes
- kind: domain-security
  name: AI SEO Pricing Domain Security
  slug: aiseopricing-com-domain-security
  summary_line: TLSv1.3 · HSTS
skill_count: 1
skills:
- name: estimate-ai-seo-budget
  slug: aiseopricing-com-estimate-ai-seo-budget
  url: https://artifacts.apis.io/aiseopricing-com/skills/aiseopricing-com-estimate-ai-seo-budget.md
slug: aiseopricing-com
tags:
- Company
- SEO
- Generative Engine Optimization
- Pricing
- Calculators
- Marketing
- MCP
- A2A
website: https://aiseopricing.com/
---
