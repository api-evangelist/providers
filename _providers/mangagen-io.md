---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Paid · Self-serve signup
  onboarding: self-serve
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - scopes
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 24.2
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Remote (streamable HTTP) MCP server that lets Claude, Claude Code and other MCP clients create stories and chapters, review characters and generate reference sheets, plan and draw pages, edit pages, m
  name: MangaGen MCP Server
  slug: mangagen-mcp
artifact_total: 7
common:
- group: commercial
  href: https://artifacts.apis.io/mangagen-io/plans/mangagen-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/mangagen-io-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/mangagen-io/changelog/mangagen-io-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/mangagen-io-changelog.yml
- group: design
  href: https://artifacts.apis.io/mangagen-io/conventions/mangagen-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/mangagen-io-conventions.yml
- group: auth
  href: https://artifacts.apis.io/mangagen-io/authentication/mangagen-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/mangagen-io-authentication.yml
- group: auth
  href: https://artifacts.apis.io/mangagen-io/scopes/mangagen-io-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/mangagen-io-scopes.yml
- group: design
  href: https://artifacts.apis.io/mangagen-io/lifecycle/mangagen-io-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/mangagen-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/mangagen-io/conformance/mangagen-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/mangagen-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/mangagen-io/llms/mangagen-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/mangagen-io-llms.txt
- group: agent
  href: https://artifacts.apis.io/mangagen-io/mcp/mangagen-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/mangagen-io-mcp.yml
- group: agent
  href: https://artifacts.apis.io/mangagen-io/well-known/mangagen-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/mangagen-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/mangagen-io/hosts/mangagen-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/mangagen-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/mangagen-io/integrations/mangagen-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/mangagen-io-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/mangagen-io/vendors/mangagen-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/mangagen-io-vendors.yml
- group: auth
  href: https://artifacts.apis.io/mangagen-io/security/mangagen-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/mangagen-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.mangagen.io/
- group: docs
  title: ''
  type: Documentation
  url: https://www.mangagen.io/guides
- group: start
  title: ''
  type: GettingStarted
  url: https://www.mangagen.io/guides/how-to-make-a-comic
- group: operate
  title: ''
  type: ChangeLog
  url: https://www.mangagen.io/docs
- group: commercial
  title: ''
  type: Pricing
  url: https://www.mangagen.io/pricing
- group: operate
  title: ''
  type: Support
  url: https://www.mangagen.io/contact
- group: agent
  title: ''
  type: LLMsTxt
  url: https://www.mangagen.io/llms.txt
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.mangagen.io/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.mangagen.io/privacy
created: '2026-12-25'
description: 'MangaGen (mangagen.io) is an AI service that turns a pasted story or script into finished manga, comic and webtoon pages: it designs the characters, generates reference sheets, plans panel layouts, draws full pages with dialogue lettered into speech bubbles, and can turn the pages into a voiced anime video. It is paid with one-time credit packs and also works from Claude and other AI assistants through the MangaGen MCP connector, which signs in with Google and lets an assistant create chapters, characters, pages and videos.'
image: https://www.mangagen.io/images/og/mangagen-og.jpg
layout: provider
mcp_servers:
- description: Remote MCP server at api.mangagen.io over streamable HTTP requiring OAuth; 40 tools listed.
  name: MangaGen MCP Server
  slug: mangagen-script-to-manga-comics-and-anime-video
modified: '2026-12-25'
name: MangaGen
nav: Providers
network: true
overview: 'MangaGen is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Generative AI, Manga, and Comics.


  MangaGen''s developer surface includes changelog, authentication, documentation, getting-started guide, pricing, support, and 17 more developer resources.'
plans:
- name: MangaGen Plans Pricing
  plan_count: 5
  slug: mangagen-io-plans-pricing
random_paper: 11
rate_limits:
- limit_count: 0
  name: MangaGen Rate Limits
  slug: mangagen-io-rate-limits
scopes:
- name: MangaGen Scopes
  scope_count: 1
  slug: mangagen-io-scopes
  summary_line: 1 scope
score:
  band: thin
  composite: 31.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.38
      facet: regulatory
      mean: 17.9
      score: 27.1
      weight: 0.15
    base: 29.81
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 31.19
  coverage:
    artifact_dirs: 18
    catalog_earned: 49.0
    catalog_earned_first_party: 12.0
    catalog_gap: 66.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 51.1
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 37.2
    discoverability: 75.0
    operational_transparency: 19.0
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
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 27.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: MangaGen Authentication
  slug: mangagen-io-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: MangaGen Domain Security
  slug: mangagen-io-domain-security
  summary_line: TLSv1.3 · DMARC
slug: mangagen-io
tags:
- Company
- Artificial Intelligence
- Generative AI
- Manga
- Comics
- Anime
- Video Generation
- MCP
website: https://www.mangagen.io/
---
