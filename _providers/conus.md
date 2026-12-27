---
access_model:
  confidence: low
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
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
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 14.8
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: commercial
  href: https://artifacts.apis.io/conus/plans/conus-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/conus-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/conus/well-known/conus-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/conus-well-known.yml
- group: other
  href: https://artifacts.apis.io/conus/hosts/conus-hosts.yml
  title: ''
  type: Hosts
  url: hosts/conus-hosts.yml
- group: start
  title: ''
  type: SignUp
  url: https://conus-med.com/a/manage/register
- group: auth
  href: https://artifacts.apis.io/conus/security/conus-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/conus-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.conus-med.com
- group: docs
  title: ''
  type: Documentation
  url: https://conus-med.com/en/about-us
- group: operate
  title: ''
  type: Support
  url: https://conus-med.com/en/support
- group: commercial
  title: ''
  type: Pricing
  url: https://conus-med.com/en/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://conus-med.com/en/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://conus-med.com/en/privacy
coverage:
  checked: '2026-12-18'
  detail: No public API documentation or machine‑readable contract was found for CONUS.
  evidence:
  - status: 404
    url: https://api.conus-med.com/openapi.json
  reason: no-developer-program
  state: none
created: '2026-12-14'
description: CONUS provides a comprehensive medical knowledge platform that delivers structured educational content, AI‑assisted research tools, and reliable product information for healthcare professionals, students, and manufacturers. Their services include AI‑driven answer retrieval for doctors, device and standard databases for manufacturers, and licensing solutions for hospitals, all aimed at improving safety and efficiency in medical education and practice.
image: https://conus-med.com/images/og-image.png
layout: provider
modified: '2026-12-14'
name: CONUS
nav: Providers
network: true
overview: 'CONUS is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Medical, Education, Artificial Intelligence, and Healthcare.


  CONUS''s developer surface includes signup flow, documentation, support, pricing, and 7 more developer resources.'
plans:
- name: CONUS Plans Pricing
  plan_count: 5
  slug: conus-plans-pricing
random_paper: 32
score:
  band: emerging
  composite: 20.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.05
      facet: regulatory
      mean: 12.1
      score: 12.4
      weight: 0.15
    base: 19.96
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 20.01
  coverage:
    artifact_dirs: 9
    catalog_earned: 39.0
    catalog_earned_first_party: 12.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 14.0
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 20.0
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 12.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: CONUS Domain Security
  slug: conus-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: conus
tags:
- Company
- Medical
- Education
- Artificial Intelligence
- Healthcare
website: https://www.conus-med.com
---
