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
    markdown_negotiation: true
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
  score: 0.7
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: other
  href: https://artifacts.apis.io/added-health/hosts/added-health-hosts.yml
  title: ''
  type: Hosts
  url: hosts/added-health-hosts.yml
- group: auth
  href: https://artifacts.apis.io/added-health/security/added-health-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/added-health-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.addedhealth.com/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://addedhealth.com/privacy-policy
- group: other
  title: ''
  type: CookiePolicy
  url: https://addedhealth.com/cookie-policy
- group: docs
  title: ''
  type: Documentation
  url: https://addedhealth.com/
- group: other
  href: https://artifacts.apis.io/added-health/privacy/added-health-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/added-health-privacy-policy.yml
coverage:
  checked: '2026-10-29'
  detail: Added Health does not provide a developer program or public API documentation.
  evidence:
  - status: 200
    url: https://www.addedhealth.com/
  - status: 0
    url: https://api.addedhealth.com/
  reason: no-developer-program
  state: none
created: '2026-10-29'
description: Added Health provides private, proactive primary care services in London and Oxford, offering relationship‑based, technology‑backed clinics that focus on whole‑person health. The company emphasizes a human‑first approach, continuous learning, and personalized care without commissions or kickbacks. Their model integrates narrative intelligence to capture patient stories, aiming to improve diagnosis accuracy and deliver precise, preventive healthcare.
image: https://framerusercontent.com/assets/kaSnVdBWjJGEFhYZULpkIKefrgA.png
layout: provider
modified: '2026-10-29'
name: Added Health
nav: Providers
network: true
overview: 'Added Health is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Healthcare, Primary Care, Proactive Health, and London.


  Added Health''s developer surface includes documentation and 6 more developer resources.'
random_paper: 13
score:
  band: minimal
  composite: 8.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.96
      facet: regulatory
      mean: 12.1
      score: 5.7
      weight: 0.15
    base: 9.24
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.28
  coverage:
    artifact_dirs: 8
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 12.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 9.3
    discoverability: 48.2
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 8.3
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 5.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/added-health/added-health-2026-11-03T120243.png
security:
- kind: domain-security
  name: Added Health Domain Security
  slug: added-health-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: added-health
tags:
- Company
- Healthcare
- Primary Care
- Proactive Health
- London
- Oxford
website: https://www.addedhealth.com/
---
