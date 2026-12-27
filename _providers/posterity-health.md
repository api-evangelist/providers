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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 18.3
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: agent
  href: https://artifacts.apis.io/posterity-health/llms/posterity-health-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/posterity-health-llms.txt
- group: agent
  href: https://artifacts.apis.io/posterity-health/well-known/posterity-health-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/posterity-health-well-known.yml
- group: other
  href: https://artifacts.apis.io/posterity-health/hosts/posterity-health-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/posterity-health-hosts.yml
- group: other
  href: https://artifacts.apis.io/posterity-health/vendors/posterity-health-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/posterity-health-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://posterityhealth.com/terms-of-use/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://posterityhealth.com/privacy-policy/
- group: company
  title: ''
  type: Blog
  url: https://posterityhealth.com/blog/
- group: auth
  href: https://artifacts.apis.io/posterity-health/security/posterity-health-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/posterity-health-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://posterityhealth.com/
coverage:
  checked: '2026-12-19'
  detail: No public API documentation or machine-readable contract was found for Posterity Health.
  evidence:
  - status: 0
    url: https://api.posterityhealth.com/openapi.json
  reason: tenant-only
  state: none
created: '2026-12-19'
description: Posterity Health provides men's health and fertility services, specializing in vasectomy, vasectomy reversal, and comprehensive male reproductive care. The company operates a network of clinics offering expert evaluation, semen analysis, and personalized treatment plans, while also supporting partner healthcare providers through collaborative programs. Their platform includes patient portals, telemedicine options, and educational resources to improve access to reproductive health services.
image: https://posterityhealth.com/wp-content/uploads/2025/08/Posterity_Preview.png
layout: provider
modified: '2026-12-19'
name: Posterity Health
nav: Providers
network: true
overview: 'Posterity Health is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Health, Fertility, Men''s Health, Reproductive Care, and Telehealth.


  Posterity Health''s developer surface includes engineering blog and 8 more developer resources.'
random_paper: 6
score:
  band: minimal
  composite: 9.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.01
      facet: regulatory
      mean: 12.1
      score: 12.2
      weight: 0.15
    base: 9.4
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.42
  coverage:
    artifact_dirs: 8
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 55.4
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 9.4
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 12.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Posterity Health Domain Security
  slug: posterity-health-domain-security
  summary_line: TLSv1.3 · DMARC
slug: posterity-health
tags:
- Health
- Fertility
- Men's Health
- Reproductive Care
- Telehealth
website: https://posterityhealth.com/
---
