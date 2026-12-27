---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - rate-limits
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
- group: company
  title: ''
  type: Blog
  url: https://virool.com/press
- group: auth
  href: https://artifacts.apis.io/virool/security/virool-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/virool-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://virool.com
- group: start
  title: ''
  type: SignUp
  url: https://virool.com/signup
- group: start
  title: ''
  type: Login
  url: https://virool.com/login
- group: operate
  title: ''
  type: Support
  url: https://virool.com/contact-us
- group: operate
  title: ''
  type: HelpCenter
  url: https://www.virool.com/help
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.virool.com/publisher-terms-and-conditions
- group: build
  href: https://artifacts.apis.io/virool/packages/virool-packages.yml
  title: ''
  type: Packages
  url: packages/virool-packages.yml
- group: design
  href: https://artifacts.apis.io/virool/lifecycle/virool-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/virool-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/virool/conformance/virool-conformance.yml
  title: ''
  type: Conformance
  url: conformance/virool-conformance.yml
- group: commercial
  href: https://artifacts.apis.io/virool/plans/virool-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/virool-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/virool/rate-limits/virool-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/virool-rate-limits.yml
- group: agent
  href: https://artifacts.apis.io/virool/llms/virool-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/virool-llms.txt
- group: commercial
  href: https://artifacts.apis.io/virool/terms/virool-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/virool-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/virool/eligibility/virool-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/virool-eligibility.yml
coverage:
  checked: '2026-08-12'
  detail: Virool's marketing site is live but ships no developer surface at all — every developer path (/developers, /api, /docs, /openapi.json) 404s and the API host its old directory listings pointed at, api.virool.com, no longer resolves in DNS.
  evidence:
  - status: 404
    url: https://virool.com/developers
  - status: 404
    url: https://virool.com/api
  - status: 404
    url: https://virool.com/openapi.json
  - status: 404
    url: https://virool.com/.well-known/agent-card.json
  - status: 0
    url: http://api.virool.com/api/v1
  reason: no-developer-program
  state: none
created: '2026-07-17'
description: Virool is a native video advertising platform that distributes branded video content ("advertainment") across the web to help brands reach and grow targeted audiences. It pairs a proprietary data-management platform of roughly 450 million unique profiles for granular audience targeting with native video placement technology designed to minimize disruption to the user experience, and a real-time performance analytics dashboard that includes emotional insight tracking (eIQ). Virool serves advertisers and publishers through self-service campaign and monetization dashboards rather than a public developer API. The company was backed by 500 Global and a16z and has run campaigns for brands including Turkish Airlines, Under Armour, and WestJet.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/virool.png
layout: provider
modified: '2026-10-06'
name: Virool
nav: Providers
network: true
overview: 'Virool is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Advertising, Video Advertising, Video, and AdTech.


  Virool''s developer surface includes engineering blog, signup flow, support, and 13 more developer resources.'
plans:
- name: Virool Plans Pricing
  plan_count: 0
  slug: virool-plans-pricing
random_paper: 27
rate_limits:
- limit_count: 0
  name: Virool Rate Limits
  slug: virool-rate-limits
score:
  band: emerging
  composite: 12.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.85
      facet: regulatory
      mean: 15.1
      score: 9.4
      weight: 0.15
    base: 13.5
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.65
  coverage:
    artifact_dirs: 15
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 25.5
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 12.6
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 9.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/virool/virool-2026-09-02T170007.png
security:
- kind: domain-security
  name: Virool Domain Security
  slug: virool-domain-security
  summary_line: TLSv1.3
slug: virool
tags:
- Company
- Advertising
- Video Advertising
- Video
- AdTech
- Marketing
- Brands
- Media
website: https://virool.com
---
