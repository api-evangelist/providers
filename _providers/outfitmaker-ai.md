---
access_model:
  confidence: low
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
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
    well_known_catalog: false
  schema_version: '0.2'
  score: 18.3
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: commercial
  href: https://artifacts.apis.io/outfitmaker-ai/plans/outfitmaker-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/outfitmaker-ai-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/outfitmaker-ai/llms/outfitmaker-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/outfitmaker-ai-llms.txt
- group: agent
  href: https://artifacts.apis.io/outfitmaker-ai/well-known/outfitmaker-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/outfitmaker-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/outfitmaker-ai/hosts/outfitmaker-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/outfitmaker-ai-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://outfitmaker.ai/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://outfitmaker.ai/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://outfitmaker.ai/pricing
- group: company
  title: ''
  type: Blog
  url: https://outfitmaker.ai/blog
- group: auth
  href: https://artifacts.apis.io/outfitmaker-ai/security/outfitmaker-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/outfitmaker-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://outfitmaker.ai/
coverage:
  detail: The provider's documentation pages are public but no OpenAPI, AsyncAPI, GraphQL, or other machine‑readable contract is published.
  evidence:
  - status: 200
    url: https://outfitmaker.ai/mcp
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-20'
description: Outfit AI provides a free AI-powered outfit maker and creator that styles full looks based on your existing wardrobe, current weather, and plans. Users can pick outfits in seconds on the web without installing anything. The service is free to start and aims to simplify daily dressing decisions with intelligent recommendations.
image: https://outfitmaker.ai/social-preview.png
layout: provider
modified: '2026-11-20'
name: Outfit AI
nav: Providers
network: true
overview: 'Outfit AI is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Fashion, Outfit, Free, and Web.


  Outfit AI''s developer surface includes pricing, engineering blog, and 8 more developer resources.'
plans:
- name: Outfit AI Plans Pricing
  plan_count: 2
  slug: outfitmaker-ai-plans-pricing
random_paper: 2
score:
  band: emerging
  composite: 14.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.01
      facet: regulatory
      mean: 15.1
      score: 15.2
      weight: 0.15
    base: 14.52
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.54
  coverage:
    artifact_dirs: 11
    catalog_earned: 35.0
    catalog_earned_first_party: 8.0
    catalog_gap: 80.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 55.4
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 14.5
  provenance:
    mcp: unknown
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
  name: Outfit AI Domain Security
  slug: outfitmaker-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: outfitmaker-ai
tags:
- Artificial Intelligence
- Fashion
- Outfit
- Free
- Web
website: https://outfitmaker.ai/
---
