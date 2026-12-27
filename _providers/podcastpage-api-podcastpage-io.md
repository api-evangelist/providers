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
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 0.6
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 4
common:
- group: commercial
  href: https://artifacts.apis.io/podcastpage-api-podcastpage-io/plans/podcastpage-api-podcastpage-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/podcastpage-api-podcastpage-io-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/podcastpage-api-podcastpage-io/rate-limits/podcastpage-api-podcastpage-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/podcastpage-api-podcastpage-io-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/podcastpage-api-podcastpage-io/finops/podcastpage-api-podcastpage-io-finops.yml
  title: ''
  type: FinOps
  url: finops/podcastpage-api-podcastpage-io-finops.yml
- group: auth
  href: https://artifacts.apis.io/podcastpage-api-podcastpage-io/security/podcastpage-api-podcastpage-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/podcastpage-api-podcastpage-io-domain-security.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/podpage
- group: company
  title: ''
  type: Website
  url: https://beamly.com/
- group: company
  title: ''
  type: LegacyWebsite
  url: https://podcastpage.io/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.beamly.com/
- group: build
  title: ''
  type: Integrations
  url: https://beamly.com/integrations/
- group: company
  title: ''
  type: Blog
  url: https://beamly.com/feed/
created: '2026-03-16'
description: Podcastpage.io was a podcast website builder that provided programmatic access for managing podcast websites and content. The product is now operating under the Beamly brand (beamly.com) following a rebrand. As of this entry the service does not publish a public OpenAPI specification or open developer documentation, and integration support is provided through customer support and Help Center articles.
finops:
- has_sources: false
  method: generated
  name: Podcastpage Finops
  primary_unit: request
  service_category: API
  slug: podcastpage-api-podcastpage-io-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/podcastpage-api-podcastpage-io.png
layout: provider
modified: '2026-07-25'
name: Podcastpage
nav: Providers
network: true
overview: 'Podcastpage is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Podcasts, Website Builder, Content Management, and Hosting.


  Podcastpage''s developer surface includes documentation, engineering blog, and 8 more developer resources.'
plans:
- name: Podcastpage Plans Pricing
  plan_count: 3
  slug: podcastpage-api-podcastpage-io-plans-pricing
random_paper: 31
rate_limits:
- limit_count: 5
  name: Podcastpage Rate Limits
  slug: podcastpage-api-podcastpage-io-rate-limits
score:
  band: minimal
  composite: 6.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.93
      facet: regulatory
      mean: 15.1
      score: 2.2
      weight: 0.15
    base: 8.45
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 6.52
  coverage:
    artifact_dirs: 8
    catalog_earned: 28.0
    catalog_earned_first_party: 0.0
    catalog_gap: 87.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 11.6
    discoverability: 39.3
    operational_transparency: 7.1
  previous_composite: 6.5
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 2.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/podcastpage-api-podcastpage-io/podcastpage-api-podcastpage-io-2026-06-20T191831.png
security:
- kind: domain-security
  name: Podcastpage Domain Security
  slug: podcastpage-api-podcastpage-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: podcastpage-api-podcastpage-io
tags:
- Podcasts
- Website Builder
- Content Management
- Hosting
website: https://beamly.com/
---
