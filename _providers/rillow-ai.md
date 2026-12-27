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
    auth_clarity: false
    cli: na
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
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
  score: 8.0
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Keyword research, Google's top 10 pages, a content plan and daily rank tracking for your AI agent
  name: Rillow MCP
  slug: rillow-mcp
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/rillow-ai/well-known/rillow-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/rillow-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/rillow-ai/hosts/rillow-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/rillow-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/rillow-ai/vendors/rillow-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/rillow-ai-vendors.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/davit-khaburdzania
- group: auth
  href: https://artifacts.apis.io/rillow-ai/security/rillow-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/rillow-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://rillow.ai/
- group: docs
  title: ''
  type: APIReference
  url: https://rillow.ai/seo-mcp-server
- group: operate
  title: ''
  type: Support
  url: https://rillow.ai/contact
- group: company
  title: ''
  type: Blog
  url: https://rillow.ai/blog
- group: commercial
  title: ''
  type: TermsOfService
  url: https://rillow.ai/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://rillow.ai/privacy
coverage:
  checked: '2026-11-23'
  detail: MCP endpoint requires authentication, redirecting to /auth/login
  evidence:
  - status: 307
    url: https://rillow.ai/mcp/openapi.yaml
  reason: auth-required
  state: gated
created: '2026-11-23'
description: Rillow is an AI-powered SEO agent that integrates with Claude Code, Codex, and other AI models to provide keyword research, content planning, competitor analysis, and rank tracking. Founded by two engineers from Georgia, Davit Khaburdzania and Irakli Lekishvili, Rillow aims to empower solo founders with AI-driven SEO tools through a single MCP connection. The platform offers features such as AI overview checker, domain rating, keyword clustering, meta description generation, CTR calculator, and slug generation, all accessible via a web interface.
image: https://rillow.ai/opengraph-image-1jdwle.png?opengraph-image.567d4b31.png
layout: provider
modified: '2026-11-23'
name: Rillow
nav: Providers
network: true
overview: 'Rillow is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, SEO, Marketing, Claude, and Startups.


  Rillow''s developer surface includes API reference, support, engineering blog, and 8 more developer resources.'
random_paper: 32
score:
  band: emerging
  composite: 13.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.91
      facet: regulatory
      mean: 15.1
      score: 9.0
      weight: 0.15
    base: 14.5
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.59
  coverage:
    artifact_dirs: 9
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 14.0
    discoverability: 76.8
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 13.6
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 9.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Rillow Domain Security
  slug: rillow-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: rillow-ai
tags:
- Artificial Intelligence
- SEO
- Marketing
- Claude
- Startups
website: https://rillow.ai/
---
