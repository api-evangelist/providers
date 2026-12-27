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
  - '{''url'': ''https://onespot.com'', ''status'': 302, ''note'': ''declared website redirects to https://ignitetech.ai:443/ — a different registrable domain (onespot.com -> ignitetech.ai), possible rename or acquisition (probed 2026-09-03, roadmap#169)''}'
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
  href: https://artifacts.apis.io/onespot/security/onespot-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/onespot-domain-security.yml
- group: build
  href: https://artifacts.apis.io/onespot/packages/onespot-packages.yml
  title: ''
  type: Packages
  url: packages/onespot-packages.yml
- group: commercial
  href: https://artifacts.apis.io/onespot/plans/onespot-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/onespot-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/onespot/rate-limits/onespot-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/onespot-rate-limits.yml
- group: company
  title: ''
  type: Website
  url: https://onespot.com
coverage:
  checked: '2026-08-12'
  detail: OneSpot is fully absorbed into IgniteTech — every path on onespot.com and its api., developer. and app. subdomains answers a blanket HTTP 302 to https://ignitetech.ai/, the acquirer's marketing homepage, and IgniteTech's own software library does not list OneSpot as a current product; even the OneSpot page-tag host the Segment integration loads (d3xl0zyjyljwa.cloudfront.net) no longer resolves in DNS.
  evidence:
  - status: 302
    url: https://api.onespot.com/openapi.json
  - status: 302
    url: https://developer.onespot.com/
  - status: 302
    url: https://onespot.com/.well-known/agent-card.json
  - status: 200
    url: https://ignitetech.ai/wp-json/wp/v2/search?search=onespot
  reason: defunct
  state: none
created: '2026-07-17'
description: OneSpot was an Austin, Texas adtech and content-marketing startup that built a machine-learning platform to personalize and sequence branded content across websites, email, and paid media. Founded around 2010 and backed by early investors including 500 Startups, RSL Venture Partners, and Austin angels, it raised multiple venture rounds before being acquired. The onespot.com domain (and its developer, api, and app subdomains) now redirects to IgniteTech, and the company no longer operates an independent public developer API, documentation, or SDK surface.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/onespot.png
layout: provider
modified: '2026-08-12'
name: OneSpot
nav: Providers
network: true
overview: OneSpot is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, AdTech, Content Marketing, Marketing Technology, and Personalization.
plans:
- name: OneSpot Plans Pricing
  plan_count: 0
  slug: onespot-plans-pricing
random_paper: 16
rate_limits:
- limit_count: 0
  name: OneSpot Rate Limits
  slug: onespot-rate-limits
score:
  band: minimal
  composite: 2.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.95
      facet: regulatory
      mean: 15.1
      score: 2.1
      weight: 0.15
    base: 4.82
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 2.87
  coverage:
    artifact_dirs: 8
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
  previous_composite: 2.9
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 2.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/onespot/onespot-2026-08-07T190349.png
security:
- kind: domain-security
  name: OneSpot Domain Security
  slug: onespot-domain-security
  summary_line: TLSv1.2 · HSTS · DMARC
slug: onespot
tags:
- Company
- AdTech
- Content Marketing
- Marketing Technology
- Personalization
- Advertising
- Machine Learning
- Austin
website: https://onespot.com
---
