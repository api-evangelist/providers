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
  href: https://artifacts.apis.io/rysehealth/hosts/rysehealth-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/rysehealth-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.rysehealth.com/resources/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.rysehealth.com/resources/privacy-policy
- group: company
  title: ''
  type: Blog
  url: https://www.rysehealth.com/blog
- group: auth
  href: https://artifacts.apis.io/rysehealth/security/rysehealth-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/rysehealth-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.rysehealth.com
coverage:
  detail: the company publishes no developer documentation host and no machine-readable contract on its own domain
  evidence:
  - status: 403
    url: https://www.rysehealth.com/mcp
  - status: 200
    url: https://www.rysehealth.com
  - status: 403
    url: https://equityzen.com/company/rysehealth
  reason: no-developer-program
  state: none
created: '2026-12-18'
description: Rysehealth is a diabetes care provider offering comprehensive, technology‑enabled endocrinology services across the Baltimore‑Washington area. Their platform combines specialist consultations, continuous glucose monitoring, personalized coaching, and analytics to help patients manage type 2 diabetes. The company emphasizes a patient‑centered approach, community support, and integration of therapeutic and digital tools to improve health outcomes.
layout: provider
modified: '2026-12-18'
name: Rysehealth
nav: Providers
network: true
overview: 'Rysehealth is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Healthcare, Diabetes, Endocrinology, Telehealth, and Patient Care.


  Rysehealth''s developer surface includes engineering blog and 5 more developer resources.'
random_paper: 1
score:
  band: minimal
  composite: 7.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.51
      facet: regulatory
      mean: 12.1
      score: 8.7
      weight: 0.15
    base: 8.32
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.81
  coverage:
    artifact_dirs: 7
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 44.6
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 7.8
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 8.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Rysehealth Domain Security
  slug: rysehealth-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: rysehealth
tags:
- Healthcare
- Diabetes
- Endocrinology
- Telehealth
- Patient Care
website: https://www.rysehealth.com
---
