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
artifact_total: 1
common:
- group: other
  href: https://artifacts.apis.io/flaunt/hosts/flaunt-hosts.yml
  title: ''
  type: Hosts
  url: hosts/flaunt-hosts.yml
- group: other
  href: https://artifacts.apis.io/flaunt/vendors/flaunt-vendors.yml
  title: ''
  type: Vendors
  url: vendors/flaunt-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.flaunt.com/terms-and-conditions
- group: start
  title: ''
  type: Login
  url: https://www.flaunt.com/log-in
- group: auth
  href: https://artifacts.apis.io/flaunt/security/flaunt-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/flaunt-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.flaunt.com/
coverage:
  checked: '2026-12-02'
  detail: The provider's website does not expose any developer documentation or public API specifications.
  evidence:
  - status: 200
    url: https://www.flaunt.com/
  reason: no-developer-program
  state: none
created: '2026-12-02'
description: Flaunt is a digital media brand delivering cutting‑edge content at the intersection of art, fashion, music, and culture. It publishes a magazine, runs an online store, and curates events that showcase emerging creators and established icons. The platform blends editorial storytelling with visual storytelling, offering readers immersive experiences through articles, photo‑essays, videos, and exclusive product collaborations.
image: https://cdn.prod.website-files.com/62eded8b0db7160f4a2e6a28/6351c40ae4fecf605a0bd8ad_flaunt-og-image.png
layout: provider
modified: '2026-12-02'
name: Flaunt
nav: Providers
network: true
overview: Flaunt is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Magazine, Art, Fashion, Music, and Event.
random_paper: 10
score:
  band: minimal
  composite: 6.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.71
      facet: regulatory
      mean: 15.1
      score: 3.7
      weight: 0.15
    base: 8.64
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 6.93
  coverage:
    artifact_dirs: 7
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 19.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 6.9
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 3.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/flaunt/flaunt-2026-12-08T205826.png
security:
- kind: domain-security
  name: Flaunt Domain Security
  slug: flaunt-domain-security
  summary_line: TLSv1.3
slug: flaunt
tags:
- Magazine
- Art
- Fashion
- Music
- Event
website: https://www.flaunt.com/
---
