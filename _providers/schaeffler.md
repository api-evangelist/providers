---
access_model:
  confidence: low
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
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
api_count: 1
apis:
- description: APIs listed in the Schaeffler Developer Portal product catalog
  name: Schaeffler API Catalog
  slug: schaeffler-api-catalog
artifact_total: 5
common:
- group: design
  href: https://artifacts.apis.io/schaeffler/conformance/schaeffler-conformance.yml
  title: ''
  type: Conformance
  url: conformance/schaeffler-conformance.yml
- group: other
  href: https://artifacts.apis.io/schaeffler/hosts/schaeffler-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/schaeffler-hosts.yml
- group: other
  href: https://artifacts.apis.io/schaeffler/vendors/schaeffler-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/schaeffler-vendors.yml
- group: start
  title: ''
  type: GettingStarted
  url: https://developer.schaeffler.com/getting-started
- group: docs
  title: ''
  type: Documentation
  url: https://developer.schaeffler.com/
- group: auth
  href: https://artifacts.apis.io/schaeffler/security/schaeffler-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/schaeffler-domain-security.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/schaefflergroup
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/schaeffler
- group: company
  title: ''
  type: Website
  url: https://www.schaeffler.com/
- group: commercial
  href: https://artifacts.apis.io/schaeffler/plans/schaeffler-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/schaeffler-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/schaeffler/rate-limits/schaeffler-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/schaeffler-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/schaeffler/finops/schaeffler-finops.yml
  title: ''
  type: FinOps
  url: finops/schaeffler-finops.yml
- group: company
  title: ''
  type: Blog
  url: https://www.schaeffler.com/en/_global/rss/rss-feed-press.jsp
coverage:
  checked: '2026-12-19'
  detail: Developer portal provides API listings but no machine‑readable OpenAPI, AsyncAPI, GraphQL or other contract was found.
  evidence:
  - status: 200
    url: https://developer.schaeffler.com/product-catalog
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-05-06'
description: Schaeffler Group is a German global Tier 1 automotive and industrial supplier headquartered in Herzogenaurach. Schaeffler designs and manufactures precision bearings, powertrain components, chassis applications, and e-mobility systems for the automotive and industrial sectors.
finops:
- has_sources: true
  method: generated
  name: Schaeffler Finops
  primary_unit: ''
  service_category: Industrial / Automotive
  slug: schaeffler-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/schaeffler.png
layout: provider
modified: '2026-05-06'
name: Schaeffler
nav: Providers
network: true
overview: 'Schaeffler is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Automotive, Industrial, Tier 1 Supplier, Bearings, and Powertrain.


  Schaeffler''s developer surface includes getting-started guide, documentation, engineering blog, and 10 more developer resources.'
plans:
- name: Schaeffler Plans Pricing
  plan_count: 1
  slug: schaeffler-plans-pricing
random_paper: 3
rate_limits:
- limit_count: 1
  name: Schaeffler Rate Limits
  slug: schaeffler-rate-limits
score:
  band: emerging
  composite: 13.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.23
      facet: regulatory
      mean: 15.1
      score: 6.9
      weight: 0.15
    base: 14.65
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.42
  coverage:
    artifact_dirs: 15
    catalog_earned: 36.0
    catalog_earned_first_party: 0.0
    catalog_gap: 79.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 6.0
  facets:
    access_clarity: 4.3
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 23.3
    discoverability: 57.1
    operational_transparency: 9.5
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - germany
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  previous_composite: 7.4
  provenance:
    conformance: first-party
    mcp: unknown
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 6.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: rising
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/schaeffler/schaeffler-2026-06-20T193512.png
security:
- kind: domain-security
  name: Schaeffler Domain Security
  slug: schaeffler-domain-security
  summary_line: TLSv1.3 · DMARC
slug: schaeffler
tags:
- Automotive
- Industrial
- Tier 1 Supplier
- Bearings
- Powertrain
- E-Mobility
website: https://www.schaeffler.com/
---
