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
  href: https://artifacts.apis.io/inari-medical/hosts/inari-medical-hosts.yml
  title: ''
  type: Hosts
  url: hosts/inari-medical-hosts.yml
- group: other
  href: https://artifacts.apis.io/inari-medical/vendors/inari-medical-vendors.yml
  title: ''
  type: Vendors
  url: vendors/inari-medical-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.inarimedical.com/terms-and-conditions-of-sale
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/InariMedical
- group: auth
  href: https://artifacts.apis.io/inari-medical/security/inari-medical-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/inari-medical-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.inarimedical.com
coverage:
  checked: '2026-12-04'
  detail: The provider’s developer site provides HTML documentation but no machine‑readable OpenAPI/GraphQL/AsyncAPI spec.
  evidence:
  - status: 200
    url: https://www.inarimedical.com/developers
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-04'
description: Inari Medical is a medical device company focused on innovative solutions for the treatment of venous diseases. Their product portfolio includes the FlowTriever and ClotTriever systems, among others, designed to improve outcomes for patients with pulmonary embolism and deep vein thrombosis. The company emphasizes patient-first care and provides extensive clinical research, education programs, and global support across the United States, Europe, the Middle East, Africa, Asia-Pacific, and Canada.
layout: provider
modified: '2026-12-04'
name: Inari Medical
nav: Providers
network: true
overview: Inari Medical is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Medical Devices, Vascular Health, Innovation, and Patient Care.
random_paper: 15
score:
  band: minimal
  composite: 5.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.96
      facet: regulatory
      mean: 12.1
      score: 5.7
      weight: 0.15
    base: 6.78
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 5.82
  coverage:
    artifact_dirs: 8
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 44.6
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 5.8
  provenance:
    mcp: derived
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
screenshot: https://apis.io/screenshots/inari-medical/inari-medical-2026-12-08T220243.png
security:
- kind: domain-security
  name: Inari Medical Domain Security
  slug: inari-medical-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: inari-medical
tags:
- Company
- Medical Devices
- Vascular Health
- Innovation
- Patient Care
website: https://www.inarimedical.com
---
