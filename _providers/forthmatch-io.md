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
    auth_clarity: false
    cli: full
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: documented
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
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
    well_known_catalog: true
  schema_version: '0.2'
  score: 17.7
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: 'Remote MCP server (JSON-RPC 2.0 over Streamable HTTP, no sign-in, registry ID io.forthmatch/3pl-directory) that lets AI assistants search the free Forthmatch directory of 3PL fulfillment providers by '
  name: Forthmatch 3PL Directory MCP Server
  slug: forthmatch-3pl-directory-mcp-server
artifact_total: 6
common:
- group: operate
  href: https://artifacts.apis.io/forthmatch-io/rate-limits/forthmatch-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/forthmatch-io-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/forthmatch-io/plans/forthmatch-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/forthmatch-io-plans-pricing.yml
- group: build
  href: https://artifacts.apis.io/forthmatch-io/cli/forthmatch-io-cli.yml
  title: ''
  type: CLI
  url: cli/forthmatch-io-cli.yml
- group: design
  href: https://artifacts.apis.io/forthmatch-io/conventions/forthmatch-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/forthmatch-io-conventions.yml
- group: design
  href: https://artifacts.apis.io/forthmatch-io/lifecycle/forthmatch-io-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/forthmatch-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/forthmatch-io/errors/forthmatch-io-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/forthmatch-io-error-codes.yml
- group: design
  href: https://artifacts.apis.io/forthmatch-io/conformance/forthmatch-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/forthmatch-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/forthmatch-io/llms/forthmatch-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/forthmatch-io-llms.txt
- group: agent
  href: https://artifacts.apis.io/forthmatch-io/mcp/forthmatch-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/forthmatch-io-mcp.yml
- group: agent
  href: https://artifacts.apis.io/forthmatch-io/well-known/forthmatch-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/forthmatch-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/forthmatch-io/hosts/forthmatch-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/forthmatch-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/forthmatch-io/integrations/forthmatch-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/forthmatch-io-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/forthmatch-io/vendors/forthmatch-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/forthmatch-io-vendors.yml
- group: build
  href: https://artifacts.apis.io/forthmatch-io/packages/forthmatch-io-packages.yml
  title: ''
  type: SDKs
  url: packages/forthmatch-io-packages.yml
- group: build
  href: https://artifacts.apis.io/forthmatch-io/packages/forthmatch-io-packages.yml
  title: ''
  type: Packages
  url: packages/forthmatch-io-packages.yml
- group: start
  title: ''
  type: GettingStarted
  url: https://forthmatch.io/blog/warehouse-performance-monitoring-for-shopify-brands-2026-setup-guide
- group: auth
  href: https://artifacts.apis.io/forthmatch-io/security/forthmatch-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/forthmatch-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://forthmatch.io/
- group: docs
  title: ''
  type: Documentation
  url: https://forthmatch.io/docs/mcp
- group: company
  title: ''
  type: Blog
  url: https://forthmatch.io/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://forthmatch.io/pricing
- group: operate
  title: ''
  type: Support
  url: https://forthmatch.io/help
- group: commercial
  title: ''
  type: TermsOfService
  url: https://forthmatch.io/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://forthmatch.io/privacy-policy
- group: start
  title: ''
  type: Login
  url: https://app.forthmatch.io/login
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Reits0/forth-agent-skills
created: '2026-12-25'
description: Forthmatch is a free 3PL (third-party logistics) matching service for online brands, operated by Forthsuite (Netherlands, KvK 94509840). Brands send one blind-brief quote request and are connected with up to three fitting fulfillment warehouses from its 3PL directory covering the US, Canada, UK, EU and Australia. It also offers a free Shopify app that monitors the 3PL a merchant already uses, free cost and invoice-audit tools, and the Forthmatch 3PL Directory MCP server (Streamable HTTP, no sign-in) that lets AI assistants search providers, read directory profiles and prepare quote requests.
image: https://forthmatch.io/static/images/forthmatch-og.png
layout: provider
mcp_servers:
- description: Remote MCP server at forthmatch.io over streamable HTTP; 4 tools listed.
  name: Forthmatch MCP Server
  slug: forthmatch-3pl-directory
modified: '2026-12-25'
name: Forthmatch
nav: Providers
network: true
overview: 'Forthmatch is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Logistics, 3PL, Fulfillment, and E-Commerce.


  Forthmatch''s developer surface includes CLI, getting-started guide, documentation, engineering blog, pricing, support, and 20 more developer resources.'
plans:
- name: Forthmatch Plans Pricing
  plan_count: 2
  slug: forthmatch-io-plans-pricing
random_paper: 13
rate_limits:
- limit_count: 6
  name: Forthmatch Rate Limits
  slug: forthmatch-io-rate-limits
score:
  band: thin
  composite: 33.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.05
      facet: regulatory
      mean: 15.1
      score: 15.4
      weight: 0.15
    base: 33.49
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 33.54
  coverage:
    artifact_dirs: 18
    catalog_earned: 57.0
    catalog_earned_first_party: 20.0
    catalog_gap: 58.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 53.2
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 44.2
    discoverability: 75.0
    operational_transparency: 33.3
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
    score: 15.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Forthmatch Authentication
  slug: forthmatch-io-authentication
  summary_line: 0 schemes
- kind: domain-security
  name: Forthmatch Domain Security
  slug: forthmatch-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: forthmatch-io
tags:
- Company
- Logistics
- 3PL
- Fulfillment
- E-Commerce
- Shopify
- Directory
- MCP
website: https://forthmatch.io/
---
