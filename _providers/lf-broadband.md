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
  score: 2.4
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: 'VOLTHA (Virtual Optical Line Termination Hardware Abstraction) is an open source platform that virtualizes multi-vendor Passive Optical Network (PON) hardware, exposing a vendor-agnostic gRPC API for '
  name: VOLTHA
  slug: voltha
- description: 'SEBA (SDN-Enabled Broadband Access) is a reference design for constructing open broadband networks, providing a thin platform for access-network workloads and integrating VOLTHA, ONOS, and other open '
  name: SEBA
  slug: seba
artifact_total: 6
common:
- group: commercial
  href: https://artifacts.apis.io/lf-broadband/plans/lf-broadband-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/lf-broadband-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/lf-broadband/rate-limits/lf-broadband-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/lf-broadband-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/lf-broadband/finops/lf-broadband-finops.yml
  title: ''
  type: FinOps
  url: finops/lf-broadband-finops.yml
- group: company
  title: ''
  type: Blog
  url: https://lfbroadband.org/blog/
- group: operate
  title: ''
  type: IssueTracker
  url: https://github.com/opencord/voltha/issues
- group: build
  title: ''
  type: CodeOfConduct
  url: https://github.com/opencord/voltha/blob/master/CODE_OF_CONDUCT.md
- group: docs
  title: ''
  type: ContributionGuide
  url: https://github.com/opencord/.github/blob/master/CONTRIBUTING.md
- group: commercial
  title: Apache-2.0
  type: License
  url: https://github.com/opencord/voltha/blob/master/LICENSE
- group: auth
  href: https://artifacts.apis.io/lf-broadband/security/lf-broadband-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/lf-broadband-domain-security.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/lf-broadband
- group: docs
  title: LF Broadband Documentation
  type: Documentation
  url: https://lfbroadband.org/
- group: build
  title: LF Broadband GitHub
  type: GitHubOrg
  url: https://github.com/opencord
- group: company
  title: LF Broadband Website
  type: Website
  url: https://lfbroadband.org/
- group: operate
  title: LF Broadband Support
  type: Support
  url: mailto:support@lfbroadband.org
- group: company
  title: ''
  type: Blog
  url: https://lfbroadband.org/feed/
created: '2026-03-16'
description: LF Broadband is a Linux Foundation Directed Fund established in late 2023 that supports open source broadband networking projects, including reference designs and virtualization tools for broadband access networks. Its flagship projects, SEBA and VOLTHA, virtualize multi-vendor Passive Optical Network (PON) systems and are deployed by major operators such as Deutsche Telekom and Turk Telekom.
finops:
- has_sources: false
  method: generated
  name: LF Broadband Finops
  primary_unit: request
  service_category: API
  slug: lf-broadband-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/lf-broadband.png
layout: provider
modified: '2026-10-06'
name: LF Broadband
nav: Providers
network: true
overview: 'LF Broadband is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Broadband, Linux Foundation, Networking, Telecommunications, and PON.


  LF Broadband''s developer surface includes engineering blog, documentation, support, and 12 more developer resources.'
plans:
- name: LF Broadband Plans Pricing
  plan_count: 3
  slug: lf-broadband-plans-pricing
random_paper: 20
rate_limits:
- limit_count: 5
  name: LF Broadband Rate Limits
  slug: lf-broadband-rate-limits
score:
  band: emerging
  composite: 12.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.91
      facet: regulatory
      mean: 20.4
      score: 1.0
      weight: 0.15
    - against: base
      contribution: 2.75
      facet: open_source
      score: 40.0
      weight: 0.1
    base: 12.52
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.36
  coverage:
    artifact_dirs: 8
    catalog_earned: 38.0
    catalog_earned_first_party: 0.0
    catalog_gap: 77.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 16.3
    discoverability: 64.3
    operational_transparency: 11.9
  open_source:
    applies: true
    score: 40.0
  previous_composite: 12.4
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Telecommunications
    regime_id: telecommunications
    score: 1.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/lf-broadband/lf-broadband-2026-06-20T184447.png
security:
- kind: domain-security
  name: LF Broadband Domain Security
  slug: lf-broadband-domain-security
  summary_line: TLSv1.3 · HSTS
slug: lf-broadband
tags:
- Broadband
- Linux Foundation
- Networking
- Telecommunications
- PON
- Open Source
- SDN
website: https://lfbroadband.org/
---
