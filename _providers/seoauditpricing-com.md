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
    mcp_registry_listing: hosted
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
  score: 25.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: SEO Audit Pricing Agentic Access
  operation_count: 3
  slug: seoauditpricing-com-agentic-access
  summary_line: 3 operations
api_count: 1
apis:
- baseURL: https://seoauditpricing.com
  baseurl_source: declared
  description: The Calculate API from SEO Audit Pricing, for calculate.
  name: SEO Audit Pricing Calculate API
  slug: seoauditpricing-com-calculate-api
- baseURL: https://seoauditpricing.com
  baseurl_source: declared
  description: The Mcp API from SEO Audit Pricing, for mcp.
  name: SEO Audit Pricing MCP API
  slug: seoauditpricing-com-mcp-api
artifact_total: 9
common:
- group: agent
  href: https://artifacts.apis.io/seoauditpricing-com/mcp/seoauditpricing-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/seoauditpricing-com-mcp.yml
- group: agent
  href: https://artifacts.apis.io/seoauditpricing-com/agentic-access/seoauditpricing-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/seoauditpricing-com-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/seoauditpricing-com/plans/seoauditpricing-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/seoauditpricing-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/seoauditpricing-com/rules/seoauditpricing-com-rules.yml
  title: ''
  type: Spectral
  url: rules/seoauditpricing-com-rules.yml
- group: agent
  href: https://artifacts.apis.io/seoauditpricing-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/seoauditpricing-com/conventions/seoauditpricing-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/seoauditpricing-com-conventions.yml
- group: design
  href: https://artifacts.apis.io/seoauditpricing-com/conformance/seoauditpricing-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/seoauditpricing-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/seoauditpricing-com/llms/seoauditpricing-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/seoauditpricing-com-llms.txt
- group: other
  href: https://artifacts.apis.io/seoauditpricing-com/a2a/seoauditpricing-com-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/seoauditpricing-com-a2a.yml
- group: build
  href: https://artifacts.apis.io/seoauditpricing-com/mcp/seoauditpricing-com-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/seoauditpricing-com-tool-crosswalk.yml
- group: other
  href: https://artifacts.apis.io/seoauditpricing-com/hosts/seoauditpricing-com-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/seoauditpricing-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/seoauditpricing-com/vendors/seoauditpricing-com-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/seoauditpricing-com-vendors.yml
- group: auth
  href: https://artifacts.apis.io/seoauditpricing-com/security/seoauditpricing-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/seoauditpricing-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://seoauditpricing.com/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://seoauditpricing.com/privacy/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://seoauditpricing.com/terms/
- group: operate
  title: ''
  type: Support
  url: https://seoauditpricing.com/contact/
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://seoauditpricing.com/privacy/
created: '2026-12-23'
description: SEO Audit Pricing (seoauditpricing.com, also presented as SEO Audit Pricing Calculator) is a free, single-operator website that estimates what an SEO audit should cost from published market figures, by site size, site type, audit depth and whether a freelancer or agency does the work, and spells out what an audit at that price should cover. Alongside the browser calculator it publishes a small anonymous public calculator API, a remote MCP server and an A2A agent card so agents can request the same source-cited price bands.
image: https://seoauditpricing.com/og/home.png
layout: provider
mcp_servers:
- description: Remote MCP server at seoauditpricing.com over streamable HTTP; 1 tool listed.
  name: SEO Audit Pricing MCP Server
  slug: seoauditpricing-calc
modified: '2026-12-23'
name: SEO Audit Pricing
nav: Providers
network: true
overview: 'SEO Audit Pricing publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs: Calculate API and MCP API. Tagged areas include Company, SEO, Pricing, Calculators, and Marketing.


  The SEO Audit Pricing catalog on APIs.io includes 1 Spectral governance ruleset.


  SEO Audit Pricing''s developer surface includes support and 17 more developer resources.'
plans:
- name: SEO Audit Pricing Plans Pricing
  plan_count: 1
  slug: seoauditpricing-com-plans-pricing
random_paper: 14
rate_limits:
- limit_count: 0
  name: SEO Audit Pricing Rate Limits
  slug: seoauditpricing-com-rate-limits
rules:
- authorship: generated
  effective_rule_count: 73
  extends:
  - spectral:oas
  name: SEO Audit Pricing API Rules
  rule_count: 32
  severity_counts:
    error: 30
    hint: 0
    info: 1
    warn: 1
  slug: seoauditpricing-com-rules
score:
  band: thin
  composite: 30.6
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
    base: 30.91
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 30.64
  coverage:
    artifact_dirs: 18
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
    discoverability: 75.0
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
  name: SEO Audit Pricing Domain Security
  slug: seoauditpricing-com-domain-security
  summary_line: TLSv1.3 · HSTS
skill_count: 1
skills:
- name: estimate-seo-audit-price
  slug: seoauditpricing-com-estimate-seo-audit-price
  url: https://artifacts.apis.io/seoauditpricing-com/skills/seoauditpricing-com-estimate-seo-audit-price.md
slug: seoauditpricing-com
tags:
- Company
- SEO
- Pricing
- Calculators
- Marketing
- MCP
- A2A
website: https://seoauditpricing.com/
---
