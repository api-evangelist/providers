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
  href: https://artifacts.apis.io/augment-inc/hosts/augment-inc-hosts.yml
  title: ''
  type: Hosts
  url: hosts/augment-inc-hosts.yml
- group: other
  href: https://artifacts.apis.io/augment-inc/vendors/augment-inc-vendors.yml
  title: ''
  type: Vendors
  url: vendors/augment-inc-vendors.yml
- group: auth
  href: https://artifacts.apis.io/augment-inc/security/augment-inc-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/augment-inc-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://augmentinc.co
created: '2026-12-09'
description: Augment Inc. is an Austin, Texas startup in the Y Combinator Summer 2024 batch, founded in 2024 by Rithwik Pattikonda. Its website says the company is currently in stealth and is "capturing the world's economic value" (its YC tagline is "Everything. All at once."). The only product it links to publicly is PassFirst Academy (passfirstacademy.com), which sells exam prep for trade credentials such as NCCCO crane, ICC inspector and FAA mechanic exams. Its YC launches include Vinny, an AI phone line for restaurants. The site publishes no developer documentation, API, docs, blog or pricing pages; the only contact it lists is hello@augmentinc.co.
image: https://bookface-images.s3.amazonaws.com/small_logos/ed7adf2496c4443a8cb1ccf4a4aba4e346b8d33c.png
layout: provider
modified: '2026-12-09'
name: Augment Inc.
nav: Providers
network: true
overview: Augment Inc. is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Startups, Y Combinator, Stealth, and Exam Preparation.
plans:
- name: Augment Inc. Plans Pricing
  plan_count: 0
  slug: augment-inc-plans-pricing
random_paper: 32
rate_limits:
- limit_count: 0
  name: Augment Inc. Rate Limits
  slug: augment-inc-rate-limits
score:
  band: minimal
  composite: 2.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.18
      facet: regulatory
      mean: 18.4
      score: 3.9
      weight: 0.15
    base: 4.82
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 2.65
  coverage:
    artifact_dirs: 10
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 48.2
    operational_transparency: 0.0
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
    regime: Education & Research
    regime_id: education
    score: 3.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Augment Inc. Domain Security
  slug: augment-inc-domain-security
  summary_line: TLSv1.3 · HSTS
slug: augment-inc
tags:
- Company
- Startups
- Y Combinator
- Stealth
- Exam Preparation
- Education
- Artificial Intelligence
website: https://augmentinc.co
---
