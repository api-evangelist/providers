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
artifact_total: 1
common:
- group: other
  href: https://artifacts.apis.io/trialjectory-com/hosts/trialjectory-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/trialjectory-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/trialjectory-com/vendors/trialjectory-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/trialjectory-com-vendors.yml
- group: auth
  href: https://artifacts.apis.io/trialjectory-com/security/trialjectory-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/trialjectory-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.trialjectory.com/
coverage:
  detail: the company publishes no developer documentation host and no machine-readable contract on its own domain
  evidence:
  - status: 401
    url: https://api.leal.health/mcp
  - status: 401
    url: https://api.trialjectory.com/mcp
  - status: 403
    url: https://leal.health/mcp
  - status: 200
    url: https://www.trialjectory.com/
  reason: no-developer-program
  state: none
created: '2026-10-22'
description: Leal Health provides an AI‑powered decision support platform that generates personalized lists of advanced cancer treatment options, including clinical trials, for patients based on their diagnosis. The service is free and includes a dedicated patient support team of PhDs, MDs, nurses, and social workers. Leal Health aims to democratize access to unbiased cancer treatments and has facilitated over 3,000,000 treatment matches.
layout: provider
modified: '2026-10-22'
name: Leal Health (fka TrialJectory)
nav: Providers
network: true
overview: Leal Health (fka TrialJectory) is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Cancer Treatment, Decision Support, and Patient Support.
random_paper: 32
score:
  band: minimal
  composite: 1.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.68
      facet: regulatory
      mean: 12.1
      score: 0.9
      weight: 0.15
    base: 3.57
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 1.89
  coverage:
    artifact_dirs: 7
    catalog_earned: 20.0
    catalog_earned_first_party: 0.0
    catalog_gap: 95.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 35.7
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 1.9
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 0.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/trialjectory-com/trialjectory-com-2026-11-03T145054.png
security:
- kind: domain-security
  name: Leal Health (fka TrialJectory) Domain Security
  slug: trialjectory-com-domain-security
  summary_line: TLSv1.3 · DMARC
slug: trialjectory-com
tags:
- Cancer Treatment
- Decision Support
- Patient Support
website: https://www.trialjectory.com/
---
