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
    markdown_negotiation: true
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
  score: 4.2
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Programmatic access to LF Edge project resources, APIs, and edge computing framework tools.
  name: LF Edge API
  slug: lf-edge-api
artifact_total: 5
common:
- group: commercial
  href: https://artifacts.apis.io/lf-edge/plans/lf-edge-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/lf-edge-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/lf-edge/rate-limits/lf-edge-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/lf-edge-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/lf-edge/finops/lf-edge-finops.yml
  title: ''
  type: FinOps
  url: finops/lf-edge-finops.yml
- group: company
  title: ''
  type: Website
  url: https://www.lfedge.org/
- group: auth
  href: https://artifacts.apis.io/lf-edge/security/lf-edge-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/lf-edge-domain-security.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/lf-edge
- group: docs
  title: LF Edge Documentation
  type: Documentation
  url: https://lfedge.org/projects/
- group: build
  title: LF Edge GitHub
  type: GitHubOrg
  url: https://github.com/lf-edge
- group: other
  title: LF Edge Projects
  type: Projects
  url: https://lfedge.org/projects/
- group: company
  title: ''
  type: Blog
  url: https://lfedge.org/feed/
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://www.lfedge.org/.well-known/agent-skills/index.json
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://lfedge.org/.well-known/agent-skills/index.json
created: '2026-03-16'
description: LF Edge is an umbrella organization under the Linux Foundation establishing an open, interoperable framework for edge computing independent of hardware, silicon, cloud, or operating system. It hosts projects like Akraino, EdgeX Foundry, and Open Horizon.
finops:
- has_sources: false
  method: generated
  name: LF Edge Finops
  primary_unit: request
  service_category: API
  slug: lf-edge-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/lf-edge.png
layout: provider
modified: '2026-04-28'
name: LF Edge
nav: Providers
network: true
overview: 'LF Edge is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Edge Computing, IoT, Linux Foundation, and Open Source.


  LF Edge''s developer surface includes documentation, engineering blog, and 10 more developer resources.'
plans:
- name: LF Edge Plans Pricing
  plan_count: 3
  slug: lf-edge-plans-pricing
random_paper: 20
rate_limits:
- limit_count: 5
  name: LF Edge Rate Limits
  slug: lf-edge-rate-limits
score:
  band: minimal
  composite: 10.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.93
      facet: regulatory
      mean: 15.1
      score: 2.2
      weight: 0.15
    base: 11.95
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.01
  coverage:
    artifact_dirs: 9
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
    operational_transparency: 11.9
  previous_composite: 10.0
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
screenshot: https://apis.io/screenshots/lf-edge/lf-edge-2026-06-20T184454.png
security:
- kind: domain-security
  name: LF Edge Domain Security
  slug: lf-edge-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: lf-edge
tags:
- Edge Computing
- IoT
- Linux Foundation
- Open Source
website: https://www.lfedge.org/
---
