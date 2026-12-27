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
  href: https://artifacts.apis.io/matrixcalculator-net/hosts/matrixcalculator-net-hosts.yml
  title: ''
  type: Hosts
  url: hosts/matrixcalculator-net-hosts.yml
- group: other
  href: https://artifacts.apis.io/matrixcalculator-net/vendors/matrixcalculator-net-vendors.yml
  title: ''
  type: Vendors
  url: vendors/matrixcalculator-net-vendors.yml
- group: auth
  href: https://artifacts.apis.io/matrixcalculator-net/security/matrixcalculator-net-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/matrixcalculator-net-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://matrixcalculator.net/
- group: docs
  title: ''
  type: Documentation
  url: https://matrixcalculator.net/en/how-matrix-calculator-works
- group: company
  title: ''
  type: About
  url: https://matrixcalculator.net/en/about-us
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://matrixcalculator.net/en/chrome-extension-privacy-policy
coverage:
  checked: '2026-11-18'
  detail: The site provides only a matrix calculator web UI with no public API documentation.
  evidence:
  - status: 200
    url: https://matrixcalculator.net/
  reason: not-a-software-company
  state: none
created: '2026-11-18'
description: MatrixCalculator.net provides a free online matrix calculator with step‑by‑step explanations, tutorials, and practice tools. It helps learners compute matrix operations such as multiplication, addition, determinant, inverse, and more, while offering visual guides and interactive tutors to deepen understanding of linear algebra concepts.
layout: provider
modified: '2026-11-18'
name: Matrix Calculator
nav: Providers
network: true
overview: 'Matrix Calculator is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Mathematics, Education, Calculator, and Linear Algebra.


  Matrix Calculator''s developer surface includes documentation and 6 more developer resources.'
random_paper: 19
score:
  band: minimal
  composite: 5.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.04
      facet: regulatory
      mean: 18.4
      score: 4.8
      weight: 0.15
    base: 7.13
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 5.09
  coverage:
    artifact_dirs: 7
    catalog_earned: 20.0
    catalog_earned_first_party: 0.0
    catalog_gap: 95.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 9.3
    discoverability: 35.7
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 5.1
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 4.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/matrixcalculator-net/matrixcalculator-net-2026-12-08T230334.png
security:
- kind: domain-security
  name: Matrix Calculator Domain Security
  slug: matrixcalculator-net-domain-security
  summary_line: TLSv1.3
slug: matrixcalculator-net
tags:
- Mathematics
- Education
- Calculator
- Linear Algebra
website: https://matrixcalculator.net/
---
