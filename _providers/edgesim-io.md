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
    agent_card: flavored
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: platform
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: documented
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
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 30.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 4
  human_in_the_loop: 0
  name: EDGeSIM Agentic Access
  operation_count: 7
  slug: edgesim-io-agentic-access
  summary_line: 7 operations · 4 acting
api_count: 2
apis:
- description: Stateless remote Model Context Protocol server (Streamable HTTP) exposing travel eSIM search, comparison, quoting, B2B partner ordering, order status lookup and refund requests as agent tools, with an
  name: EDGeSIM MCP Server
  slug: edgesim-mcp-server
- baseURL: https://edgesim.io
  baseurl_source: declared
  description: The Acp API from EDGeSIM, for acp.
  name: EDGeSIM Acp API
  slug: edgesim-io-acp-api
- baseURL: https://edgesim.io
  baseurl_source: declared
  description: The Coverage API from EDGeSIM, for coverage.
  name: EDGeSIM Coverage API
  slug: edgesim-io-coverage-api
- baseURL: https://edgesim.io
  baseurl_source: declared
  description: The Mcp API from EDGeSIM, for mcp.
  name: EDGeSIM MCP API
  slug: edgesim-io-mcp-api
- baseURL: https://edgesim.io
  baseurl_source: declared
  description: The Order API from EDGeSIM, for order.
  name: EDGeSIM Order API
  slug: edgesim-io-order-api
- baseURL: https://edgesim.io
  baseurl_source: declared
  description: The Products API from EDGeSIM, for products.
  name: EDGeSIM Products API
  slug: edgesim-io-products-api
- baseURL: https://edgesim.io
  baseurl_source: declared
  description: The Quote API from EDGeSIM, for quote.
  name: EDGeSIM Quote API
  slug: edgesim-io-quote-api
- baseURL: https://edgesim.io
  baseurl_source: declared
  description: The Refund API from EDGeSIM, for refund.
  name: EDGeSIM Refund API
  slug: edgesim-io-refund-api
artifact_total: 17
common:
- group: agent
  href: https://artifacts.apis.io/edgesim-io/agentic-access/edgesim-io-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/edgesim-io-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/edgesim-io/plans/edgesim-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/edgesim-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/edgesim-io/rules/edgesim-io-rules.yml
  title: ''
  type: Spectral
  url: rules/edgesim-io-rules.yml
- group: agent
  href: https://artifacts.apis.io/edgesim-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/edgesim-io/conventions/edgesim-io-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/edgesim-io-conventions.yml
- group: design
  href: https://artifacts.apis.io/edgesim-io/conventions/edgesim-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/edgesim-io-conventions.yml
- group: auth
  href: https://artifacts.apis.io/edgesim-io/authentication/edgesim-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/edgesim-io-authentication.yml
- group: design
  href: https://artifacts.apis.io/edgesim-io/lifecycle/edgesim-io-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/edgesim-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/edgesim-io/conformance/edgesim-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/edgesim-io-conformance.yml
- group: other
  href: https://artifacts.apis.io/edgesim-io/overlays/edgesim-io-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/edgesim-io-openapi-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/edgesim-io/llms/edgesim-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/edgesim-io-llms.txt
- group: other
  href: https://artifacts.apis.io/edgesim-io/a2a/edgesim-io-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/edgesim-io-a2a.yml
- group: build
  href: https://artifacts.apis.io/edgesim-io/mcp/edgesim-io-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/edgesim-io-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/edgesim-io/well-known/edgesim-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/edgesim-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/edgesim-io/hosts/edgesim-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/edgesim-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/edgesim-io/integrations/edgesim-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/edgesim-io-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/edgesim-io/vendors/edgesim-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/edgesim-io-vendors.yml
- group: build
  href: https://artifacts.apis.io/edgesim-io/packages/edgesim-io-packages.yml
  title: ''
  type: SDKs
  url: packages/edgesim-io-packages.yml
- group: build
  href: https://artifacts.apis.io/edgesim-io/packages/edgesim-io-packages.yml
  title: ''
  type: Packages
  url: packages/edgesim-io-packages.yml
