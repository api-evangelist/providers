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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 0.0
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: other
  href: https://artifacts.apis.io/hirebolt/hosts/hirebolt-hosts.yml
  title: ''
  type: Hosts
  url: hosts/hirebolt-hosts.yml
- group: other
  href: https://artifacts.apis.io/hirebolt/vendors/hirebolt-vendors.yml
  title: ''
  type: Vendors
  url: vendors/hirebolt-vendors.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Hirebolt
- group: auth
  href: https://artifacts.apis.io/hirebolt/security/hirebolt-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/hirebolt-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://hirebolt.com/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/hireboltt
created: '2026-12-16'
description: Hirebolt is a Y Combinator-backed company that supplies frontier AI labs and AI companies with human intelligence on demand -- specialist talent, AI training workflows (expert data, evaluation and model training contributors) and AI-native engineering capacity drawn from a global network of vetted contributors, engineers and domain experts. Its site (hirebolt.com) routes hiring and project requests to Index.dev. No public API, developer documentation or API reference is published on hirebolt.com.
image: https://hirebolt.com/hirebolt-logo.png
layout: provider
modified: '2026-12-16'
name: Hirebolt
nav: Providers
network: true
overview: Hirebolt is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, AI Training Data, Talent Marketplace, and Hiring.
plans:
- name: Hirebolt Plans Pricing
  plan_count: 0
  slug: hirebolt-plans-pricing
random_paper: 17
score:
  band: minimal
  composite: 3.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.07
      facet: regulatory
      mean: 15.1
      score: 1.3
      weight: 0.15
    base: 5.44
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 3.37
  coverage:
    artifact_dirs: 9
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.2
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 48.2
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 3.2
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 1.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Hirebolt Domain Security
  slug: hirebolt-domain-security
  summary_line: TLSv1.3 · DMARC
slug: hirebolt
tags:
- Company
- Artificial Intelligence
- AI Training Data
- Talent Marketplace
- Hiring
- Engineering Services
- Y Combinator
website: https://hirebolt.com/
---
