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
artifact_total: 1
common:
- group: company
  title: ''
  type: Blog
  url: https://www.petkit.com/blogs/blog
- group: company
  title: ''
  type: BlogRSS
  url: https://www.petkit.com/blogs/blog.atom
- group: company
  title: ''
  type: Website
  url: https://petkit.com
- group: agent
  href: https://artifacts.apis.io/petkit/well-known/petkit-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/petkit-well-known.yml
- group: auth
  href: https://artifacts.apis.io/petkit/security/petkit-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/petkit-domain-security.yml
- group: build
  href: https://artifacts.apis.io/petkit/packages/petkit-packages.yml
  title: ''
  type: Packages
  url: packages/petkit-packages.yml
created: '2026-07-17'
description: PetKit is a consumer smart pet-technology company that designs and sells connected pet-care hardware — automated feeders, smart water fountains, self-cleaning litter boxes, cameras, and health-monitoring accessories — paired with the PetKit mobile app that controls the devices over the cloud. It was surfaced as a portfolio company of the venture firm qiming and added to the API Evangelist network as a stub for enrichment. As of this enrichment pass, PetKit publishes no dedicated first-party developer portal or public API; petkit.com is operated as a Shopify storefront, so the only machine discoverable surface on the domain is Shopify's Customer Account OAuth/OIDC discovery documents. Third-party (community, reverse-engineered) integrations exist for the mobile-app backend but there is no officially documented API.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/petkit.png
layout: provider
modified: '2026-10-06'
name: petkit
nav: Providers
network: true
overview: 'petkit is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Pet Tech, Smart Home, IoT, and Consumer Electronics.


  petkit''s developer surface includes engineering blog and 5 more developer resources.'
random_paper: 17
score:
  band: minimal
  composite: 4.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.1
      facet: regulatory
      mean: 15.1
      score: 7.8
      weight: 0.15
    base: 6.0
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 4.91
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
    developer_ergonomics: 2.3
    discoverability: 55.4
    operational_transparency: 0.0
  previous_composite: 4.9
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 7.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/petkit/petkit-2026-09-02T151122.png
security:
- kind: domain-security
  name: petkit Domain Security
  slug: petkit-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: petkit
tags:
- Company
- Pet Tech
- Smart Home
- IoT
- Consumer Electronics
- E-Commerce
website: https://petkit.com
---
