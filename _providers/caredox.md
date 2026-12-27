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
  href: https://artifacts.apis.io/caredox/hosts/caredox-hosts.yml
  title: ''
  type: Hosts
  url: hosts/caredox-hosts.yml
- group: other
  href: https://artifacts.apis.io/caredox/vendors/caredox-vendors.yml
  title: ''
  type: Vendors
  url: vendors/caredox-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://schoolcare.com/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://schoolcare.com/privacy-policy
- group: company
  title: ''
  type: Newsroom
  url: https://schoolcare.com/newsroom
- group: other
  title: ''
  type: Leadership
  url: https://schoolcare.com/team
- group: auth
  href: https://artifacts.apis.io/caredox/security/caredox-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/caredox-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://schoolcare.com
- group: commercial
  href: https://artifacts.apis.io/caredox/terms/caredox-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/caredox-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/caredox/eligibility/caredox-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/caredox-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/caredox/ai-preferences/caredox-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/caredox-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/caredox/data-license/caredox-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/caredox-data-license.yml
created: '2026-10-07'
description: SchoolCare provides a unified Student Health Record Platform for K‑12 schools, parents, and healthcare providers. It enables secure digital charting of student health information, immunizations, medications, and care coordination, complying with HIPAA and FERPA. The solution connects families and school staff to streamline health data management and improve student wellbeing across districts.
image: https://caredox-assets.caredox.com/assets/schoolcareImages/link-preview/artwork-3%403x.png
layout: provider
modified: '2026-10-07'
name: SchoolCare
nav: Providers
network: true
overview: SchoolCare is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Education, Health, Software-as-a-Service, K-12, and Student Records.
random_paper: 22
score:
  band: minimal
  composite: 9.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.15
      facet: regulatory
      mean: 18.4
      score: 10.7
      weight: 0.15
    base: 10.72
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.57
  coverage:
    artifact_dirs: 12
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 51.8
    operational_transparency: 0.0
  previous_composite: 9.6
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 10.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/caredox/caredox-2026-11-03T123322.png
security:
- kind: domain-security
  name: SchoolCare Domain Security
  slug: caredox-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: caredox
tags:
- Education
- Health
- Software-as-a-Service
- K-12
- Student Records
website: https://schoolcare.com
---
