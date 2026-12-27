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
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 1.7
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Open-source cloud cost inspector providing cost visibility, optimization recommendations, security checks, and governance across multi-cloud environments. Distributed as a self-hosted dashboard with G
  name: Komiser
  slug: komiser
artifact_total: 5
common:
- group: commercial
  href: https://artifacts.apis.io/komiser/plans/komiser-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/komiser-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/komiser/rate-limits/komiser-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/komiser-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/komiser/finops/komiser-finops.yml
  title: ''
  type: FinOps
  url: finops/komiser-finops.yml
- group: auth
  title: ''
  type: SecurityPolicy
  url: https://github.com/mlabouardy/komiser/blob/develop/SECURITY.md
- group: build
  title: ''
  type: CodeOfConduct
  url: https://github.com/mlabouardy/komiser/blob/develop/CODE_OF_CONDUCT.md
- group: docs
  title: ''
  type: ContributionGuide
  url: https://github.com/mlabouardy/komiser/blob/develop/CONTRIBUTING.md
- group: auth
  href: https://artifacts.apis.io/komiser/security/komiser-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/komiser-domain-security.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/komiser
- group: company
  title: ''
  type: Website
  url: https://www.komiser.io/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.komiser.io/
- group: build
  title: ''
  type: GitHubRepository
  url: https://github.com/tailwarden/komiser
- group: operate
  title: ''
  type: ReleaseNotes
  url: https://github.com/tailwarden/komiser/releases
- group: operate
  title: ''
  type: Issues
  url: https://github.com/tailwarden/komiser/issues
- group: commercial
  href: https://artifacts.apis.io/komiser/data-license/komiser-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/komiser-data-license.yml
created: '2026-03-27'
description: Komiser is an open-source, cloud-agnostic resource manager for analyzing and managing cloud cost, usage, security, and governance across multi-cloud environments including AWS, Azure, GCP, DigitalOcean, OCI, Linode, Scaleway, Tencent, MongoDB Atlas, and Kubernetes.
finops:
- has_sources: false
  method: generated
  name: Komiser Finops
  primary_unit: request
  service_category: API
  slug: komiser-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/komiser.png
layout: provider
modified: '2026-04-28'
name: Komiser
nav: Providers
network: true
overview: 'Komiser is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Cloud Cost, FinOps, Governance, Multi-Cloud, and Open Source.


  Komiser''s developer surface includes documentation, release notes, and 12 more developer resources.'
plans:
- name: Komiser Plans Pricing
  plan_count: 3
  slug: komiser-plans-pricing
random_paper: 2
rate_limits:
- limit_count: 5
  name: Komiser Rate Limits
  slug: komiser-rate-limits
score:
  band: minimal
  composite: 11.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.1
      facet: regulatory
      mean: 15.1
      score: 7.8
      weight: 0.15
    base: 12.05
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.96
  coverage:
    artifact_dirs: 7
    catalog_earned: 38.0
    catalog_earned_first_party: 0.0
    catalog_gap: 77.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 57.1
    operational_transparency: 35.7
  previous_composite: 11.0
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
screenshot: https://apis.io/screenshots/komiser/komiser-2026-06-20T184121.png
security:
- kind: domain-security
  name: Komiser Domain Security
  slug: komiser-domain-security
  summary_line: TLSv1.3 · HSTS
slug: komiser
tags:
- Cloud Cost
- FinOps
- Governance
- Multi-Cloud
- Open Source
website: https://www.komiser.io/
---
