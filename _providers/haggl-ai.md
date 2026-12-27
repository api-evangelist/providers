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
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: documented
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: hosted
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 25.6
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: haggl.ai MCP endpoint providing tool definitions for price negotiation.
  name: haggl-ai MCP
  slug: haggl-ai-mcp
artifact_total: 5
common:
- group: commercial
  href: https://artifacts.apis.io/haggl-ai/plans/haggl-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/haggl-ai-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/haggl-ai/errors/haggl-ai-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/haggl-ai-problem-types.yml
- group: agent
  href: https://artifacts.apis.io/haggl-ai/llms/haggl-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/haggl-ai-llms.txt
- group: agent
  href: https://artifacts.apis.io/haggl-ai/mcp/haggl-ai-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/haggl-ai-mcp.yml
- group: agent
  href: https://artifacts.apis.io/haggl-ai/well-known/haggl-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/haggl-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/haggl-ai/hosts/haggl-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/haggl-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/haggl-ai/vendors/haggl-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/haggl-ai-vendors.yml
- group: start
  title: ''
  type: Login
  url: https://www.haggl.ai/login
- group: other
  title: ''
  type: Leadership
  url: https://www.haggl.ai/team
- group: auth
  href: https://artifacts.apis.io/haggl-ai/security/haggl-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/haggl-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://haggl.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://www.haggl.ai/protocol
- group: docs
  title: ''
  type: APIReference
  url: https://www.haggl.ai/protocol
- group: start
  title: ''
  type: GettingStarted
  url: https://www.haggl.ai/launch
- group: start
  title: ''
  type: DeveloperPortal
  url: https://www.haggl.ai/launch
- group: commercial
  title: ''
  type: Pricing
  url: https://www.haggl.ai/pricing
- group: company
  title: ''
  type: Blog
  url: https://www.haggl.ai/blog
- group: operate
  title: ''
  type: Support
  url: https://www.haggl.ai/support
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.haggl.ai/tos
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.haggl.ai/privacy
- group: commercial
  href: https://artifacts.apis.io/haggl-ai/terms/haggl-ai-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/haggl-ai-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/haggl-ai/privacy/haggl-ai-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/haggl-ai-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/haggl-ai/eligibility/haggl-ai-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/haggl-ai-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/haggl-ai/ai-preferences/haggl-ai-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/haggl-ai-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/haggl-ai/data-license/haggl-ai-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/haggl-ai-data-license.yml
created: '2026-10-30'
description: haggl.ai provides performance marketing for agentic commerce, enabling merchants to have sales agents that negotiate personalized offers with shopper agents within defined budgets. The platform integrates with e‑commerce solutions like Shopify Plus and Wix, automating offer creation and handling. It leverages AI-driven negotiation protocols to streamline B2B and B2C transactions, delivering tailored pricing and improving conversion rates.
image: https://www.haggl.ai/brand/exchange-avatar-dark.png
layout: provider
mcp_servers:
- description: haggl.ai provides a hosted MCP server on its own domain. The documented URL is https://www.haggl.ai/api/mcp.
  name: haggl-ai MCP Server
  slug: haggl-ai-mcp-yml
modified: '2026-10-30'
name: haggl-ai
nav: Providers
network: true
overview: 'haggl-ai is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Commerce, Negotiation, Marketing, and Platform.


  haggl-ai''s developer surface includes documentation, API reference, getting-started guide, pricing, engineering blog, support, and 19 more developer resources.'
plans:
- name: haggl-ai Plans Pricing
  plan_count: 2
  slug: haggl-ai-plans-pricing
random_paper: 2
score:
  band: thin
  composite: 30.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.15
      facet: regulatory
      mean: 15.1
      score: 14.1
      weight: 0.15
    base: 30.13
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 29.98
  coverage:
    artifact_dirs: 23
    catalog_earned: 45.0
    catalog_earned_first_party: 8.0
    catalog_gap: 70.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 68.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 44.2
    discoverability: 76.7
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 30.0
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 14.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/haggl-ai/haggl-ai-2026-11-03T133132.png
security:
- kind: authentication
  name: haggl-ai Authentication
  slug: haggl-ai-authentication
  summary_line: 0 schemes
- kind: domain-security
  name: haggl-ai Domain Security
  slug: haggl-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: haggl-ai
tags:
- Artificial Intelligence
- Commerce
- Negotiation
- Marketing
- Platform
website: https://haggl.ai/
---
