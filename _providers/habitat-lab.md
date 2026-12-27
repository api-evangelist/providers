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
api_count: 1
apis:
- description: Habitat Lab provides an overview of Habitat 2.0 with documentation, quickstart code, and reproducing benchmark results for embodied AI research in simulated 3D environments. There is no public REST or
  name: Habitat Lab
  slug: habitat-lab
artifact_total: 5
common:
- group: commercial
  href: https://artifacts.apis.io/habitat-lab/plans/habitat-lab-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/habitat-lab-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/habitat-lab/rate-limits/habitat-lab-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/habitat-lab-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/habitat-lab/finops/habitat-lab-finops.yml
  title: ''
  type: FinOps
  url: finops/habitat-lab-finops.yml
- group: operate
  title: ''
  type: IssueTracker
  url: https://github.com/facebookresearch/habitat-lab/issues
- group: operate
  title: ''
  type: Releases
  url: https://github.com/facebookresearch/habitat-lab/releases
- group: build
  title: ''
  type: CodeOfConduct
  url: https://github.com/facebookresearch/habitat-lab/blob/main/CODE_OF_CONDUCT.md
- group: docs
  title: ''
  type: ContributionGuide
  url: https://github.com/facebookresearch/habitat-lab/blob/main/CONTRIBUTING.md
- group: commercial
  title: MIT
  type: License
  url: https://github.com/facebookresearch/habitat-lab/blob/main/LICENSE
- group: auth
  href: https://artifacts.apis.io/habitat-lab/security/habitat-lab-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/habitat-lab-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://aihabitat.org/
- group: docs
  title: ''
  type: Documentation
  url: https://aihabitat.org/docs/habitat-lab/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/facebookresearch/habitat-lab
- group: commercial
  href: https://artifacts.apis.io/habitat-lab/data-license/habitat-lab-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/habitat-lab-data-license.yml
created: '2025-02-17'
description: Habitat Lab is Meta AI Research's embodied AI simulation platform. It provides documentation, quickstart code, and tools for training and evaluating AI agents in photorealistic 3D environments, with Habitat 2.0 focusing on household rearrangement tasks. Habitat Lab is delivered as a Python research library; it does not currently expose a public HTTP API.
finops:
- has_sources: false
  method: generated
  name: Habitat Lab Finops
  primary_unit: request
  service_category: API
  slug: habitat-lab-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/habitat-lab.png
layout: provider
modified: '2026-04-28'
name: Habitat Lab
nav: Providers
network: true
overview: 'Habitat Lab is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Embodied AI, Research, Robotics, and Simulation.


  Habitat Lab''s developer surface includes documentation and 12 more developer resources.'
plans:
- name: Habitat Lab Plans Pricing
  plan_count: 3
  slug: habitat-lab-plans-pricing
random_paper: 1
rate_limits:
- limit_count: 5
  name: Habitat Lab Rate Limits
  slug: habitat-lab-rate-limits
score:
  band: emerging
  composite: 18.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.95
      facet: regulatory
      mean: 15.1
      score: 2.1
      weight: 0.15
    - against: base
      contribution: 5.0
      facet: open_source
      score: 65.0
      weight: 0.1
    base: 15.0
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 18.05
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
    developer_ergonomics: 20.9
    discoverability: 57.1
    operational_transparency: 26.2
  open_source:
    applies: true
    score: 65.0
  previous_composite: 18.0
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
screenshot: https://apis.io/screenshots/habitat-lab/habitat-lab-2026-06-20T182448.png
security:
- kind: domain-security
  name: Habitat Lab Domain Security
  slug: habitat-lab-domain-security
  summary_line: TLSv1.3 · HSTS
slug: habitat-lab
tags:
- Artificial Intelligence
- Embodied AI
- Research
- Robotics
- Simulation
website: https://aihabitat.org/
---
