---
access_model:
  confidence: low
  label: Paid
  onboarding: unknown
  pricing: paid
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
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/tapcheck/plans/tapcheck-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/tapcheck-plans-pricing.yml
- group: auth
  title: ''
  type: Compliance
  url: https://trust.tapcheck.com/
- group: agent
  href: https://artifacts.apis.io/tapcheck/llms/tapcheck-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/tapcheck-llms.txt
- group: other
  href: https://artifacts.apis.io/tapcheck/hosts/tapcheck-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/tapcheck-hosts.yml
- group: other
  href: https://artifacts.apis.io/tapcheck/vendors/tapcheck-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/tapcheck-vendors.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.tapcheck.com/privacy-policy
- group: commercial
  title: ''
  type: Pricing
  url: https://www.tapcheck.com/pricing
- group: company
  title: ''
  type: Newsroom
  url: https://www.tapcheck.com/press
- group: company
  title: ''
  type: Blog
  url: https://www.tapcheck.com/blog
- group: docs
  title: ''
  type: Documentation
  url: https://dev.tapcheck.com/
- group: auth
  href: https://artifacts.apis.io/tapcheck/security/tapcheck-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/tapcheck-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/tapcheck/security/tapcheck-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/tapcheck-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.tapcheck.com/
coverage:
  checked: '2026-12-23'
  detail: Homepage provides human docs but no machine‑readable OpenAPI spec was found.
  evidence:
  - status: 200
    url: https://www.tapcheck.com
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-23'
description: Tapcheck provides earned wage access, allowing employees to receive a portion of their earned wages instantly, without cost to employers. The platform integrates with payroll systems and offers same‑day pay, aiming to improve financial wellbeing and reduce turnover. Tapcheck’s solution is built for both businesses and workers, delivering a simple, user‑friendly experience for accessing earned wages when needed.
image: https://cdn.prod.website-files.com/6660b1bf1033742a5a9addaf/66b5c2595aed20516284f9a0_OpenGraph.png
layout: provider
modified: '2026-12-23'
name: Tapcheck
nav: Providers
network: true
overview: 'Tapcheck is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Earned Wage Access, Payroll Integration, Employee Benefits, On-Demand Pay, and Financial Education.


  Tapcheck''s developer surface includes pricing, engineering blog, documentation, and 10 more developer resources.'
plans:
- name: Tapcheck Plans Pricing
  plan_count: 2
  slug: tapcheck-plans-pricing
random_paper: 35
score:
  band: emerging
  composite: 16.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.01
      facet: regulatory
      mean: 18.4
      score: 11.7
      weight: 0.15
    base: 17.39
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 16.39
  coverage:
    artifact_dirs: 9
    catalog_earned: 35.0
    catalog_earned_first_party: 8.0
    catalog_gap: 80.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 46.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 11.6
    discoverability: 57.1
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 11.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Tapcheck Domain Security
  slug: tapcheck-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Tapcheck Trust Center
  slug: tapcheck-trust-center
  summary_line: SOC 2, ISO 27001, ISO 27017, ISO 27018, FedRAMP, GDPR
slug: tapcheck
tags:
- Earned Wage Access
- Payroll Integration
- Employee Benefits
- On-Demand Pay
- Financial Education
website: https://www.tapcheck.com/
---
