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
artifact_total: 2
common:
- group: commercial
  href: https://artifacts.apis.io/renewed-vision/plans/renewed-vision-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/renewed-vision-plans-pricing.yml
- group: other
  href: https://artifacts.apis.io/renewed-vision/hosts/renewed-vision-hosts.yml
  title: ''
  type: Hosts
  url: hosts/renewed-vision-hosts.yml
- group: other
  href: https://artifacts.apis.io/renewed-vision/vendors/renewed-vision-vendors.yml
  title: ''
  type: Vendors
  url: vendors/renewed-vision-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://renewedvision.com/legal/terms-and-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://renewedvision.com/legal/privacy-policy
- group: company
  title: ''
  type: Newsroom
  url: https://webflow.renewedvision.com/tags/media
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/renewedvision
- group: auth
  href: https://artifacts.apis.io/renewed-vision/security/renewed-vision-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/renewed-vision-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://renewedvision.com/
- group: company
  title: ''
  type: Blog
  url: https://renewedvision.com/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://procontent.renewedvision.com/pricing
- group: docs
  title: ''
  type: Documentation
  url: https://renewedvision.com/propresenter/tutorials
- group: operate
  title: ''
  type: Support
  url: https://support.renewedvision.com/hc/en-us/categories/360001071753-KnowledgeBase
coverage:
  checked: '2026-11-16'
  detail: Documentation pages exist but no machine‑readable API specification was found.
  evidence:
  - status: 200
    url: https://renewedvision.com/propresenter/tutorials
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-16'
description: Renewed Vision provides ProPresenter, a leading presentation software used by churches, schools, and businesses to create and deliver engaging visual content. Their suite includes ProPresenter, ProContent, ProDisplay, Scoreboard, and ProVideoPlayer, offering tools for live production, media libraries, and multi‑screen displays. The company focuses on intuitive design, extensive media assets, and support for worship and event environments, serving a global customer base with subscription and free plans.
image: https://cdn.prod.website-files.com/662f9c93a3bc73a71bd8dc81/68daa135e9fab5b2393d6136_OG%20Image%20(2).png
layout: provider
modified: '2026-11-16'
name: ProPresenter (Renewed Vision)
nav: Providers
network: true
overview: 'ProPresenter (Renewed Vision) is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Presentation, Media, Live Production, and Worship.


  ProPresenter (Renewed Vision)''s developer surface includes engineering blog, pricing, documentation, support, and 9 more developer resources.'
plans:
- name: ProPresenter (Renewed Vision) Plans Pricing
  plan_count: 2
  slug: renewed-vision-plans-pricing
random_paper: 15
score:
  band: emerging
  composite: 16.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.66
      facet: regulatory
      mean: 15.1
      score: 10.7
      weight: 0.15
    base: 17.4
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 16.74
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
    developer_ergonomics: 16.3
    discoverability: 50.0
    operational_transparency: 4.8
  previous_composite: 16.7
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: ProPresenter (Renewed Vision) Domain Security
  slug: renewed-vision-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: renewed-vision
tags:
- Company
- Presentation
- Media
- Live Production
- Worship
website: https://renewedvision.com/
---
