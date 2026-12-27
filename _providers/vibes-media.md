---
access_model:
  confidence: low
  label: Paid
  onboarding: unknown
  pricing: paid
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
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 0.7
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Public API not documented; no machine-readable contract found.
  name: Vibes Media API
  slug: vibes-media-api
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/vibes-media/plans/vibes-media-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/vibes-media-plans-pricing.yml
- group: other
  href: https://artifacts.apis.io/vibes-media/hosts/vibes-media-hosts.yml
  title: ''
  type: Hosts
  url: hosts/vibes-media-hosts.yml
- group: other
  href: https://artifacts.apis.io/vibes-media/vendors/vibes-media-vendors.yml
  title: ''
  type: Vendors
  url: vendors/vibes-media-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.vibesmedia.co/terms-and-conditions/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.vibesmedia.co/privacy-policy/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.vibesmedia.co/pricing/
- group: company
  title: ''
  type: Blog
  url: https://www.vibesmedia.co/blog/
- group: auth
  href: https://artifacts.apis.io/vibes-media/security/vibes-media-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/vibes-media-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://vibesmedia.co
coverage:
  checked: '2026-12-18'
  detail: Pricing page provides no machine-readable API spec despite public documentation.
  evidence:
  - status: 0
    url: https://api.vibesmedia.co/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-17'
description: Vibes Media Co. is a digital marketing agency offering website design, social media management, email marketing, content creation, and consulting services. They focus on mission-driven businesses, entrepreneurs, and nonprofits, providing tools and strategies to help clients grow their online presence and engage audiences effectively. The company emphasizes free DIY resources alongside paid services, aiming to empower small businesses with professional marketing solutions.
image: https://www.vibesmedia.co/wp-content/uploads/2022/05/your-digital-marketing-dream-team-featured-image.jpg
layout: provider
modified: '2026-12-17'
name: Vibes Media
nav: Providers
network: true
overview: 'Vibes Media is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Digital Marketing, Web Design, Social Media, and Email Marketing.


  Vibes Media''s developer surface includes pricing, engineering blog, and 7 more developer resources.'
plans:
- name: Vibes Media Plans Pricing
  plan_count: 7
  slug: vibes-media-plans-pricing
random_paper: 14
score:
  band: emerging
  composite: 15.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.83
      facet: regulatory
      mean: 15.1
      score: 9.6
      weight: 0.15
    base: 16.39
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 15.57
  coverage:
    artifact_dirs: 8
    catalog_earned: 44.0
    catalog_earned_first_party: 12.0
    catalog_gap: 71.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 57.1
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 15.6
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 9.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Vibes Media Domain Security
  slug: vibes-media-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: vibes-media
tags:
- Company
- Digital Marketing
- Web Design
- Social Media
- Email Marketing
website: https://vibesmedia.co
---
