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
  band: agent-aware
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
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 13.3
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://www.relativityspace.com
  baseurl_source: spec
  description: Terran R is a reusable medium-to-heavy lift launch vehicle offering up to 23,500 kg to LEO (downrange landing) and 5,500 kg to GTO, with a planned first launch from Launch Complex 16 at Cape Canaveral
  name: Relativity Space Terran R Launch
  slug: terran-r-launch
- baseURL: https://www.relativityspace.com
  baseurl_source: spec
  description: Stargate is Relativity Space's proprietary fourth-generation metal 3D printing platform used to manufacture Terran R structures at its Long Beach headquarters. This is an internal manufacturing techno
  name: Relativity Space Stargate Manufacturing
  slug: stargate-manufacturing
- baseURL: https://www.relativityspace.com
  baseurl_source: spec
  description: Payload integration for dedicated constellation deployments, single large satellites, and multi-customer rideshare missions, supported through a standard Payload Attach Fitting (PAF) interface and doc
  name: Relativity Space Payload and Rideshare
  slug: payload-rideshare
artifact_total: 8
collections:
- collection_type: open
  name: Relativity Space API
  slug: open-relativity-space
common:
- group: company
  title: ''
  type: Blog
  url: https://www.relativityspace.com/updates
- group: auth
  href: https://artifacts.apis.io/relativity-space/security/relativity-space-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/relativity-space-domain-security.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/relativity-space
- group: company
  title: ''
  type: Website
  url: https://www.relativityspace.com
- group: docs
  title: ''
  type: Documentation
  url: https://www.relativityspace.com/terran-r
- group: commercial
  href: https://artifacts.apis.io/relativity-space/plans/relativity-space-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/relativity-space-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/relativity-space/rate-limits/relativity-space-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/relativity-space-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/relativity-space/finops/relativity-space-finops.yml
  title: ''
  type: FinOps
  url: finops/relativity-space-finops.yml
created: '2026-06-20'
description: Relativity Space is an aerospace manufacturer building Terran R, a reusable medium-to-heavy lift orbital launch vehicle produced with the company's proprietary Stargate metal 3D printing platform in Long Beach, CA. The company sells launch services - dedicated and rideshare payload missions to LEO and GTO - to government, commercial, and telecommunications customers. Relativity Space does not publish a public developer API; its developer-facing artifact is the Terran payload user's guide (mission integration documentation), not a programmatic interface.
finops:
- has_sources: true
  method: generated
  name: Relativity Space Finops
  primary_unit: ''
  service_category: Aerospace and Launch Services
  slug: relativity-space-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/relativity-space.png
layout: provider
modified: '2026-10-06'
name: Relativity Space
nav: Providers
network: true
overview: 'Relativity Space publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 3 APIs: Terran R Launch, Stargate Manufacturing, and Payload and Rideshare. Tagged areas include Aerospace, Launch Services, Space, Rocket, and 3D Printing.


  Relativity Space''s developer surface includes engineering blog, documentation, and 6 more developer resources.'
plans:
- name: Relativity Space Plans Pricing
  plan_count: 1
  slug: relativity-space-plans-pricing
random_paper: 30
rate_limits:
- limit_count: 0
  name: Relativity Space Rate Limits
  slug: relativity-space-rate-limits
score:
  band: emerging
  composite: 16.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.77
      facet: regulatory
      mean: 15.1
      score: 3.3
      weight: 0.15
    base: 17.84
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 16.07
  coverage:
    artifact_dirs: 11
    catalog_earned: 34.0
    catalog_earned_first_party: 0.0
    catalog_gap: 81.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 4.3
    contract_governance: 0.0
    contract_quality: 35.8
    developer_ergonomics: 11.6
    discoverability: 57.1
    operational_transparency: 0.0
  previous_composite: 16.1
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 3.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/relativity-space/relativity-space-2026-06-20T192820.png
security:
- kind: domain-security
  name: Relativity Space Domain Security
  slug: relativity-space-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: relativity-space
tags:
- Aerospace
- Launch Services
- Space
- Rocket
- 3D Printing
website: https://www.relativityspace.com
---
