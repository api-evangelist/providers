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
  href: https://artifacts.apis.io/ilant-health/hosts/ilant-health-hosts.yml
  title: ''
  type: Hosts
  url: hosts/ilant-health-hosts.yml
- group: other
  href: https://artifacts.apis.io/ilant-health/vendors/ilant-health-vendors.yml
  title: ''
  type: Vendors
  url: vendors/ilant-health-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.ilanthealth.com/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.ilanthealth.com/privacy-policy
- group: auth
  href: https://artifacts.apis.io/ilant-health/security/ilant-health-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ilant-health-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.ilanthealth.com/
coverage:
  checked: '2026-12-04'
  detail: OpenAPI endpoint https://api.ilanthealth.com/openapi.json returned 401, indicating no public spec.
  evidence:
  - status: 401
    url: https://api.ilanthealth.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-03'
description: Ilant Health delivers obesity and cardiometabolic care programs for individuals, employers, and health plans. It combines a multidisciplinary team of board‑certified providers, behavioral health specialists, dietitians, and peer navigators with proprietary technology that creates personalized treatment paths. The service includes lifestyle modification, medication, metabolic surgery, and condition management, aiming to improve health outcomes and control costs.
image: https://cdn.prod.website-files.com/6a0c859e2882b1f862f7b2b6/6a19f1f423f454f69d969973_G.png
layout: provider
modified: '2026-12-03'
name: Ilant Health
nav: Providers
network: true
overview: Ilant Health is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Obesity Care, Cardiometabolic Care, Employer Benefits, Health Plan Partnerships, and Weight Management.
random_paper: 11
score:
  band: minimal
  composite: 7.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.38
      facet: regulatory
      mean: 12.1
      score: 9.6
      weight: 0.15
    base: 8.22
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.85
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
    developer_ergonomics: 0.0
    discoverability: 48.2
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 7.8
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 9.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/ilant-health/ilant-health-2026-12-08T220004.png
security:
- kind: domain-security
  name: Ilant Health Domain Security
  slug: ilant-health-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: ilant-health
tags:
- Obesity Care
- Cardiometabolic Care
- Employer Benefits
- Health Plan Partnerships
- Weight Management
website: https://www.ilanthealth.com/
---
