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
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: documented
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
  score: 11.1
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: 'Public remote MCP (Model Context Protocol) server for CoreWise over Streamable HTTP (JSON-RPC 2.0 over POST) at https://corewise.video/mcp. Documented tools: search_public_extractions (no key), get_ex'
  name: CoreWise MCP Server
  slug: corewise-mcp-server
artifact_total: 6
common:
- group: build
  href: https://artifacts.apis.io/corewise-video/integrations/corewise-video-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/corewise-video-integration-edges.yml
- group: operate
  href: https://artifacts.apis.io/corewise-video/rate-limits/corewise-video-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/corewise-video-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/corewise-video/plans/corewise-video-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/corewise-video-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/corewise-video/conventions/corewise-video-conventions.yml
  title: ''
  type: Conventions
  url: conventions/corewise-video-conventions.yml
- group: auth
  href: https://artifacts.apis.io/corewise-video/authentication/corewise-video-authentication.yml
  title: ''
  type: Authentication
  url: authentication/corewise-video-authentication.yml
- group: design
  href: https://artifacts.apis.io/corewise-video/errors/corewise-video-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/corewise-video-error-codes.yml
- group: design
  href: https://artifacts.apis.io/corewise-video/errors/corewise-video-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/corewise-video-problem-types.yml
- group: agent
  href: https://artifacts.apis.io/corewise-video/llms/corewise-video-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/corewise-video-llms.txt
- group: agent
  href: https://artifacts.apis.io/corewise-video/mcp/corewise-video-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/corewise-video-mcp.yml
- group: other
  href: https://artifacts.apis.io/corewise-video/hosts/corewise-video-hosts.yml
  title: ''
  type: Hosts
  url: hosts/corewise-video-hosts.yml
- group: docs
  title: ''
  type: APIReference
  url: https://corewise.video/docs/reference
- group: auth
  href: https://artifacts.apis.io/corewise-video/security/corewise-video-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/corewise-video-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://corewise.video/
- group: company
  title: ''
  type: About
  url: https://corewise.video/about
- group: docs
  title: ''
  type: Documentation
  url: https://corewise.video/docs
- group: start
  title: ''
  type: GettingStarted
  url: https://corewise.video/docs/getting-started
- group: company
  title: ''
  type: Blog
  url: https://corewise.video/blog
- group: operate
  title: ''
  type: ChangeLog
  url: https://corewise.video/dev-log
- group: commercial
  title: ''
  type: Pricing
  url: https://corewise.video/coreplus
- group: agent
  title: ''
  type: LLMsTxt
  url: https://corewise.video/llms.txt
- group: commercial
  title: ''
  type: TermsOfService
  url: https://corewise.video/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://corewise.video/privacy
- group: commercial
  href: https://artifacts.apis.io/corewise-video/terms/corewise-video-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/corewise-video-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/corewise-video/privacy/corewise-video-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/corewise-video-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/corewise-video/eligibility/corewise-video-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/corewise-video-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/corewise-video/ai-preferences/corewise-video-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/corewise-video-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/corewise-video/data-license/corewise-video-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/corewise-video-data-license.yml
created: '2026-11-04'
description: CoreWise (corewise.video) is an AI-powered knowledge synthesis platform that extracts actionable wisdom from YouTube videos, podcasts, articles and PDFs, cross-validating insights across multiple AI models (Claude, Gemini, ChatGPT and others). It offers multi-model chat, a Model Council, Deep Research reports, Q&A on extractions, a private library, exports (PDF, Markdown, Notion, ePub, audio), Chrome and Firefox browser extensions, and a CORE+ membership ($3/month or $20/year). CoreWise also exposes a public MCP (Model Context Protocol) server at https://corewise.video/mcp so AI agents can search public extractions and, with an API key, fetch extractions, transcripts and start new extractions. The service is operated by an independent developer based in the Commonwealth of Virginia, United States (support@corewise.video).
image: https://corewise.video/opengraph.jpg
layout: provider
mcp_servers:
- description: Official public remote MCP server operated by CoreWise. Tool list below was returned live by tools/list on 2026-11-04 (unauthenticated) and matches the tool table on the provider docs page.
  name: CoreWise MCP Server
  slug: corewise-mcp-server
modified: '2026-11-04'
name: CoreWise
nav: Providers
network: true
overview: 'CoreWise is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Video Summarization, Knowledge Management, and Research.


  CoreWise''s developer surface includes authentication, API reference, documentation, getting-started guide, engineering blog, changelog, pricing, and 20 more developer resources.'
plans:
- name: CoreWise Plans Pricing
  plan_count: 3
  slug: corewise-video-plans-pricing
random_paper: 5
rate_limits:
- limit_count: 4
  name: CoreWise Rate Limits
  slug: corewise-video-rate-limits
score:
  band: thin
  composite: 33.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.16
      facet: regulatory
      mean: 15.1
      score: 16.2
      weight: 0.15
    base: 32.8
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 32.96
  coverage:
    artifact_dirs: 20
    catalog_earned: 61.0
    catalog_earned_first_party: 24.0
    catalog_gap: 54.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 66.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 32.6
    discoverability: 75.0
    operational_transparency: 42.9
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 33.0
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 16.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: CoreWise Authentication
  slug: corewise-video-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: CoreWise Domain Security
  slug: corewise-video-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: corewise-video
tags:
- Company
- Artificial Intelligence
- Video Summarization
- Knowledge Management
- Research
- MCP
- Content Extraction
website: https://corewise.video/
---
