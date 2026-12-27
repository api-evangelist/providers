---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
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
    mcp_server: false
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
    well_known_catalog: true
  schema_version: '0.2'
  score: 21.1
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: HashScraper API documentation providing endpoints for data extraction.
  name: HashScraper API
  slug: hashscraper-api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/scrapi-ai/well-known/scrapi-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/scrapi-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/scrapi-ai/hosts/scrapi-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/scrapi-ai-hosts.yml
- group: auth
  href: https://artifacts.apis.io/scrapi-ai/security/scrapi-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/scrapi-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://scrapi.ai/
- group: commercial
  title: ''
  type: Pricing
  url: https://pricing.hashscraper.com
- group: commercial
  title: ''
  type: TermsOfService
  url: https://scrapi.ai/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://scrapi.ai/privacy
- group: build
  title: ''
  type: GitHub
  url: https://github.com/bamchi/hashscraper-mcp-server
coverage:
  checked: '2026-11-24'
  detail: API documentation is HTML without a downloadable OpenAPI/AsyncAPI/GraphQL spec.
  evidence:
  - status: 200
    url: https://notice.hashscraper.com/api_docs
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-23'
description: Scrapi AI provides a web scraping API that bypasses anti-bot protections, CAPTCHAs, and JavaScript challenges using the Model Context Protocol (MCP). It offers clean, LLM‑ready content from any protected website, with 500 free credits, 8 years of production experience, and support for residential proxy rotation. The service includes a simple MCP server configuration for tools like Claude and Cursor, and targets developers needing reliable data extraction from complex sites.
layout: provider
modified: '2026-11-23'
name: Scrapi AI
nav: Providers
network: true
overview: 'Scrapi AI is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Web Scraping, Anti-Bot, MCP, and Data Extraction.


  Scrapi AI''s developer surface includes pricing, GitHub presence, and 6 more developer resources.'
random_paper: 9
score:
  band: minimal
  composite: 10.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.01
      facet: regulatory
      mean: 15.1
      score: 15.2
      weight: 0.15
    base: 10.24
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.26
  coverage:
    artifact_dirs: 8
    catalog_earned: 30.0
    catalog_earned_first_party: 0.0
    catalog_gap: 85.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 21.3
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 53.6
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 10.3
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 15.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Scrapi AI Domain Security
  slug: scrapi-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: scrapi-ai
tags:
- Company
- Web Scraping
- Anti-Bot
- MCP
- Data Extraction
website: https://scrapi.ai/
---
