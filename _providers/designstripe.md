---
access_model:
  confidence: low
  label: Requires approval
  onboarding: approval
  pricing: unknown
  public: false
  source:
  - rate-limits
  - security
  - '{''url'': ''https://designstripe.com/'', ''status'': 308, ''note'': ''declared website redirects to https://visual.app/ — a different registrable domain (designstripe.com -> visual.app), possible rename or acquisition (probed 2026-09-03, roadmap#169)''}'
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 2.5
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 3
common:
- group: auth
  href: https://artifacts.apis.io/designstripe/security/designstripe-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/designstripe-domain-security.yml
- group: build
  href: https://artifacts.apis.io/designstripe/packages/designstripe-packages.yml
  title: ''
  type: Packages
  url: packages/designstripe-packages.yml
- group: commercial
  href: https://artifacts.apis.io/designstripe/plans/designstripe-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/designstripe-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/designstripe/rate-limits/designstripe-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/designstripe-rate-limits.yml
- group: agent
  href: https://artifacts.apis.io/designstripe/llms/designstripe-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/designstripe-llms.txt
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/DesignStripe
- group: company
  title: ''
  type: Website
  url: https://designstripe.com/
- group: company
  title: Visual (rebrand)
  type: Website
  url: https://visual.app/
- group: company
  title: ''
  type: Blog
  url: https://visual.app/blog
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://visual.app/privacy
- group: operate
  title: ''
  type: Support
  url: https://visual.app/contact
coverage:
  checked: '2026-08-13'
  detail: Visual markets a design-agents API on the homepage ("every agent is an endpoint") but ships no developer surface behind it — /docs, /api and /developers all 404, no docs/developer/api subdomain resolves in DNS, and the only API-shaped host (api.designstripe.com) answers every path with a Google Cloud IAP challenge, while the product itself is reachable only by joining a waitlist.
  evidence:
  - status: 200
    url: https://visual.app/
  - status: 404
    url: https://visual.app/docs
  - status: 404
    url: https://visual.app/developers
  - status: 302
    url: https://api.designstripe.com/
  - status: 404
    url: https://visual.app/.well-known/agent-card.json
  reason: sales-gate
  state: gated
created: '2026-07-17'
description: 'The designstripe.com domain, blog and social handles were acquired by Visual (visual.app) in March 2025. Visual states on its own site that it acquired the marketing assets only and that Designstripe Inc. continues to operate independently, so this is an asset purchase rather than a rebrand. designstripe.com now 308-redirects to visual.app, an AI-first presentation and design-agent product for go-to-market teams — it generates presentations, proposals, QBRs and campaign assets through conversational agents with brand-lock consistency for sales, marketing and customer success. The legacy designstripe illustration marketplace and AI ad-maker have been retired. As of August 2026 the product is waitlist-only and markets an API on its homepage ("every agent is an endpoint... integrate design agents with your existing automation workflows or applications using our API"), but publishes no developer portal, API reference, OpenAPI definition, GraphQL endpoint, MCP server, SDK on any
  package registry, pricing page, or /.well-known discovery document. The one API-shaped host, api.designstripe.com, sits behind Google Cloud Identity-Aware Proxy and answers every request with "Invalid IAP credentials: empty token" while presenting a TLS certificate for an unrelated host. This profile was surfaced as an Insight Partners portfolio lead and enriched by the API Evangelist pipeline.'
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/designstripe.png
layout: provider
modified: '2026-08-13'
name: designstripe
nav: Providers
network: true
overview: 'designstripe is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Consumer, Design, Artificial Intelligence, and Presentations.


  designstripe''s developer surface includes engineering blog, support, and 9 more developer resources.'
plans:
- name: designstripe Plans Pricing
  plan_count: 0
  slug: designstripe-plans-pricing
random_paper: 17
rate_limits:
- limit_count: 0
  name: designstripe Rate Limits
  slug: designstripe-rate-limits
score:
  band: minimal
  composite: 6.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.69
      facet: regulatory
      mean: 17.9
      score: 6.6
      weight: 0.15
    base: 8.54
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 6.85
  coverage:
    artifact_dirs: 12
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 48.2
    operational_transparency: 4.8
  previous_composite: 6.8
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 6.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/designstripe/designstripe-2026-10-11T184707.png
security:
- kind: domain-security
  name: designstripe Domain Security
  slug: designstripe-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: designstripe
tags:
- Company
- Consumer
- Design
- Artificial Intelligence
- Presentations
- Go-To-Market
- Marketing
- Generative AI
- Software-as-a-Service
website: https://designstripe.com/
---
