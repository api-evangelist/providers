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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: signal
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 19.4
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Provides patient and clinician resources for the ReActiv8 neurostimulation system. Documentation is available at the patient information page. No public machine‑readable API contract was found.
  name: Mainstay Medical API
  slug: mainstay-medical-api
artifact_total: 3
common:
- group: auth
  title: ''
  type: Security
  url: https://clarity.com/vdp
- group: design
  href: https://artifacts.apis.io/mainstay-medical/conformance/mainstay-medical-conformance.yml
  title: ''
  type: Conformance
  url: conformance/mainstay-medical-conformance.yml
- group: agent
  href: https://artifacts.apis.io/mainstay-medical/well-known/mainstay-medical-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/mainstay-medical-well-known.yml
- group: other
  href: https://artifacts.apis.io/mainstay-medical/hosts/mainstay-medical-hosts.yml
  title: ''
  type: Hosts
  url: hosts/mainstay-medical-hosts.yml
- group: other
  href: https://artifacts.apis.io/mainstay-medical/vendors/mainstay-medical-vendors.yml
  title: ''
  type: Vendors
  url: vendors/mainstay-medical-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://mainstaymedical.com/terms-of-use/
- group: operate
  title: ''
  type: Support
  url: https://support.mainstaymedical.com/support/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://mainstaymedical.com/privacy-policy/
- group: company
  title: ''
  type: Newsroom
  url: https://mainstaymedical.com/news
- group: company
  title: ''
  type: Blog
  url: https://mainstaymedical.com/blog/
- group: auth
  href: https://artifacts.apis.io/mainstay-medical/security/mainstay-medical-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/mainstay-medical-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/mainstay-medical/security/mainstay-medical-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/mainstay-medical-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://mainstaymedical.com
coverage:
  checked: '2026-12-15'
  detail: No public machine‑readable API contract was discovered despite a patient information page.
  evidence:
  - status: 200
    url: https://mainstaymedical.com/patient-information
  reason: no-developer-program
  state: none
created: '2026-12-15'
description: Mainstay Medical develops and commercializes the ReActiv8 restorative neurostimulation system, a minimally invasive therapy for chronic low back pain. The company provides detailed product information, clinical data, patient resources, and investor relations content through its website, supporting healthcare professionals and patients seeking innovative pain management solutions.
image: https://mainstaymedical.com/wp-content/uploads/2025/10/Mainstay-Medical-_-Restorative-Neurostimulation™-1-1.jpg
layout: provider
modified: '2026-12-15'
name: Mainstay Medical
nav: Providers
network: true
overview: 'Mainstay Medical is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Medical Devices, Neurostimulation, Chronic Pain, Healthcare, and Medical Technology.


  Mainstay Medical''s developer surface includes support, engineering blog, and 11 more developer resources.'
random_paper: 34
score:
  band: emerging
  composite: 16.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.16
      facet: regulatory
      mean: 12.1
      score: 26.5
      weight: 0.15
    base: 14.11
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 16.27
  coverage:
    artifact_dirs: 7
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 58.9
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 16.3
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    - jurisdiction: US
      standard: hipaa
    jurisdictions_satisfied: 2
    matched_via: tags
    regime: Health
    regime_id: health
    score: 26.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Mainstay Medical Domain Security
  slug: mainstay-medical-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Mainstay Medical Vulnerability Disclosure
  slug: mainstay-medical-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: mainstay-medical
tags:
- Medical Devices
- Neurostimulation
- Chronic Pain
- Healthcare
- Medical Technology
website: https://mainstaymedical.com
---
