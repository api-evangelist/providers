---
access_model:
  confidence: high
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
  - rate-limits
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: open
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
    openapi_examples: false
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 12.9
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Remote MCP server (Streamable HTTP, no account) with four read-only tools - lookup_backlinks (referring domains of a domain from the site's Common Crawl domain graph), check_page_seo (live check of 12
  name: SEO Toolkit Europe MCP Server
  slug: seo-toolkit-europe-mcp
artifact_total: 14
common:
- group: operate
  href: https://artifacts.apis.io/seotoolkit-eu/rate-limits/seotoolkit-eu-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/seotoolkit-eu-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/seotoolkit-eu/plans/seotoolkit-eu-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/seotoolkit-eu-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/seotoolkit-eu/conventions/seotoolkit-eu-conventions.yml
  title: ''
  type: Conventions
  url: conventions/seotoolkit-eu-conventions.yml
- group: auth
  href: https://artifacts.apis.io/seotoolkit-eu/authentication/seotoolkit-eu-authentication.yml
  title: ''
  type: Authentication
  url: authentication/seotoolkit-eu-authentication.yml
- group: design
  href: https://artifacts.apis.io/seotoolkit-eu/lifecycle/seotoolkit-eu-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/seotoolkit-eu-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/seotoolkit-eu/conformance/seotoolkit-eu-conformance.yml
  title: ''
  type: Conformance
  url: conformance/seotoolkit-eu-conformance.yml
- group: agent
  href: https://artifacts.apis.io/seotoolkit-eu/llms/seotoolkit-eu-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/seotoolkit-eu-llms.txt
- group: agent
  href: https://artifacts.apis.io/seotoolkit-eu/mcp/seotoolkit-eu-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/seotoolkit-eu-mcp.yml
- group: other
  href: https://artifacts.apis.io/seotoolkit-eu/hosts/seotoolkit-eu-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/seotoolkit-eu-hosts.yml
- group: build
  href: https://artifacts.apis.io/seotoolkit-eu/integrations/seotoolkit-eu-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/seotoolkit-eu-integration-edges.yml
- group: auth
  href: https://artifacts.apis.io/seotoolkit-eu/security/seotoolkit-eu-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/seotoolkit-eu-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://seotoolkit.eu/
- group: docs
  title: ''
  type: Documentation
  url: https://seotoolkit.eu/en/ai-assistants/
- group: agent
  title: ''
  type: LLMsTxt
  url: https://seotoolkit.eu/llms.txt
- group: operate
  title: ''
  type: Support
  url: https://seotoolkit.eu/de/kontakt/
- group: company
  title: ''
  type: About
  url: https://seotoolkit.eu/de/ueber-uns/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://seotoolkit.eu/en/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://seotoolkit.eu/en/privacy/
created: '2026-12-24'
description: SEO Toolkit Europe (seotoolkit.eu) is an independent site run by Rainer Lang in Ellwangen, Germany, that publishes SEO tool guides and plan prices for the German, Polish, Dutch and Swedish markets in local currency with VAT. It also offers a backlink lookup built on its own Common Crawl domain graph, a one-page SEO check, and a free remote MCP server (Streamable HTTP, no account) at https://seotoolkit.eu/mcp exposing read-only tools for referring domains, live on-page SEO checks, SEO suite plan comparisons and typical SEO audit costs in Poland.
image: https://seotoolkit.eu/og-default.png
json_schemas:
- name: check_page_seo input
  property_count: 2
  slug: seotoolkit-eu-check-page-seo-input
- name: check_page_seo output
  property_count: 12
  slug: seotoolkit-eu-check-page-seo-output
- name: compare_seo_tool_plans input
  property_count: 3
  slug: seotoolkit-eu-compare-seo-tool-plans-input
- name: compare_seo_tool_plans output
  property_count: 13
  slug: seotoolkit-eu-compare-seo-tool-plans-output
- name: estimate_seo_audit_cost input
  property_count: 4
  slug: seotoolkit-eu-estimate-seo-audit-cost-input
- name: estimate_seo_audit_cost output
  property_count: 19
  slug: seotoolkit-eu-estimate-seo-audit-cost-output
- name: lookup_backlinks input
  property_count: 2
  slug: seotoolkit-eu-lookup-backlinks-input
- name: lookup_backlinks output
  property_count: 15
  slug: seotoolkit-eu-lookup-backlinks-output
layout: provider
mcp_servers:
- description: Remote MCP server published by seotoolkit.eu with four read-only tools - referring domains of a domain from the site's Common Crawl domain graph, a live on-page SEO check of one public URL, plan price
  name: SEO Toolkit Europe MCP Server
  slug: seo-toolkit-europe-mcp-server
modified: '2026-12-24'
name: SEO Toolkit Europe
nav: Providers
network: true
overview: 'SEO Toolkit Europe is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, SEO, Backlinks, Pricing Comparison, and MCP.


  SEO Toolkit Europe''s developer surface includes authentication, documentation, support, and 15 more developer resources.'
plans:
- name: SEO Toolkit Europe Plans Pricing
  plan_count: 1
  slug: seotoolkit-eu-plans-pricing
random_paper: 4
rate_limits:
- limit_count: 1
  name: SEO Toolkit Europe Rate Limits
  slug: seotoolkit-eu-rate-limits
score:
  band: thin
  composite: 28.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.71
      facet: regulatory
      mean: 15.1
      score: 19.8
      weight: 0.15
    base: 27.65
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 28.35
  coverage:
    artifact_dirs: 16
    catalog_earned: 62.0
    catalog_earned_first_party: 16.0
    catalog_gap: 53.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 34.0
    contract_governance: 18.2
    contract_quality: 14.3
    developer_ergonomics: 25.6
    discoverability: 75.0
    operational_transparency: 19.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    conformance: first-party
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 19.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: SEO Toolkit Europe Authentication
  slug: seotoolkit-eu-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: SEO Toolkit Europe Domain Security
  slug: seotoolkit-eu-domain-security
  summary_line: TLSv1.3 · HSTS
slug: seotoolkit-eu
tags:
- Company
- SEO
- Backlinks
- Pricing Comparison
- MCP
- Europe
- Common Crawl
website: https://seotoolkit.eu/
---
