---
access_model:
  confidence: medium
  label: Self-serve signup
  onboarding: self-serve
  pricing: unknown
  public: false
  source:
  - authentication
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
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
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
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
  score: 29.7
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 5
common:
- group: agent
  href: https://artifacts.apis.io/bonsai/mcp/bonsai-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/bonsai-mcp.yml
- group: auth
  href: https://artifacts.apis.io/bonsai/authentication/bonsai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/bonsai-authentication.yml
- group: operate
  href: https://artifacts.apis.io/bonsai/rate-limits/bonsai-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/bonsai-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/bonsai/conventions/bonsai-conventions.yml
  title: ''
  type: Conventions
  url: conventions/bonsai-conventions.yml
- group: design
  href: https://artifacts.apis.io/bonsai/lifecycle/bonsai-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/bonsai-lifecycle.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.hellobonsai.com/
- group: auth
  href: https://artifacts.apis.io/bonsai/security/bonsai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/bonsai-domain-security.yml
- group: auth
  title: ''
  type: TrustCenter
  url: https://trust.hellobonsai.com
- group: docs
  title: ''
  type: Documentation
  url: https://docs.hellobonsai.com/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.hellobonsai.com/pricing
- group: start
  title: ''
  type: SignUp
  url: https://app.hellobonsai.com/users/sign_up
- group: start
  title: ''
  type: Login
  url: https://app.hellobonsai.com/users/sign_in
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.hellobonsai.com/legal/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.hellobonsai.com/legal/privacy
- group: company
  title: ''
  type: Blog
  url: https://www.hellobonsai.com/blog
- group: operate
  title: ''
  type: Support
  url: https://www.hellobonsai.com/support
- group: operate
  title: ''
  type: HelpCenter
  url: https://help.hellobonsai.com/en/
- group: company
  title: ''
  type: Website
  url: https://hellobonsai.com
- group: commercial
  href: https://artifacts.apis.io/bonsai/terms/bonsai-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/bonsai-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/bonsai/privacy/bonsai-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/bonsai-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/bonsai/compliance/bonsai-compliance.yml
  title: ''
  type: Attestations
  url: compliance/bonsai-compliance.yml
- group: other
  href: https://artifacts.apis.io/bonsai/eligibility/bonsai-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/bonsai-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/bonsai/ai-preferences/bonsai-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/bonsai-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/bonsai/data-license/bonsai-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/bonsai-data-license.yml
created: '2026-07-17'
description: Bonsai (hellobonsai.com) is an all-in-one business management platform for service businesses -- freelancers, agencies, and firms -- consolidating client management (CRM, pipeline, proposals, contracts, forms, client portal), project management (tasks, Gantt, time tracking, timesheets, resource planning), and financial management (invoicing, payments, expenses, bookkeeping, rate cards, budgeting and profitability) into one system. Used by 500,000+ small businesses globally. Bonsai exposes its programmatic surface through an official hosted MCP (Model Context Protocol) server at mcp.hellobonsai.com so AI clients (Claude, ChatGPT, Gemini, Cursor, Codex) can act on tasks, projects, deals, contacts, time entries and invoices; a public REST API is documented as forthcoming. Backed by Matrix Partners.
image: https://cdn.prod.website-files.com/635ac9564cc3682ce1536786/673f6d94d320621186b12534_Social%20Meta%20Image%20(1).png
layout: provider
mcp_servers:
- description: Bonsai operates an official hosted/remote MCP (Model Context Protocol) server at https://mcp.hellobonsai.com/mcp, letting AI clients (Claude, Claude Code, Cursor, Codex, ChatGPT, Gemini, Microsoft Cop
  name: Bonsai MCP Server
  slug: bonsai
modified: '2026-07-18'
name: Bonsai
nav: Providers
network: true
overview: 'Bonsai is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, B2B, Business Management, Freelancing, and Agencies.


  Bonsai''s developer surface includes authentication, documentation, pricing, signup flow, engineering blog, support, and 18 more developer resources.'
random_paper: 36
rate_limits:
- limit_count: 1
  name: Bonsai Rate Limits
  slug: bonsai-rate-limits
score:
  band: thin
  composite: 28.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.87
      facet: regulatory
      mean: 15.1
      score: 20.9
      weight: 0.15
    base: 27.16
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 28.03
  coverage:
    artifact_dirs: 18
    catalog_earned: 35.0
    catalog_earned_first_party: 8.0
    catalog_gap: 80.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 27.9
    discoverability: 58.3
    operational_transparency: 26.2
  previous_composite: 28.0
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 20.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/bonsai/bonsai-2026-07-25T203600.png
security:
- kind: authentication
  name: Bonsai Authentication
  slug: bonsai-authentication
  summary_line: oauth2 · 1 scheme
- kind: domain-security
  name: Bonsai Domain Security
  slug: bonsai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Bonsai Trust Center
  slug: bonsai-trust-center
  summary_line: trust center published
slug: bonsai
tags:
- Company
- B2B
- Business Management
- Freelancing
- Agencies
- CRM
- Project Management
- Time Tracking
- Invoicing
- Proposals
- Contracts
- Accounting
- MCP
website: https://hellobonsai.com
---
