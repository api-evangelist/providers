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
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 19.4
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: commercial
  href: https://artifacts.apis.io/craze/plans/craze-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/craze-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/craze/changelog/craze-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/craze-changelog.yml
- group: agent
  href: https://artifacts.apis.io/craze/llms/craze-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/craze-llms.txt
- group: agent
  href: https://artifacts.apis.io/craze/well-known/craze-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/craze-well-known.yml
- group: other
  href: https://artifacts.apis.io/craze/hosts/craze-hosts.yml
  title: ''
  type: Hosts
  url: hosts/craze-hosts.yml
- group: other
  href: https://artifacts.apis.io/craze/vendors/craze-vendors.yml
  title: ''
  type: Vendors
  url: vendors/craze-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.craze.ai/terms-of-service?region=global
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.craze.ai/privacy?region=global
- group: commercial
  title: ''
  type: Pricing
  url: https://www.craze.ai/pricing
- group: start
  title: ''
  type: GettingStarted
  url: https://www.craze.ai/docs/get-started/what-is-craze
- group: operate
  title: ''
  type: ChangeLog
  url: https://www.craze.ai/changelog
- group: company
  title: ''
  type: Blog
  url: https://www.craze.ai/blog
- group: auth
  href: https://artifacts.apis.io/craze/security/craze-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/craze-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.craze.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://www.craze.ai/docs
- group: docs
  title: ''
  type: APIReference
  url: https://www.craze.ai/docs
coverage:
  checked: '2026-12-15'
  detail: Docs are served as HTML shells requiring JavaScript, preventing machine-readable spec discovery.
  evidence:
  - status: 200
    url: https://www.craze.ai/docs/get-started/what-is-craze
  reason: js-rendered-docs
  state: unreadable
created: '2026-12-14'
description: Craze is an AI video platform that enables creators to generate, edit, and remix video, image, audio, and motion graphics using generative AI models. Users can input ideas, scripts, or raw footage, and the service plans, produces, and edits content into polished videos, offering tools for documentaries, music videos, ads, marketing, and more. The platform provides a web-based editor, various pricing tiers including a free tier, and integrates AI models for video generation, audio synthesis, and visual effects, aiming to simplify video production for creators without extensive editing expertise.
image: https://www.craze.ai/images/craze-link-preview.png
layout: provider
modified: '2026-12-14'
name: Craze
nav: Providers
network: true
overview: 'Craze is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Video, Generative, and Platform.


  Craze''s developer surface includes changelog, pricing, getting-started guide, engineering blog, documentation, API reference, and 10 more developer resources.'
plans:
- name: Craze Plans Pricing
  plan_count: 4
  slug: craze-plans-pricing
random_paper: 13
score:
  band: emerging
  composite: 23.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.12
      facet: regulatory
      mean: 15.1
      score: 15.9
      weight: 0.15
    base: 23.66
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 23.78
  coverage:
    artifact_dirs: 10
    catalog_earned: 39.0
    catalog_earned_first_party: 12.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 30.2
    discoverability: 55.4
    operational_transparency: 14.3
  previous_composite: 23.8
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 15.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Craze Domain Security
  slug: craze-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: craze
tags:
- Company
- Artificial Intelligence
- Video
- Generative
- Platform
website: https://www.craze.ai/
---
