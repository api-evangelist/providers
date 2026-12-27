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
  href: https://artifacts.apis.io/embold-health/hosts/embold-health-hosts.yml
  title: ''
  type: Hosts
  url: hosts/embold-health-hosts.yml
- group: other
  href: https://artifacts.apis.io/embold-health/vendors/embold-health-vendors.yml
  title: ''
  type: Vendors
  url: vendors/embold-health-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://emboldhealth.com/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://emboldhealth.com/privacy-statement
- group: company
  title: ''
  type: Newsroom
  url: https://emboldhealth.com/news
- group: company
  title: ''
  type: Blog
  url: https://emboldhealth.com/resources/blog/why-the-right-care-matters
- group: auth
  href: https://artifacts.apis.io/embold-health/security/embold-health-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/embold-health-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://emboldhealth.com/
coverage:
  checked: '2026-12-01'
  detail: Documentation pages return HTML shells with no machine‑readable OpenAPI spec.
  evidence:
  - status: 200
    url: https://sandbox.emboldhealth.com/redoc
  reason: js-rendered-docs
  state: unreadable
created: '2026-12-01'
description: Embold Health provides data-driven healthcare analytics and AI-powered tools for employers, health plans, and providers. Their platform delivers quality metrics, performance insights, and member engagement solutions to improve outcomes and reduce costs across the US healthcare system.
image: https://cdn.prod.website-files.com/6571e1217b93c23c1a0875d3/66d9e6da2a422e7a8a035a6d_aa61ac2e9a28c9e1ddfd28bc7aca18e9_EmboldHealth-Banner-1200x630px.png
layout: provider
modified: '2026-12-01'
name: Embold Health
nav: Providers
network: true
overview: 'Embold Health is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Healthcare, Analytics, Artificial Intelligence, Quality Metrics, and Employer Solutions.


  Embold Health''s developer surface includes engineering blog and 7 more developer resources.'
random_paper: 22
score:
  band: minimal
  composite: 8.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.59
      facet: regulatory
      mean: 12.1
      score: 8.2
      weight: 0.15
    base: 8.86
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.27
  coverage:
    artifact_dirs: 7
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
    discoverability: 50.0
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 8.3
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 8.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Embold Health Domain Security
  slug: embold-health-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: embold-health
tags:
- Healthcare
- Analytics
- Artificial Intelligence
- Quality Metrics
- Employer Solutions
website: https://emboldhealth.com/
---
