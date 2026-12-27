---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Open access
  onboarding: open
  pricing: freemium
  public: true
  source:
  - plans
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
    cli: na
    consent_identity: false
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
  score: 7.2
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Free, stateless remote MCP server (Streamable HTTP, no auth) that drafts personalized song lyrics, title, BPM and style tags and returns a prefilled Moozyk deep link, lists the available music styles,
  name: Moozyk MCP Server
  slug: moozyk-mcp-server
artifact_total: 5
common:
- group: operate
  href: https://artifacts.apis.io/moozyk-io/rate-limits/moozyk-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/moozyk-io-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/moozyk-io/plans/moozyk-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/moozyk-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/moozyk-io/conventions/moozyk-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/moozyk-io-conventions.yml
- group: agent
  href: https://artifacts.apis.io/moozyk-io/llms/moozyk-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/moozyk-io-llms.txt
- group: agent
  href: https://artifacts.apis.io/moozyk-io/mcp/moozyk-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/moozyk-io-mcp.yml
- group: other
  href: https://artifacts.apis.io/moozyk-io/hosts/moozyk-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/moozyk-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/moozyk-io/integrations/moozyk-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/moozyk-io-integration-edges.yml
- group: auth
  href: https://artifacts.apis.io/moozyk-io/security/moozyk-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/moozyk-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://moozyk.io/
- group: company
  title: ''
  type: Blog
  url: https://moozyk.io/blog
- group: commercial
  title: ''
  type: TermsOfService
  url: https://moozyk.io/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://moozyk.io/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://moozyk.io/pro
- group: docs
  title: ''
  type: Documentation
  url: https://moozyk.io/apps
- group: other
  title: ''
  type: AITransparency
  url: https://moozyk.io/terms
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://moozyk.io/privacy
- group: other
  title: ''
  type: NoticeAndAction
  url: https://moozyk.io/dmca
created: '2026-12-25'
description: Moozyk is a free AI song generator at moozyk.io for personalized birthday, roast, love and holiday songs that put a recipient's name and inside jokes into the chorus, with no signup, watermark-free MP3 downloads and 9:16 lyric videos in six languages. Its developer surface is a free, unauthenticated remote MCP server (Streamable HTTP at https://moozyk.io/mcp, listed in the official MCP Registry as io.moozyk/moozyk) that drafts song lyrics, lists music styles and fetches public songs for ChatGPT, Claude and other MCP clients, plus prefill deep links documented in llms.txt.
image: https://moozyk.io/opengraph-image?b3dff132275918a4
layout: provider
mcp_servers:
- description: Remote MCP server at moozyk.io over streamable HTTP; 3 tools listed.
  name: Moozyk MCP Server
  slug: moozyk
modified: '2026-12-25'
name: Moozyk
nav: Providers
network: true
overview: 'Moozyk is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Music, Generative AI, and Songs.


  Moozyk''s developer surface includes engineering blog, pricing, documentation, and 14 more developer resources.'
plans:
- name: Moozyk Plans Pricing
  plan_count: 3
  slug: moozyk-io-plans-pricing
random_paper: 22
rate_limits:
- limit_count: 2
  name: Moozyk Rate Limits
  slug: moozyk-io-rate-limits
score:
  band: emerging
  composite: 22.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.21
      facet: regulatory
      mean: 17.9
      score: 19.3
      weight: 0.15
    base: 22.51
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 22.72
  coverage:
    artifact_dirs: 11
    catalog_earned: 57.0
    catalog_earned_first_party: 20.0
    catalog_gap: 58.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 51.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 11.6
    discoverability: 75.0
    operational_transparency: 19.0
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 19.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Moozyk Domain Security
  slug: moozyk-io-domain-security
  summary_line: TLSv1.3 · HSTS
slug: moozyk-io
tags:
- Company
- Artificial Intelligence
- Music
- Generative AI
- Songs
- MCP
- Audio
website: https://moozyk.io/
---
