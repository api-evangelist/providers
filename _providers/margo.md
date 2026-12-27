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
    agent_skills: partial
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
  score: 3.6
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Margo defines an open standard specification for interoperability of edge applications, devices, and orchestration software in industrial automation. The specification is in pre-draft stage and includ
  name: Margo Specification
  slug: margo-specification
artifact_total: 5
common:
- group: commercial
  href: https://artifacts.apis.io/margo/plans/margo-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/margo-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/margo/rate-limits/margo-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/margo-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/margo/finops/margo-finops.yml
  title: ''
  type: FinOps
  url: finops/margo-finops.yml
- group: company
  title: ''
  type: Website
  url: https://www.margo.org/
- group: operate
  title: ''
  type: IssueTracker
  url: https://github.com/margo/sandbox/issues
- group: operate
  title: ''
  type: Releases
  url: https://github.com/margo/sandbox/releases
- group: docs
  title: ''
  type: ContributionGuide
  url: https://github.com/margo/sandbox/blob/main/CONTRIBUTING.md
- group: auth
  href: https://artifacts.apis.io/margo/security/margo-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/margo-domain-security.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/margoproject
- group: docs
  title: Margo Documentation
  type: Documentation
  url: https://margo.org/specifications/
- group: build
  title: Margo GitHub
  type: GitHubOrg
  url: https://github.com/margo
- group: company
  title: ''
  type: Blog
  url: https://margo.org/feed/
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://www.margo.org/.well-known/agent-skills/index.json
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://margo.org/.well-known/agent-skills/index.json
created: '2026-03-16'
description: Margo is a Linux Foundation open standard initiative for interoperability at the edge of industrial automation ecosystems. Founded by ABB, Capgemini, Microsoft, Rockwell Automation, Schneider Electric, and Siemens, it defines mechanisms for interoperability between edge applications, devices, and orchestration software.
finops:
- has_sources: false
  method: generated
  name: Margo Finops
  primary_unit: request
  service_category: API
  slug: margo-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/margo.png
layout: provider
modified: '2026-04-28'
name: Margo
nav: Providers
network: true
overview: 'Margo is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Edge, Industrial, Interoperability, and Linux Foundation.


  Margo''s developer surface includes documentation, engineering blog, and 12 more developer resources.'
plans:
- name: Margo Plans Pricing
  plan_count: 3
  slug: margo-plans-pricing
random_paper: 14
rate_limits:
- limit_count: 5
  name: Margo Rate Limits
  slug: margo-rate-limits
score:
  band: emerging
  composite: 11.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.1
      facet: regulatory
      mean: 15.1
      score: 1.1
      weight: 0.15
    base: 13.81
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.71
  coverage:
    artifact_dirs: 8
    catalog_earned: 33.0
    catalog_earned_first_party: 0.0
    catalog_gap: 82.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 17.9
    discoverability: 55.4
    operational_transparency: 26.2
  previous_composite: 11.7
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 1.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/margo/margo-2026-06-20T184944.png
security:
- kind: domain-security
  name: Margo Domain Security
  slug: margo-domain-security
  summary_line: TLSv1.3 · HSTS
slug: margo
tags:
- Edge
- Industrial
- Interoperability
- Linux Foundation
website: https://www.margo.org/
---
