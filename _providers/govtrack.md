---
access_model:
  confidence: low
  gated: none
  gated_source:
  - onboarding
  label: Free · Open access
  onboarding: open
  pricing: free
  public: true
  source:
  - plans
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: false
    cli: na
    consent_identity: signal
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
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 14.3
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Read-only REST API providing access to U.S. Congressional data including bills and resolutions, roll call votes, member profiles, committee information, cosponsorship records, and congressional roles.
  name: GovTrack REST API
  slug: govtrack-api
artifact_total: 5
common:
- group: other
  href: https://artifacts.apis.io/govtrack/hosts/govtrack-hosts.yml
  title: ''
  type: Hosts
  url: hosts/govtrack-hosts.yml
- group: other
  href: https://artifacts.apis.io/govtrack/vendors/govtrack-vendors.yml
  title: ''
  type: Vendors
  url: vendors/govtrack-vendors.yml
- group: build
  href: https://artifacts.apis.io/govtrack/packages/govtrack-packages.yml
  title: ''
  type: SDKs
  url: packages/govtrack-packages.yml
- group: build
  href: https://artifacts.apis.io/govtrack/packages/govtrack-packages.yml
  title: ''
  type: Packages
  url: packages/govtrack-packages.yml
- group: auth
  href: https://artifacts.apis.io/govtrack/security/govtrack-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/govtrack-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.govtrack.us
- group: docs
  title: ''
  type: Documentation
  url: https://www.govtrack.us/developers/api
- group: build
  title: ''
  type: GitHubOrg
  url: https://github.com/govtrack
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/govtrack
- group: company
  title: ''
  type: Blog
  url: https://www.govtrack.us/blog/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.govtrack.us/about
- group: other
  title: ''
  type: X
  url: https://x.com/govtrack
- group: commercial
  href: https://artifacts.apis.io/govtrack/plans/govtrack-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/govtrack-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/govtrack/rate-limits/govtrack-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/govtrack-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/govtrack/finops/govtrack-finops.yml
  title: ''
  type: FinOps
  url: finops/govtrack-finops.yml
created: '2026-06-13'
description: GovTrack is a free, open-access platform for tracking the United States Congress, providing legislative data since 2004. It offers a REST API for accessing bill status, voting records, Congressional member information, committee data, and cosponsorship records — all without authentication or API keys. Operated by Civic Impulse, LLC, GovTrack serves millions of users annually including journalists, legislative professionals, educators, and the general public.
finops:
- has_sources: false
  method: generated
  name: GovTrack Finops
  primary_unit: ''
  service_category: ''
  slug: govtrack-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/govtrack.png
layout: provider
modified: '2026-06-13'
name: GovTrack
nav: Providers
network: true
overview: 'GovTrack is listed with 1 API on the [APIs.io](https://apis.io/) network: REST API. Tagged areas include Government, Legislative, Congress, Bills, and Voting Records.


  GovTrack''s developer surface includes documentation, engineering blog, pricing, and 12 more developer resources.'
plans:
- name: GovTrack Plans Pricing
  plan_count: 2
  slug: govtrack-plans-pricing
random_paper: 25
rate_limits:
- limit_count: 1
  name: GovTrack Rate Limits
  slug: govtrack-rate-limits
score:
  band: emerging
  composite: 19.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.67
      facet: regulatory
      mean: 13.3
      score: 2.2
      weight: 0.15
    base: 21.28
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 19.61
  coverage:
    artifact_dirs: 15
    catalog_earned: 41.0
    catalog_earned_first_party: 0.0
    catalog_gap: 74.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 12.8
    contract_governance: 0.0
    contract_quality: 28.6
    developer_ergonomics: 18.6
    discoverability: 66.1
    operational_transparency: 9.5
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 19.6
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Government & Public Sector
    regime_id: government
    score: 2.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/govtrack/govtrack-2026-06-20T182304.png
security:
- kind: domain-security
  name: GovTrack Domain Security
  slug: govtrack-domain-security
  summary_line: TLSv1.3 · DMARC
slug: govtrack
tags:
- Government
- Legislative
- Congress
- Bills
- Voting Records
- Political Data
- Open Government
- United States
website: https://www.govtrack.us
---
