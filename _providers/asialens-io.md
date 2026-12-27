---
access_model:
  confidence: medium
  label: Free
  onboarding: unknown
  pricing: free
  public: false
  source:
  - plans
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
    auth_clarity: open
    cli: na
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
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
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 15.1
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: Read-only remote MCP server (streamable HTTP, no account) that lets AI assistants search Asia Lens articles, read an article, get the daily digest or weekly recap, follow a company or topic, list sect
  name: Asia Lens MCP Server
  slug: asialens-mcp-server
- description: Public JSON feed of the latest Asia Lens articles, dated and sourced, each with a url_markdown link to a plain-text markdown version of the article, alongside an RSS feed of recent articles. Documente
  name: Asia Lens Articles Feed
  slug: asialens-articles-feed
artifact_total: 7
common:
- group: commercial
  href: https://artifacts.apis.io/asialens-io/plans/asialens-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/asialens-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/asialens-io/conventions/asialens-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/asialens-io-conventions.yml
- group: auth
  href: https://artifacts.apis.io/asialens-io/authentication/asialens-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/asialens-io-authentication.yml
- group: agent
  href: https://artifacts.apis.io/asialens-io/llms/asialens-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/asialens-io-llms.txt
- group: agent
  href: https://artifacts.apis.io/asialens-io/mcp/asialens-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/asialens-io-mcp.yml
- group: other
  href: https://artifacts.apis.io/asialens-io/hosts/asialens-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/asialens-io-hosts.yml
- group: other
  href: https://artifacts.apis.io/asialens-io/vendors/asialens-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/asialens-io-vendors.yml
- group: company
  title: ''
  type: Website
  url: https://asialens.io/
- group: docs
  title: ''
  type: Documentation
  url: https://asialens.io/connecter-claude
- group: commercial
  title: ''
  type: TermsOfService
  url: https://asialens.io/en/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://asialens.io/politique-de-confidentialite
- group: operate
  title: ''
  type: Support
  url: https://asialens.io/contact
- group: company
  title: ''
  type: About
  url: https://asialens.io/en/about
- group: auth
  href: https://artifacts.apis.io/asialens-io/security/asialens-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/asialens-io-domain-security.yml
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://asialens.io/en/privacy
- group: other
  title: ''
  type: AITransparency
  url: https://asialens.io/methode
created: '2026-12-24'
description: Asia Lens is an independent French-language news and analysis publication, with an English edition, covering the economy, markets, companies, strategic technology (semiconductors, AI) and geopolitics of Asia-Pacific, published by Lumyo Studio. For AI agents it runs a free, account-free, read-only remote MCP server at asialens.io/mcp (article search, daily and weekly digests, company files, comparisons, sourced figures, sector overviews) alongside a public JSON article feed, per-article markdown, RSS and an llms.txt index.
image: https://asialens.io/og.png
layout: provider
mcp_servers:
- description: Remote MCP server at asialens.io over streamable HTTP; 11 tools listed.
  name: Asia Lens MCP server
  slug: asialens
modified: '2026-12-24'
name: Asia Lens
nav: Providers
network: true
overview: 'Asia Lens is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, News, Media, Asia Pacific, and Geopolitics.


  Asia Lens'' developer surface includes authentication, documentation, support, and 13 more developer resources.'
plans:
- name: Asia Lens Plans Pricing
  plan_count: 1
  slug: asialens-io-plans-pricing
random_paper: 29
rate_limits:
- limit_count: 0
  name: Asia Lens Rate Limits
  slug: asialens-io-rate-limits
score:
  band: emerging
  composite: 20.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.57
      facet: regulatory
      mean: 15.1
      score: 18.9
      weight: 0.15
    base: 19.42
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 19.99
  coverage:
    artifact_dirs: 12
    catalog_earned: 45.0
    catalog_earned_first_party: 8.0
    catalog_gap: 70.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 34.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 25.6
    discoverability: 75.0
    operational_transparency: 0.0
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 18.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Asia Lens Authentication
  slug: asialens-io-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Asia Lens Domain Security
  slug: asialens-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: asialens-io
tags:
- Company
- News
- Media
- Asia Pacific
- Geopolitics
- Economy
- Semiconductors
- MCP
- Read Only
website: https://asialens.io/
---
