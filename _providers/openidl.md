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
- description: API for accessing openIDL resources and frameworks for standardized, blockchain-based insurance data sharing between carriers and regulators.
  name: openIDL API
  slug: openidl-api
artifact_total: 5
common:
- group: commercial
  href: https://artifacts.apis.io/openidl/plans/openidl-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/openidl-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/openidl/rate-limits/openidl-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/openidl-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/openidl/finops/openidl-finops.yml
  title: ''
  type: FinOps
  url: finops/openidl-finops.yml
- group: company
  title: ''
  type: Website
  url: https://openidl.org
- group: auth
  href: https://artifacts.apis.io/openidl/security/openidl-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/openidl-domain-security.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/openidl
- group: docs
  title: openIDL Documentation
  type: Documentation
  url: https://openidl.org/
- group: build
  title: openIDL GitHub
  type: GitHubOrg
  url: https://github.com/openidl-org
- group: company
  title: ''
  type: Blog
  url: https://openidl.org/feed/
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://openidl.org/.well-known/agent-skills/index.json
created: '2026-03-16'
description: openIDL (Open Insurance Data Link) is a Linux Foundation project developing standardized, interoperable data frameworks for the insurance industry. It uses blockchain technology to enable secure, privacy-preserving data sharing between insurance carriers and regulators.
finops:
- has_sources: false
  method: generated
  name: openIDL Finops
  primary_unit: request
  service_category: API
  slug: openidl-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/openidl.png
layout: provider
modified: '2026-09-16'
name: openIDL
nav: Providers
network: true
overview: 'openIDL is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Blockchain, Data, Insurance, and Linux Foundation.


  openIDL''s developer surface includes documentation, engineering blog, and 8 more developer resources.'
plans:
- name: openIDL Plans Pricing
  plan_count: 3
  slug: openidl-plans-pricing
random_paper: 27
rate_limits:
- limit_count: 5
  name: openIDL Rate Limits
  slug: openidl-rate-limits
score:
  band: minimal
  composite: 9.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.04
      facet: regulatory
      mean: 16.6
      score: 3.0
      weight: 0.15
    base: 11.95
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.91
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
    operational_transparency: 11.9
  previous_composite: 9.9
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Insurance
    regime_id: insurance
    score: 3.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/openidl/openidl-2026-06-20T191005.png
security:
- kind: domain-security
  name: openIDL Domain Security
  slug: openidl-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: openidl
tags:
- Blockchain
- Data
- Insurance
- Linux Foundation
website: https://openidl.org
---
