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
  band: human-only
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
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 0.0
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: auth
  href: https://artifacts.apis.io/conteller/security/conteller-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/conteller-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://conteller.com
coverage:
  checked: '2026-08-10'
  detail: Conteller's entire web presence is offline — conteller.com answers HTTP 402 "Payment required / DEPLOYMENT_DISABLED" from Vercel on every path including the root and all /.well-known/* probes, blog.conteller.com returns Cloudflare error 1014 and admin.conteller.com a 522, and the Internet Archive has no successful capture after 2025-07-16.
  evidence:
  - status: 402
    url: https://conteller.com/
  - status: 402
    url: https://conteller.com/.well-known/agent-card.json
  - status: 402
    url: https://conteller.com/openapi.json
  - status: 403
    url: https://blog.conteller.com/
  - status: 522
    url: https://admin.conteller.com/
  reason: defunct
  state: none
created: '2026-07-17'
description: 'Conteller is a user-generated content (UGC) marketplace where brands pay for authentic media directly from their own customers and everyday, non-famous creators. Brands publish media briefs and the platform lets creators capture, submit, and store photos, videos, and TikTok-style content, then handles paying those creators for approved submissions. A Mexican/Spanish startup (Madrid) selected for Batch 19 of 500 Global''s Somos Lucha accelerator program in Latin America, Conteller has run pilots spanning roughly 1,400 creators and a dozen brands. It was added to the API Evangelist network as a portfolio lead of 500 Global. The public site is no longer serving: conteller.com and www.conteller.com both return HTTP 402 "Payment required / DEPLOYMENT_DISABLED" from Vercel on every path, the blog subdomain returns a Cloudflare 1014 and the admin subdomain a 522, and the Internet Archive holds no successful capture of the site after 2025-07-16. No public developer portal, API, documentation,
  OpenAPI, GraphQL, MCP or agent-card surface has ever been found for Conteller, and its GitHub organization publishes no repositories.'
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/conteller.png
layout: provider
modified: '2026-08-10'
name: Conteller
nav: Providers
network: true
overview: Conteller is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, User Generated Content, Content Marketing, Creator Economy, and Marketing.
random_paper: 8
score:
  band: minimal
  composite: 2.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.1
      facet: regulatory
      mean: 15.1
      score: 1.1
      weight: 0.15
    base: 4.82
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 2.72
  coverage:
    artifact_dirs: 5
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 2.7
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 1.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/conteller/conteller-2026-10-11T184521.png
security:
- kind: domain-security
  name: Conteller Domain Security
  slug: conteller-domain-security
  summary_line: TLSv1.3 · DMARC
slug: conteller
tags:
- Company
- User Generated Content
- Content Marketing
- Creator Economy
- Marketing
- Media
website: https://conteller.com
---
