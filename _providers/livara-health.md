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
api_count: 1
apis:
- description: Livara Health provides virtual musculoskeletal care APIs as described on their documentation site.
  name: Livara Health API
  slug: livara-health-api
artifact_total: 2
common:
- group: design
  href: https://artifacts.apis.io/livara-health/conformance/livara-health-conformance.yml
  title: ''
  type: Conformance
  url: conformance/livara-health-conformance.yml
- group: other
  href: https://artifacts.apis.io/livara-health/hosts/livara-health-hosts.yml
  title: ''
  type: Hosts
  url: hosts/livara-health-hosts.yml
- group: other
  href: https://artifacts.apis.io/livara-health/vendors/livara-health-vendors.yml
  title: ''
  type: Vendors
  url: vendors/livara-health-vendors.yml
- group: auth
  title: ''
  type: TrustCenter
  url: https://trust.livarahealth.com/
- group: auth
  href: https://artifacts.apis.io/livara-health/security/livara-health-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/livara-health-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.livarahealth.com/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.livarahealth.com/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.livarahealth.com/terms-of-use
- group: operate
  title: ''
  type: Support
  url: http://support.livarahealth.com/
- group: operate
  title: ''
  type: Contact
  url: https://member.livarahealth.com/auth
coverage:
  checked: '2026-12-06'
  detail: Documentation is public but no machine‑readable OpenAPI/GraphQL/AsyncAPI spec was found after probing common spec endpoints on api.livarahealth.com.
  evidence:
  - status: 0
    url: https://api.livarahealth.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-06'
description: Livara Health provides virtual musculoskeletal care, offering physician‑led clinical expertise, personalized evidence‑based care plans, and continuous virtual coordination for complex MSK conditions. Acquired by Switchboard Health, Livara continues to improve outcomes through a seamless patient journey from assessment through recovery, aiming to reduce fragmented care and lower healthcare costs.
layout: provider
modified: '2026-12-06'
name: Livara Health
nav: Providers
network: true
overview: 'Livara Health is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Healthcare, Virtual Care, Musculoskeletal, and Telehealth.


  Livara Health''s developer surface includes support and 9 more developer resources.'
random_paper: 34
score:
  band: emerging
  composite: 12.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.6
      facet: regulatory
      mean: 12.1
      score: 16.1
      weight: 0.15
    base: 12.26
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.86
  coverage:
    artifact_dirs: 8
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 23.4
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 4.7
    discoverability: 44.6
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 12.9
  provenance:
    conformance: first-party
    mcp: unknown
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: US
      standard: hipaa
    jurisdictions_satisfied: 1
    matched_via: tags
    regime: Health
    regime_id: health
    score: 16.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/livara-health/livara-health-2026-12-08T224947.png
security:
- kind: domain-security
  name: Livara Health Domain Security
  slug: livara-health-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: livara-health
tags:
- Healthcare
- Virtual Care
- Musculoskeletal
- Telehealth
website: https://www.livarahealth.com/
---
