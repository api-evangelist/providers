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
artifact_total: 2
common:
- group: auth
  href: https://artifacts.apis.io/kindbody/security/kindbody-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/kindbody-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/kindbody/security/kindbody-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/kindbody-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://kindbody.com/
- group: start
  title: ''
  type: PatientPortal
  url: https://portal.kindbody.com/login
- group: other
  title: ''
  type: Scheduling
  url: https://kindbody.com/scheduling/location-select/all/
- group: other
  title: ''
  type: ReferringProvider
  url: https://kindbody.com/referring-provider/
- group: other
  title: ''
  type: Employers
  url: https://kindbody.com/employers/
- group: other
  title: ''
  type: Locations
  url: https://kindbody.com/locations/
- group: company
  title: ''
  type: Careers
  url: https://kindbody.com/careers/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/kindbody/
- group: company
  title: ''
  type: Blog
  url: https://kindbody.com/blog/feed/
created: '2026-05-23'
description: Kindbody is a national fertility and family-building clinic network and employer benefit provider. Services include IVF, egg freezing, embryo banking, male fertility care, LGBTQ+ family building, oncofertility, gestational surrogacy, and egg donation, plus a wellness layer (Kindbody360) and lab testing (Kindlabs). Kindbody operates a direct-to-employer fertility benefit and partners with payers; clinical workflows are exposed through a Patient Portal, an online scheduling system, and a Referring Provider Portal. No public developer or partner API has been identified - integration appears to be handled through gated employer and payer onboarding. This entry catalogs the company surface for the API Evangelist index.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/kindbody.png
layout: provider
modified: '2026-05-23'
name: Kindbody
nav: Providers
network: true
overview: 'Kindbody is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Femtech, Women''s Health, Fertility, IVF, and Family Building.


  Kindbody''s developer surface includes engineering blog and 10 more developer resources.'
random_paper: 12
score:
  band: minimal
  composite: 5.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.99
      facet: regulatory
      mean: 12.1
      score: 5.5
      weight: 0.15
    base: 6.03
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 5.04
  coverage:
    artifact_dirs: 5
    catalog_earned: 24.0
    catalog_earned_first_party: 0.0
    catalog_gap: 91.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 42.9
    operational_transparency: 0.0
  previous_composite: 5.0
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 5.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/kindbody/kindbody-2026-06-20T184038.png
security:
- kind: domain-security
  name: Kindbody Domain Security
  slug: kindbody-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: trust-center
  name: Kindbody Trust Center
  slug: kindbody-trust-center
  summary_line: SOC 2
slug: kindbody
tags:
- Femtech
- Women's Health
- Fertility
- IVF
- Family Building
- Reproductive Health
- Employer Benefits
- Healthcare Clinics
- Virtual Care
website: https://kindbody.com/
---
