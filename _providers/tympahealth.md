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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 2.5
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 3
common:
- group: design
  href: https://artifacts.apis.io/tympahealth/conformance/tympahealth-conformance.yml
  title: ''
  type: Conformance
  url: conformance/tympahealth-conformance.yml
- group: agent
  href: https://artifacts.apis.io/tympahealth/llms/tympahealth-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/tympahealth-llms.txt
- group: agent
  href: https://artifacts.apis.io/tympahealth/well-known/tympahealth-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/tympahealth-well-known.yml
- group: other
  href: https://artifacts.apis.io/tympahealth/hosts/tympahealth-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/tympahealth-hosts.yml
- group: build
  href: https://artifacts.apis.io/tympahealth/integrations/tympahealth-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/tympahealth-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/tympahealth/vendors/tympahealth-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/tympahealth-vendors.yml
- group: build
  href: https://artifacts.apis.io/tympahealth/packages/tympahealth-packages.yml
  title: ''
  type: SDKs
  url: packages/tympahealth-packages.yml
- group: build
  href: https://artifacts.apis.io/tympahealth/packages/tympahealth-packages.yml
  title: ''
  type: Packages
  url: packages/tympahealth-packages.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://tympahealth.com/terms-and-conditions/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/TympaHealth
- group: auth
  href: https://artifacts.apis.io/tympahealth/security/tympahealth-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/tympahealth-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://tympahealth.com/
- group: company
  title: ''
  type: Blog
  url: https://tympahealth.com/blog/
- group: operate
  title: ''
  type: Support
  url: https://support.tympahealth.com/s/
- group: operate
  title: ''
  type: Contact
  url: https://tympahealth.com/contact/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://tympahealth.com/privacy-notice/
- group: company
  title: ''
  type: About
  url: https://tympahealth.com/about-us/
- group: auth
  title: ''
  type: Compliance
  url: https://tympahealth.com/dtac-compliance/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/tympahealth-technologies-ltd/
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/channel/UCVIFQfxi5yN_OMa65-f1CDA
- group: other
  title: ''
  type: EquityZen
  url: https://equityzen.com/company/tympahealth
created: '2026-12-24'
description: TympaHealth (Tympa Health Technologies Ltd., UK) builds the award-winning Tympa system, a smartphone-based ear and hearing health platform that lets clinicians in pharmacies, audiology practices, care homes and allied health settings perform ear examinations, hearing checks and microsuction ear wax removal within local communities. It also runs the Tympa Academy for clinician training and the My Tympa accredited clinic network. No public developer API is advertised on its website.
image: https://tympahealth.com/wp-content/uploads/2025/08/Tympa_Horizontal_Logo_FullColorPositive_RGB-2.png
layout: provider
modified: '2026-12-24'
name: TympaHealth
nav: Providers
network: true
overview: 'TympaHealth is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Healthcare, Hearing Health, Audiology, and Medical Devices.


  TympaHealth''s developer surface includes engineering blog, support, YouTube channel, and 18 more developer resources.'
plans:
- name: TympaHealth Plans Pricing
  plan_count: 0
  slug: tympahealth-plans-pricing
random_paper: 25
rate_limits:
- limit_count: 0
  name: TympaHealth Rate Limits
  slug: tympahealth-rate-limits
score:
  band: emerging
  composite: 17.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.54
      facet: regulatory
      mean: 12.1
      score: 22.4
      weight: 0.15
    base: 15.83
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 17.37
  coverage:
    artifact_dirs: 12
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 23.4
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 14.0
    discoverability: 55.4
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    conformance: first-party
    mcp: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: tags
    regime: Health
    regime_id: health
    score: 22.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: TympaHealth Domain Security
  slug: tympahealth-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: tympahealth
tags:
- Company
- Healthcare
- Hearing Health
- Audiology
- Medical Devices
- Digital Health
website: https://tympahealth.com/
---
