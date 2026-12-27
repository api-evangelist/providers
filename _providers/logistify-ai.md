---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Paid (free trial) · Self-serve signup
  onboarding: self-serve
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - scopes
  - security
  trial: true
  try_now: true
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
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
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 20.1
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: 'Remote MCP server that lets ChatGPT, Claude, Microsoft 365 Copilot, Gemini, Perplexity, Claude Code and Codex look up customers, vendors, items, orders, invoices, bills, payments, banking records and '
  name: Logistify for QuickBooks Desktop MCP Server
  slug: quickbooks-desktop-mcp
- description: 'Remote MCP server that lets ChatGPT, Claude, Microsoft 365 Copilot, Gemini and Perplexity look up customers, products, sales orders, suppliers, purchase orders and warehouses in a connected Unleashed '
  name: Logistify for Unleashed MCP Server
  slug: unleashed-mcp
artifact_total: 8
common:
- group: commercial
  href: https://artifacts.apis.io/logistify-ai/plans/logistify-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/logistify-ai-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/logistify-ai/changelog/logistify-ai-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/logistify-ai-changelog.yml
- group: design
  href: https://artifacts.apis.io/logistify-ai/conventions/logistify-ai-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/logistify-ai-conventions.yml
- group: design
  href: https://artifacts.apis.io/logistify-ai/conventions/logistify-ai-conventions.yml
  title: ''
  type: Conventions
  url: conventions/logistify-ai-conventions.yml
- group: auth
  href: https://artifacts.apis.io/logistify-ai/authentication/logistify-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/logistify-ai-authentication.yml
- group: auth
  href: https://artifacts.apis.io/logistify-ai/scopes/logistify-ai-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/logistify-ai-scopes.yml
- group: design
  href: https://artifacts.apis.io/logistify-ai/conformance/logistify-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/logistify-ai-conformance.yml
- group: agent
  href: https://artifacts.apis.io/logistify-ai/llms/logistify-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/logistify-ai-llms.txt
- group: agent
  href: https://artifacts.apis.io/logistify-ai/mcp/logistify-ai-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/logistify-ai-mcp.yml
- group: agent
  href: https://artifacts.apis.io/logistify-ai/well-known/logistify-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/logistify-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/logistify-ai/hosts/logistify-ai-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/logistify-ai-hosts.yml
- group: build
  href: https://artifacts.apis.io/logistify-ai/integrations/logistify-ai-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/logistify-ai-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/logistify-ai/vendors/logistify-ai-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/logistify-ai-vendors.yml
- group: build
  href: https://artifacts.apis.io/logistify-ai/packages/logistify-ai-packages.yml
  title: ''
  type: SDKs
  url: packages/logistify-ai-packages.yml
- group: build
  href: https://artifacts.apis.io/logistify-ai/packages/logistify-ai-packages.yml
  title: ''
  type: Packages
  url: packages/logistify-ai-packages.yml
- group: start
  title: ''
  type: GettingStarted
  url: https://logistify.ai/compare/unleashed-pricing/
- group: auth
  href: https://artifacts.apis.io/logistify-ai/security/logistify-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/logistify-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://logistify.ai/
- group: other
  title: Logistify for QuickBooks Desktop
  type: Product
  url: https://logistify.ai/plugins/quickbooks-desktop/
- group: build
  title: ''
  type: Plugins
  url: https://logistify.ai/plugins/
- group: docs
  title: QuickBooks Desktop Guides
  type: Documentation
  url: https://logistify.ai/guides/
- group: company
  title: ''
  type: Blog
  url: https://logistify.ai/blog/
- group: operate
  title: ''
  type: ChangeLog
  url: https://logistify.ai/changelog/
- group: commercial
  title: ''
  type: Pricing
  url: https://logistify.ai/pricing/
- group: operate
  title: ''
  type: Support
  url: https://logistify.ai/support/
- group: operate
  title: ''
  type: Contact
  url: https://logistify.ai/get-started/
- group: company
  title: ''
  type: About
  url: https://logistify.ai/about/
- group: auth
  title: ''
  type: Security
  url: https://logistify.ai/security/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://logistify.ai/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://logistify.ai/privacy/
- group: agent
  title: ''
  type: LLMsTxt
  url: https://logistify.ai/llms.txt
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/logistify-ai
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/logistify-ai/
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/@logistifyai
created: '2026-12-24'
description: Logistify AI (Logistify AI Inc., Middletown, Delaware) is a managed AI services firm for supply chain operations. AI agents with human reviewers enter sales orders, match customer payments to open invoices, clean up product catalogs and follow up on open purchase orders for manufacturers, distributors and 3PLs, working inside the ERP and accounting systems they already use. Its Logistify for QuickBooks Desktop product is a remote MCP server plugin (https://mcp.logistify.ai/quickbooks-desktop/mcp) that lets ChatGPT, Claude, Microsoft 365 Copilot, Gemini, Perplexity, Claude Code and Codex read a QuickBooks Desktop company file and, with user approval, enter orders, invoices and bills; a companion plugin covers Unleashed inventory.
image: https://logistify.ai/opengraph.jpg
layout: provider
mcp_servers:
- description: Official remote MCP server operated by Logistify AI that lets ChatGPT, Claude, Microsoft 365 Copilot, Gemini, Perplexity, Claude Code and Codex read a connected QuickBooks Desktop company file and, wi
  name: Logistify for QuickBooks Desktop MCP Server
  slug: logistify-for-quickbooks-desktop-mcp-server
modified: '2026-12-24'
name: Logistify AI
nav: Providers
network: true
overview: 'Logistify AI is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Supply Chain, QuickBooks Desktop, Accounting, and MCP.


  Logistify AI''s developer surface includes changelog, authentication, getting-started guide, documentation, engineering blog, pricing, support, and 27 more developer resources.'
plans:
- name: Logistify AI Plans Pricing
  plan_count: 5
  slug: logistify-ai-plans-pricing
random_paper: 33
rate_limits:
- limit_count: 0
  name: Logistify AI Rate Limits
  slug: logistify-ai-rate-limits
scopes:
- name: Logistify AI Scopes
  scope_count: 5
  slug: logistify-ai-scopes
  summary_line: 5 scopes
score:
  band: thin
  composite: 35.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.76
      facet: regulatory
      mean: 15.1
      score: 33.5
      weight: 0.15
    base: 32.92
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 35.68
  coverage:
    artifact_dirs: 17
    catalog_earned: 49.0
    catalog_earned_first_party: 12.0
    catalog_gap: 66.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 51.1
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 46.5
    discoverability: 75.0
    operational_transparency: 28.6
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
    score: 33.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Logistify AI Authentication
  slug: logistify-ai-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Logistify AI Domain Security
  slug: logistify-ai-domain-security
  summary_line: TLSv1.3 · DMARC
slug: logistify-ai
tags:
- Company
- Supply Chain
- QuickBooks Desktop
- Accounting
- MCP
- AI Agents
- Order Management
- ERP
website: https://logistify.ai/
---
