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
    mcp_server: false
    mcp_tool_quality: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
    oss_agent_tooling: na
    pagination_ratio: na
    protected_resource_metadata: false
    rate_limit_signal: false
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 0.0
  scored_at: '2026-12-12'
api_count: 0
artifact_total: 2
common:
- group: commercial
  href: https://artifacts.apis.io/flair/plans/flair-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/flair-plans-pricing.yml
- group: other
  href: https://artifacts.apis.io/flair/hosts/flair-hosts.yml
  title: ''
  type: Hosts
  url: hosts/flair-hosts.yml
- group: other
  href: https://artifacts.apis.io/flair/vendors/flair-vendors.yml
  title: ''
  type: Vendors
  url: vendors/flair-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://flair.ai/terms-of-service
- group: commercial
  title: ''
  type: Pricing
  url: https://flair.ai/pricing
- group: company
  title: ''
  type: Blog
  url: https://flair.ai/resources/blog
- group: auth
  href: https://artifacts.apis.io/flair/security/flair-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/flair-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://flair.ai
coverage:
  detail: the company publishes no developer documentation host and no machine-readable contract on its own domain
  evidence:
  - status: 200
    url: https://flair.ai
  - status: 200
    url: https://www.nasdaqprivatemarket.com/
  reason: no-developer-program
  state: none
created: '2026-12-02'
description: Flair.ai provides an AI-powered platform for creating studio-quality product photos, videos, and marketing assets in seconds. Users can generate realistic e‑commerce images, edit product photos, and produce AI‑enhanced videos without a photoshoot. The service offers bulk content generation, on‑model photography, and AI‑driven marketing tools for brands and retailers, with free trials and tiered pricing plans.
image: https://flair.ai/cdn-cgi/imagedelivery/i1XPW6iC_chU01_6tBPo8Q/27e80a51-e8fc-4197-4a9a-9d422bf1a200/public
layout: provider
modified: '2026-12-02'
name: Flair.ai
nav: Providers
network: true
overview: 'Flair.ai is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include AI product photography, Brand asset management, Human model generation, and Advertising creative.


  Flair.ai''s developer surface includes pricing, engineering blog, and 6 more developer resources.'
plans:
- name: Flair.ai Plans Pricing
  plan_count: 5
  slug: flair-plans-pricing
random_paper: 22
score:
  band: emerging
  composite: 11.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.68
      facet: regulatory
      mean: 15.1
      score: 3.9
      weight: 0.15
    base: 12.91
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.23
  coverage:
    artifact_dirs: 11
    catalog_earned: 34.0
    catalog_earned_first_party: 12.0
    catalog_gap: 81.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: -0.1
  facets:
    access_clarity: 42.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 39.3
    operational_transparency: 0.0
  previous_composite: 11.3
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 3.9
  schema_version: 0.35.0
  scored_at: '2026-12-12'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Flair.ai Domain Security
  slug: flair-domain-security
  summary_line: TLSv1.3 · DMARC
slug: flair
tags:
- AI product photography
- Brand asset management
- Human model generation
- Advertising creative
website: https://flair.ai
---
