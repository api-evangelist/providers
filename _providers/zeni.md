---
access_model:
  confidence: low
  label: Self-serve signup
  onboarding: self-serve
  pricing: unknown
  public: false
  source:
  - authentication
  - security
  trial: false
  try_now: false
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
    error_semantics: false
    event_surface_described: false
    idempotency: false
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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 26.8
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 4
common:
- group: company
  title: ''
  type: Website
  url: https://zeni.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://www.zeni.ai/product/zeni-mcp
- group: commercial
  title: ''
  type: Pricing
  url: https://www.zeni.ai/pricing
- group: company
  title: ''
  type: Blog
  url: https://www.zeni.ai/blog
- group: start
  title: ''
  type: Login
  url: https://app.zeni.ai/
- group: start
  title: ''
  type: SignUp
  url: https://www.zeni.ai/demo/request
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.zeni.ai/legal/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.zeni.ai/legal/privacy-policy
- group: auth
  title: ''
  type: Security
  url: https://www.zeni.ai/security
- group: auth
  title: ''
  type: Compliance
  url: https://www.zeni.ai/security
- group: auth
  href: https://artifacts.apis.io/zeni/security/zeni-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/zeni-trust-center.yml
- group: agent
  href: https://artifacts.apis.io/zeni/mcp/zeni-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/zeni-mcp.yml
- group: agent
  href: https://artifacts.apis.io/zeni/well-known/zeni-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/zeni-well-known.yml
- group: agent
  href: https://artifacts.apis.io/zeni/llms/zeni-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/zeni-llms.txt
- group: auth
  href: https://artifacts.apis.io/zeni/authentication/zeni-authentication.yml
  title: ''
  type: Authentication
  url: authentication/zeni-authentication.yml
- group: design
  href: https://artifacts.apis.io/zeni/conformance/zeni-conformance.yml
  title: ''
  type: Conformance
  url: conformance/zeni-conformance.yml
- group: auth
  href: https://artifacts.apis.io/zeni/security/zeni-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/zeni-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/zeni/terms/zeni-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/zeni-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/zeni/privacy/zeni-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/zeni-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/zeni/compliance/zeni-compliance.yml
  title: ''
  type: Attestations
  url: compliance/zeni-compliance.yml
- group: other
  href: https://artifacts.apis.io/zeni/eligibility/zeni-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/zeni-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/zeni/ai-preferences/zeni-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/zeni-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/zeni/data-license/zeni-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/zeni-data-license.yml
created: '2026-07-17'
description: Zeni is an AI-powered bookkeeping and finance platform for startups and growing businesses, combining machine-learning automation with a dedicated human finance team. It connects to bank accounts, credit cards, payment platforms, and accounting systems to automatically capture and categorize transactions, reconcile accounts, and produce real-time financial dashboards and reports. Alongside AI bookkeeping, Zeni offers bill pay, employee reimbursements, business checking accounts and credit cards, payroll, tax accounting, and fractional CFO services. Zeni also ships a hosted, read-only MCP (Model Context Protocol) server that lets AI assistants such as Claude, OpenAI Codex, and Google Antigravity securely read a company's live Zeni financials via OAuth. The company reports managing more than $20B in transactions annually.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/zeni.png
layout: provider
mcp_servers:
- description: 'Zeni MCP is a hosted, remote Model Context Protocol server that lets AI assistants (Claude, OpenAI Codex, Google Antigravity) read a company''s live Zeni financials. It exposes ~20 read-only tools and '
  name: Zeni MCP Server
  slug: zeni-mcp-server
modified: '2026-07-21'
name: Zeni
nav: Providers
network: true
overview: 'Zeni is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Fintech, Bookkeeping, Accounting, and Financial Operations.


  Zeni''s developer surface includes documentation, pricing, engineering blog, signup flow, authentication, and 18 more developer resources.'
random_paper: 38
score:
  band: thin
  composite: 29.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.4
      facet: regulatory
      mean: 15.1
      score: 31.1
      weight: 0.15
    base: 27.53
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 29.93
  coverage:
    artifact_dirs: 16
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 68.1
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 23.3
    discoverability: 58.3
    operational_transparency: 9.5
  previous_composite: 29.9
  provenance:
    conformance: first-party
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 31.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/zeni/zeni-2026-09-02T171607.png
security:
- kind: authentication
  name: Zeni Authentication
  slug: zeni-authentication
  summary_line: oauth2 · 1 scheme
- kind: domain-security
  name: Zeni Domain Security
  slug: zeni-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: trust-center
  name: Zeni Trust Center
  slug: zeni-trust-center
  summary_line: SOC 2 Type II
slug: zeni
tags:
- Company
- Fintech
- Bookkeeping
- Accounting
- Financial Operations
- Startups
- MCP
- AI Agents
website: https://zeni.ai/
---
