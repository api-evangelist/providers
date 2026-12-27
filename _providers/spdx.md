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
- description: API for accessing SPDX open standard resources for software bill of materials, license compliance, and software supply chain transparency information.
  name: SPDX API
  slug: spdx-api
artifact_total: 5
common:
- group: commercial
  href: https://artifacts.apis.io/spdx/plans/spdx-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/spdx-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/spdx/rate-limits/spdx-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/spdx-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/spdx/finops/spdx-finops.yml
  title: ''
  type: FinOps
  url: finops/spdx-finops.yml
- group: company
  title: ''
  type: Website
  url: https://www.spdx.dev/
- group: auth
  href: https://artifacts.apis.io/spdx/security/spdx-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/spdx-domain-security.yml
- group: docs
  title: SPDX Documentation
  type: Documentation
  url: https://spdx.dev/learn/overview/
- group: build
  title: SPDX GitHub
  type: GitHubOrg
  url: https://github.com/spdx
- group: company
  title: ''
  type: Blog
  url: https://spdx.dev/feed/
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://www.spdx.dev/.well-known/agent-skills/index.json
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://spdx.dev/.well-known/agent-skills/index.json
created: '2026-03-16'
description: The Software Package Data Exchange (SPDX) is an open standard under the Linux Foundation for communicating software bill of materials information including components, licenses, copyrights, and security references. It is an ISO/IEC standard (ISO/IEC 5962) used for software supply chain transparency.
finops:
- has_sources: false
  method: generated
  name: SPDX Finops
  primary_unit: request
  service_category: API
  slug: spdx-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/spdx.png
layout: provider
modified: '2026-03-16'
name: SPDX
nav: Providers
network: true
overview: 'SPDX is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Licensing, Linux Foundation, SBOM, and Standards.


  SPDX''s developer surface includes documentation, engineering blog, and 8 more developer resources.'
plans:
- name: SPDX Plans Pricing
  plan_count: 3
  slug: spdx-plans-pricing
random_paper: 7
rate_limits:
- limit_count: 5
  name: SPDX Rate Limits
  slug: spdx-rate-limits
score:
  band: minimal
  composite: 9.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.1
      facet: regulatory
      mean: 15.1
      score: 1.1
      weight: 0.15
    base: 11.95
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.85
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
  previous_composite: 9.8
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
screenshot: https://apis.io/screenshots/spdx/spdx-2026-06-20T194248.png
security:
- kind: domain-security
  name: SPDX Domain Security
  slug: spdx-domain-security
  summary_line: TLSv1.3 · HSTS
slug: spdx
tags:
- Licensing
- Linux Foundation
- SBOM
- Standards
website: https://www.spdx.dev/
---
