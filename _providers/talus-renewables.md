---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 2.5
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 3
common:
- group: other
  href: https://artifacts.apis.io/talus-renewables/hosts/talus-renewables-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/talus-renewables-hosts.yml
- group: other
  href: https://artifacts.apis.io/talus-renewables/vendors/talus-renewables-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/talus-renewables-vendors.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/TalusAG
- group: auth
  href: https://artifacts.apis.io/talus-renewables/security/talus-renewables-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/talus-renewables-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.talusag.com/
- group: company
  title: ''
  type: Newsroom
  url: https://www.talusag.com/news
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.talusag.com/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.talusag.com/terms-of-use
created: '2026-12-23'
description: Talus Renewables, Inc., operating as TalusAg, is an agriculture technology and energy infrastructure company that builds modular, containerized and autonomous green ammonia systems. Its technology produces ammonia at or near the point of use from power, water and air, giving local farming communities, mining sites and maritime shipping a domestic, lower-cost and more reliable supply of nitrogen fertilizer and fuel. The company does not publish a public developer API.
image: https://cdn.prod.website-files.com/63e9d2dd3264854461e894e8/659cfe4efdfa874c6a7baf43_OpenGraph.png
layout: provider
modified: '2026-12-24'
name: Talus Renewables
nav: Providers
network: true
overview: Talus Renewables is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Agriculture, Green Ammonia, Renewable Energy, and Fertilizer.
plans:
- name: Talus Renewables Plans Pricing
  plan_count: 0
  slug: talus-renewables-plans-pricing
random_paper: 22
rate_limits:
- limit_count: 0
  name: Talus Renewables Rate Limits
  slug: talus-renewables-rate-limits
score:
  band: minimal
  composite: 8.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.61
      facet: regulatory
      mean: 13.2
      score: 9.1
      weight: 0.15
    base: 9.02
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.41
  coverage:
    artifact_dirs: 10
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 50.0
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 9.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Talus Renewables Domain Security
  slug: talus-renewables-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: talus-renewables
tags:
- Company
- Agriculture
- Green Ammonia
- Renewable Energy
- Fertilizer
- Energy Infrastructure
- Climate Tech
website: https://www.talusag.com/
---
