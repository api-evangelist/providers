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
  href: https://artifacts.apis.io/helloresolve-com/hosts/helloresolve-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/helloresolve-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/helloresolve-com/vendors/helloresolve-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/helloresolve-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.helloresolve.com/terms/
- group: operate
  title: ''
  type: Support
  url: https://www.helloresolve.com/help/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.helloresolve.com/privacy/
- group: company
  title: ''
  type: Newsroom
  url: https://www.helloresolve.com/press/
- group: other
  title: ''
  type: Leadership
  url: https://www.helloresolve.com/team/
- group: auth
  href: https://artifacts.apis.io/helloresolve-com/security/helloresolve-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/helloresolve-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: http://helloresolve.com
- group: commercial
  href: https://artifacts.apis.io/helloresolve-com/terms/helloresolve-com-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/helloresolve-com-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/helloresolve-com/privacy/helloresolve-com-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/helloresolve-com-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/helloresolve-com/eligibility/helloresolve-com-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/helloresolve-com-eligibility.yml
coverage:
  checked: '2026-10-24'
  detail: No public API documentation or machine-readable contract was found on the provider's website.
  evidence:
  - status: 404
    url: https://www.helloresolve.com/openapi.json
  reason: no-developer-program
  state: none
created: '2026-10-23'
description: 'Resolve is a company surfaced via the API Evangelist harvest backlog (source: vc-portfolio; backed by qed-investors) and added to the network as a stub for full-pipeline profiling.'
image: https://www.helloresolve.com/wp-content/uploads/2019/03/usatoday-2.png
layout: provider
modified: '2026-10-23'
name: Resolve
nav: Providers
network: true
overview: 'Resolve is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Debt Relief, Financial Health, and Bankruptcy.


  Resolve''s developer surface includes support and 11 more developer resources.'
random_paper: 24
score:
  band: minimal
  composite: 9.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.78
      facet: regulatory
      mean: 12.1
      score: 6.9
      weight: 0.15
    base: 9.87
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.09
  coverage:
    artifact_dirs: 11
    catalog_earned: 17.0
    catalog_earned_first_party: 0.0
    catalog_gap: 98.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 4.7
    discoverability: 33.9
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 9.1
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 6.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/helloresolve-com/helloresolve-com-2026-11-03T133345.png
security:
- kind: domain-security
  name: Resolve Domain Security
  slug: helloresolve-com-domain-security
  summary_line: no transport/DNS hardening detected
slug: helloresolve-com
tags:
- Debt Relief
- Financial Health
- Bankruptcy
website: http://helloresolve.com
---
