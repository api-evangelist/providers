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
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 8.3
  scored_at: '2026-12-26'
api_count: 3
apis:
- description: 'Remote streamable-HTTP MCP server for AI influencer search on TikTok, Instagram and YouTube (registry name ai.deinai/creator-skill). Requires a Bearer MCP JWT created from a signed-in Deinai account; '
  name: DeiNai Creator SKILL MCP Server
  slug: creator-skill-mcp
- description: Standalone Creator SKILL service (SKILL-02) with its own accounts, wallet and billing, exposing an MCP server for influencer search plus a REST API under /api/v1 (search, locations, wallet, recharge a
  name: DeiNai Creator SKILL v2
  slug: creator-skill-v2
- description: Creator data API described on the DeiNai developer page as a Discovery API (semantic creator search, audience demographics, fraud and authenticity scoring, brand affinity) and a Campaign API (outreach
  name: DeiNai Creator Data API
  slug: creator-data-api
artifact_total: 8
common:
- group: operate
  href: https://artifacts.apis.io/deinai-ai/rate-limits/deinai-ai-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/deinai-ai-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/deinai-ai/plans/deinai-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/deinai-ai-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/deinai-ai/changelog/deinai-ai-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/deinai-ai-changelog.yml
- group: auth
  href: https://artifacts.apis.io/deinai-ai/authentication/deinai-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/deinai-ai-authentication.yml
- group: other
  href: https://artifacts.apis.io/deinai-ai/hosts/deinai-ai-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/deinai-ai-hosts.yml
- group: build
  href: https://artifacts.apis.io/deinai-ai/integrations/deinai-ai-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/deinai-ai-integration-edges.yml
- group: build
  href: https://artifacts.apis.io/deinai-ai/packages/deinai-ai-packages.yml
  title: ''
  type: SDKs
  url: packages/deinai-ai-packages.yml
- group: build
  href: https://artifacts.apis.io/deinai-ai/packages/deinai-ai-packages.yml
  title: ''
  type: Packages
  url: packages/deinai-ai-packages.yml
- group: auth
  href: https://artifacts.apis.io/deinai-ai/security/deinai-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/deinai-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://deinai.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://deinai.ai/docs
- group: start
  title: ''
  type: DeveloperPortal
  url: https://deinai.ai/api-docs
- group: commercial
  title: ''
  type: Pricing
  url: https://deinai.ai/pricing
- group: operate
  title: ''
  type: ChangeLog
  url: https://deinai.ai/changelog
- group: operate
  title: ''
  type: HelpCenter
  url: https://deinai.ai/help
- group: company
  title: ''
  type: Blog
  url: https://deinai.ai/blog
- group: commercial
  title: ''
  type: TermsOfService
  url: https://deinai.ai/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://deinai.ai/privacy
- group: company
  title: ''
  type: Partners
  url: https://deinai.ai/partners
- group: company
  title: ''
  type: About
  url: https://deinai.ai/about
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/109342909/
- group: other
  title: ''
  type: X
  url: https://x.com/dei_nai
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/@DeiNai
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/deinai
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://deinai.ai/privacy
created: '2026-12-24'
description: DeiNai (Deinai Technology Limited, Hong Kong) builds an AI agent for influencer marketing that discovers creators on TikTok, Instagram and YouTube, drafts and sends outreach, negotiates within a brief's budget and handles contracts and payouts. Developers reach it through Creator SKILL, an authenticated MCP server for AI influencer search published in the official MCP registry (hosted at deinai.ai/mcp with a PyPI stdio bridge, plus a standalone v2 service at skill.deinai.ai), and through a Creator Data API whose marketing page documents Discovery and Campaign APIs at api.deinai.ai/v2.
layout: provider
mcp_servers:
- description: Remote MCP server at deinai.ai over streamable HTTP requiring an API key; 3 tools listed.
  name: DeiNai MCP Server
  slug: ai-deinai-creator-skill
modified: '2026-12-24'
name: DeiNai
nav: Providers
network: true
overview: 'DeiNai is listed with 3 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Influencer Marketing, Creator Economy, AI Agents, and MCP.


  DeiNai''s developer surface includes changelog, authentication, documentation, pricing, engineering blog, YouTube channel, and 19 more developer resources.'
plans:
- name: DeiNai Plans Pricing
  plan_count: 5
  slug: deinai-ai-plans-pricing
random_paper: 25
rate_limits:
- limit_count: 2
  name: DeiNai Rate Limits
  slug: deinai-ai-rate-limits
score:
  band: thin
  composite: 31.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.74
      facet: regulatory
      mean: 15.1
      score: 20.0
      weight: 0.15
    base: 31.01
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 31.75
  coverage:
    artifact_dirs: 13
    catalog_earned: 58.0
    catalog_earned_first_party: 20.0
    catalog_gap: 57.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 51.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 44.2
    discoverability: 70.0
    operational_transparency: 38.1
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 20.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: DeiNai Authentication
  slug: deinai-ai-authentication
  summary_line: 3 schemes
- kind: domain-security
  name: DeiNai Domain Security
  slug: deinai-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: deinai-ai
tags:
- Company
- Influencer Marketing
- Creator Economy
- AI Agents
- MCP
- Social Media
- Marketing
website: https://deinai.ai/
---
