---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Self-serve signup
  onboarding: self-serve
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - scopes
  - rate-limits
  - security
  trial: false
  try_now: true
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
api_count: 1
apis:
- description: Remote MCP server that lets Claude, ChatGPT, Codex and other remote-MCP clients send work and source files to Energent for an independent AI audit, returning a report of what is correct, what is wrong
  name: Energent MCP Server
  slug: energent-mcp-server
artifact_total: 7
common:
- group: operate
  href: https://artifacts.apis.io/energent-ai/rate-limits/energent-ai-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/energent-ai-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/energent-ai/plans/energent-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/energent-ai-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/energent-ai/conventions/energent-ai-conventions.yml
  title: ''
  type: Conventions
  url: conventions/energent-ai-conventions.yml
- group: auth
  href: https://artifacts.apis.io/energent-ai/authentication/energent-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/energent-ai-authentication.yml
- group: auth
  href: https://artifacts.apis.io/energent-ai/scopes/energent-ai-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/energent-ai-scopes.yml
- group: design
  href: https://artifacts.apis.io/energent-ai/lifecycle/energent-ai-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/energent-ai-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/energent-ai/conformance/energent-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/energent-ai-conformance.yml
- group: agent
  href: https://artifacts.apis.io/energent-ai/llms/energent-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/energent-ai-llms.txt
- group: auth
  href: https://artifacts.apis.io/energent-ai/well-known/energent-ai-app-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/energent-ai-app-security.txt
- group: agent
  href: https://artifacts.apis.io/energent-ai/well-known/energent-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/energent-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/energent-ai/hosts/energent-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/energent-ai-hosts.yml
- group: build
  href: https://artifacts.apis.io/energent-ai/integrations/energent-ai-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/energent-ai-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/energent-ai/vendors/energent-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/energent-ai-vendors.yml
- group: auth
  href: https://artifacts.apis.io/energent-ai/security/energent-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/energent-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.energent.ai/en
- group: docs
  title: ''
  type: Documentation
  url: https://www.energent.ai/en/docs/mcp
- group: company
  title: ''
  type: Blog
  url: https://www.energent.ai/en/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://www.energent.ai/en/pricing
- group: start
  title: ''
  type: SignUp
  url: https://app.energent.ai/
- group: company
  title: ''
  type: About
  url: https://www.energent.ai/en/company
- group: operate
  title: ''
  type: Contact
  url: https://www.energent.ai/en/book-a-demo
- group: auth
  title: ''
  type: Security
  url: https://www.energent.ai/en/resources/security
- group: auth
  title: ''
  type: TrustCenter
  url: https://trust.energent.ai/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.energent.ai/en/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.energent.ai/en/terms-and-conditions
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/energent-ai/
- group: company
  title: ''
  type: Twitter
  url: https://x.com/energentai
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/@energentai
created: '2026-12-15'
description: Energent.ai (Energent AI, a Y Combinator-backed company) builds an autonomous AI quality-control and data-analysis workspace for complex, source-heavy work. It analyzes spreadsheets, PDFs, scans, images, documents, web pages and technical 2D/3D engineering files in plain language, produces reviewable deliverables such as charts, reports and structured data, and runs an independent AI auditor that re-derives AI-generated outputs against their source documents and flags hallucinations with an evidence trail. Energent is also available inside Claude, ChatGPT and Codex through its MCP server.
image: https://www.energent.ai/images/social/main-pages.png
layout: provider
mcp_servers:
- description: ''
  name: Energent.ai MCP Server
  slug: mcp
modified: '2026-12-15'
name: Energent.ai
nav: Providers
network: true
overview: 'Energent.ai is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, AI Agents, Data Analysis, and Document Extraction.


  Energent.ai''s developer surface includes authentication, documentation, engineering blog, pricing, signup flow, YouTube channel, and 22 more developer resources.'
plans:
- name: Energent.ai Plans Pricing
  plan_count: 4
  slug: energent-ai-plans-pricing
random_paper: 23
rate_limits:
- limit_count: 5
  name: Energent.ai Rate Limits
  slug: energent-ai-rate-limits
scopes:
- name: Energent.ai Scopes
  scope_count: 2
  slug: energent-ai-scopes
  summary_line: 2 scopes
score:
  band: thin
  composite: 37.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.49
      facet: regulatory
      mean: 15.1
      score: 38.4
      weight: 0.15
    base: 33.92
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 37.41
  coverage:
    artifact_dirs: 17
    catalog_earned: 61.0
    catalog_earned_first_party: 24.0
    catalog_gap: 54.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 9.2
  facets:
    access_clarity: 68.1
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 23.3
    discoverability: 85.0
    operational_transparency: 38.1
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 28.2
  provenance:
    conformance: first-party
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 38.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: rising
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Energent.ai Authentication
  slug: energent-ai-authentication
  summary_line: oauth2 · 1 scheme
- kind: domain-security
  name: Energent.ai Domain Security
  slug: energent-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: energent-ai
tags:
- Company
- Artificial Intelligence
- AI Agents
- Data Analysis
- Document Extraction
- Quality Control
- Spreadsheets
- MCP
website: https://www.energent.ai/en
---
