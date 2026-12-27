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
- description: API for Applied Medical resources (no public spec discovered)
  name: Applied Medical API
  slug: applied-medical-api
artifact_total: 2
common:
- group: other
  href: https://artifacts.apis.io/applied-medical-resources/hosts/applied-medical-resources-hosts.yml
  title: ''
  type: Hosts
  url: hosts/applied-medical-resources-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://appliedmedical.com/Legal/TermsOfSale
- group: operate
  title: ''
  type: Support
  url: https://support.appliedmedical.com/sp
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://appliedmedical.com/Legal/PrivacyPolicy
- group: company
  title: ''
  type: Newsroom
  url: https://appliedmedical.com/WhoWeAre/News
- group: auth
  href: https://artifacts.apis.io/applied-medical-resources/security/applied-medical-resources-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/applied-medical-resources-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://appliedmedical.com/
- group: commercial
  href: https://artifacts.apis.io/applied-medical-resources/terms/applied-medical-resources-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/applied-medical-resources-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/applied-medical-resources/privacy/applied-medical-resources-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/applied-medical-resources-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/applied-medical-resources/eligibility/applied-medical-resources-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/applied-medical-resources-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/applied-medical-resources/data-license/applied-medical-resources-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/applied-medical-resources-data-license.yml
coverage:
  checked: 2026-09-25
  detail: No OpenAPI, AsyncAPI, GraphQL, or other contract found on api.appliedmedical.com or related hosts.
  evidence:
  - status: 404
    url: https://api.appliedmedical.com/openapi.json
  - status: 404
    url: https://api.appliedmedical.com/openapi.yaml
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-09-25'
description: Applied Medical Resources, a division of the global Applied Medical group, designs and manufactures innovative medical devices for minimally invasive surgery across a range of specialties. The privately‑held company focuses on improving patient outcomes through advanced technology, education, and support for healthcare professionals. With a worldwide presence, it serves hospitals and clinics, offering products that enhance surgical precision, reduce recovery times, and lower overall healthcare costs while maintaining high standards of safety and efficacy.
image: https://appliedmedicalus-cdn-prd.azureedge.net/IMG/Applied-Medical-Preview-Default.png
layout: provider
modified: '2026-09-25'
name: Applied Medical Resources
nav: Providers
network: true
overview: 'Applied Medical Resources is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Medical, Devices, Healthcare, and Surgery.


  Applied Medical Resources'' developer surface includes support and 10 more developer resources.'
random_paper: 11
score:
  band: emerging
  composite: 13.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.64
      facet: regulatory
      mean: 12.1
      score: 7.8
      weight: 0.15
    base: 13.69
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.05
  coverage:
    artifact_dirs: 13
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 29.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 4.7
    discoverability: 67.9
    operational_transparency: 0.0
  previous_composite: 13.0
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 7.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/applied-medical-resources/applied-medical-resources-2026-12-08T192532.png
security:
- kind: domain-security
  name: Applied Medical Resources Domain Security
  slug: applied-medical-resources-domain-security
  summary_line: TLSv1.3 · DMARC
slug: applied-medical-resources
tags:
- Company
- Medical
- Devices
- Healthcare
- Surgery
website: https://appliedmedical.com/
---
