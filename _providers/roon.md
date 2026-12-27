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
- group: auth
  href: https://artifacts.apis.io/roon/security/roon-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/roon-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.roon.com
- group: company
  title: ''
  type: Blog
  url: https://www.roon.com/articles
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.roon.com/privacy
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/roon-care
- group: other
  href: https://artifacts.apis.io/roon/privacy/roon-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/roon-privacy-policy.yml
created: '2026-07-17'
description: Roon is a digital health platform (operating as CareSpace Health Inc.) that helps people navigate serious and critical health conditions by connecting them with trusted answers from leading medical experts. Rather than relying on "Dr. Google" or legacy content sites, Roon publishes thousands of short, doctor-created video answers covering conditions such as ALS, glioblastoma (GBM), dementia, PCOS, fertility, and women's health, organized so patients and caregivers can quickly find vetted guidance for their journey. Founded in 2021 by Vikram Bhaskaran, Arun Ranganathan, and Dr. Rohan Ramakrishna, Roon delivers its experience primarily through consumer iOS apps and its website, and raised a $15M Series A co-led by Forerunner Ventures and FirstMark. Roon is a consumer-facing health information product and does not currently publish a public developer API surface.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/roon.png
layout: provider
modified: '2026-07-21'
name: Roon
nav: Providers
network: true
overview: 'Roon is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Health, Digital Health, Health Information, and Patient Education.


  Roon''s developer surface includes engineering blog and 5 more developer resources.'
random_paper: 6
score:
  band: minimal
  composite: 5.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.32
      facet: regulatory
      mean: 12.1
      score: 3.3
      weight: 0.15
    base: 6.76
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 5.44
  coverage:
    artifact_dirs: 5
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 1.2
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 5.4
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 3.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/roon/roon-2026-10-11T192603.png
security:
- kind: domain-security
  name: Roon Domain Security
  slug: roon-domain-security
  summary_line: TLSv1.3 · DNSSEC
slug: roon
tags:
- Company
- Health
- Digital Health
- Health Information
- Patient Education
- Telehealth
- Medical Experts
- Consumer Health
website: https://www.roon.com
---