- group: auth
  href: https://artifacts.apis.io/edgesim-io/security/edgesim-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/edgesim-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://edgesim.io/
- group: docs
  title: ''
  type: Documentation
  url: https://edgesim.io/llms.txt
- group: docs
  title: ''
  type: APIReference
  url: https://edgesim.io/openapi.yaml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/everwonderglobal
- group: build
  title: ''
  type: SourceCode
  url: https://github.com/everwonderglobal/edgesim-mcp
- group: commercial
  title: ''
  type: Pricing
  url: https://edgesim.io/compare/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://edgesim.io/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://edgesim.io/privacy
- group: operate
  title: ''
  type: Support
  url: https://edgesim.io/order-lookup
- group: company
  title: ''
  type: About
  url: https://edgesim.io/about
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://edgesim.io/privacy
created: '2026-12-24'
description: 'EDGeSIM is a global travel eSIM storefront operated by EverWonder Global Limited, selling prepaid data-only travel eSIM serial numbers with instant digital delivery, on-demand redemption and iOS one-tap install, multi-currency Stripe checkout and a 15-day online refund for unredeemed serials. It publishes an AI-first commerce surface: a public OpenAPI 3.1 REST API for catalog search, coverage, dynamic quotes, passwordless order lookup and refunds, a stateless remote MCP server with an npx stdio bridge, an A2A agent card, an OpenAI/Stripe ACP checkout endpoint and merchant product feeds.'
image: https://edgesim.io/brand/edgesim-logo.png
layout: provider
mcp_servers:
- description: Remote MCP server at edgesim.io over streamable HTTP; 6 tools listed.
  name: EDGeSIM MCP Server
  slug: io-edgesim-mcp
modified: '2026-12-25'
name: EDGeSIM
nav: Providers
network: true
overview: 'EDGeSIM publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 8 APIs, including Acp API, Coverage API, MCP API, and 5 more. Tagged areas include Company, eSIM, Travel, Telecommunications, and Mobile Data.


  The EDGeSIM catalog on APIs.io includes 1 Spectral governance ruleset.


  EDGeSIM''s developer surface includes authentication, documentation, API reference, pricing, support, and 26 more developer resources.'
plans:
- name: EDGeSIM Plans Pricing
  plan_count: 15
  slug: edgesim-io-plans-pricing
random_paper: 35
rate_limits:
- limit_count: 0
  name: EDGeSIM Rate Limits
  slug: edgesim-io-rate-limits
rules:
- authorship: generated
  effective_rule_count: 70
  extends:
  - spectral:oas
  name: EDGeSIM API Rules
  rule_count: 29
  severity_counts:
    error: 27
    hint: 0
    info: 1
    warn: 1
  slug: edgesim-io-rules
score:
  band: developing
  composite: 40.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.03
      facet: regulatory
      mean: 20.4
      score: 20.2
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 41.42
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 40.68
  coverage:
    artifact_dirs: 22
    catalog_earned: 53.5
    catalog_earned_first_party: 12.0
    catalog_gap: 61.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 51.1
    contract_governance: 31.8
    contract_quality: 44.0
    developer_ergonomics: 41.3
    discoverability: 75.0
    operational_transparency: 4.8
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 7
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: CA
      standard: pipeda
    jurisdictions_satisfied: 1
    matched_via: tags
    regime: Telecommunications
    regime_id: telecommunications
    score: 20.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: EDGeSIM Authentication
  slug: edgesim-io-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: EDGeSIM Domain Security
  slug: edgesim-io-domain-security
  summary_line: TLSv1.3 · DMARC
skill_count: 2
skills:
- name: order-lookup-and-refund
  slug: edgesim-io-order-lookup-and-refund
  url: https://artifacts.apis.io/edgesim-io/skills/edgesim-io-order-lookup-and-refund.md
- name: search-and-quote-esim
  slug: edgesim-io-search-and-quote-esim
  url: https://artifacts.apis.io/edgesim-io/skills/edgesim-io-search-and-quote-esim.md
slug: edgesim-io
tags:
- Company
- eSIM
- Travel
- Telecommunications
- Mobile Data
- E-Commerce
- MCP
- Agentic Commerce
website: https://edgesim.io/
---
