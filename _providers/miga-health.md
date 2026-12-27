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
  href: https://artifacts.apis.io/miga-health/hosts/miga-health-hosts.yml
  title: ''
  type: Hosts
  url: hosts/miga-health-hosts.yml
- group: other
  href: https://artifacts.apis.io/miga-health/vendors/miga-health-vendors.yml
  title: ''
  type: Vendors
  url: vendors/miga-health-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.migahealth.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.migahealth.com/privacy
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/MigaHealth
- group: auth
  href: https://artifacts.apis.io/miga-health/security/miga-health-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/miga-health-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.migahealth.com/
coverage:
  checked: '2026-12-16'
  detail: Miga Health provides health programs and does not expose a public API surface.
  evidence:
  - status: 200
    url: https://www.migahealth.com/
  reason: not-a-software-company
  state: none
created: '2026-12-16'
description: Miga Health provides a heart health program offering best-in-class care for obesity, high blood pressure, diabetes, and high cholesterol. Their mission is to help people lead long, healthy lives by preventing heart attacks and strokes, delivering accessible preventive care and personalized health management solutions.
image: https://cdn.prod.website-files.com/645a38a7b16ec582478a9d5f/65553935fda5cd9e1cbd250f_OG-Image-A.png
layout: provider
modified: '2026-12-16'
name: Miga Health
nav: Providers
network: true
overview: Miga Health is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Health, Cardiology, Preventive Care, Digital Health, and Company.
random_paper: 9
score:
  band: minimal
  composite: 8.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.42
      facet: regulatory
      mean: 12.1
      score: 9.3
      weight: 0.15
    base: 8.84
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.42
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
    developer_ergonomics: 0.0
    discoverability: 48.2
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 8.4
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 9.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Miga Health Domain Security
  slug: miga-health-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: miga-health
tags:
- Health
- Cardiology
- Preventive Care
- Digital Health
- Company
website: https://www.migahealth.com/
---
