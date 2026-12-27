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
api_count: 0
artifact_total: 1
common:
- group: company
  title: ''
  type: Website
  url: https://tassvision.ai
- group: company
  title: ''
  type: Blog
  url: https://tassvision.ai/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://tassvision.ai/pricing
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://tassvision.ai/privacy
- group: operate
  title: ''
  type: Support
  url: https://tassvision.ai/contact
- group: start
  title: ''
  type: GettingStarted
  url: https://tassvision.ai/how-it-works
- group: auth
  href: https://artifacts.apis.io/tass-vision/security/tass-vision-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/tass-vision-domain-security.yml
- group: other
  href: https://artifacts.apis.io/tass-vision/privacy/tass-vision-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/tass-vision-privacy-policy.yml
created: '2026-07-17'
description: Tass Vision is a venture-backed technology startup that operates a product website at tassvision.ai. It markets two named products, SITRAC and VITRAC, each with its own product page and pricing page, alongside About, How It Works, Blog, Calendar, and Contact sections. The public site is a Vue single-page web application with Zendesk-based customer support. The company is backed by 500 Global and Big Sky Capital among a cluster of Central Asian venture funds and accelerators (IT Park Uzbekistan, Astana Hub, National UzVC, and others). As of this profiling the company exposes no public API, developer portal, SDKs, or machine-readable API specifications; this profile was surfaced as a 500 Global portfolio company and enriched with a live domain-security probe.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/tass-vision.png
layout: provider
modified: '2026-07-21'
name: Tass Vision
nav: Providers
network: true
overview: 'Tass Vision is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, 500 Global, SITRAC, and VITRAC.


  Tass Vision''s developer surface includes engineering blog, pricing, support, getting-started guide, and 4 more developer resources.'
random_paper: 32
score:
  band: emerging
  composite: 11.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.29
      facet: regulatory
      mean: 15.1
      score: 6.5
      weight: 0.15
    base: 12.62
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.33
  coverage:
    artifact_dirs: 7
    catalog_earned: 22.0
    catalog_earned_first_party: 0.0
    catalog_gap: 93.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 21.3
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 18.6
    discoverability: 46.4
    operational_transparency: 0.0
  previous_composite: 11.3
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 6.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/tass-vision/tass-vision-2026-09-02T162555.png
security:
- kind: domain-security
  name: Tass Vision Domain Security
  slug: tass-vision-domain-security
  summary_line: TLSv1.3 · DMARC
slug: tass-vision
tags:
- Company
- 500 Global
- SITRAC
- VITRAC
website: https://tassvision.ai
---
