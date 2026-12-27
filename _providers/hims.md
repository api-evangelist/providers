---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - security
  - '{''url'': ''https://forhims.com'', ''status'': 301, ''note'': ''declared website redirects to https://www.hims.com/ — a different registrable domain (forhims.com -> hims.com), possible rename or acquisition (probed 2026-09-03, roadmap#169)''}'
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
  href: https://artifacts.apis.io/hims/security/hims-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/hims-vulnerability-disclosure.yml
- group: auth
  title: ''
  type: Security
  url: https://forhims.com/vulnerability-disclosure-terms
- group: auth
  href: https://artifacts.apis.io/hims/security/hims-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/hims-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/hims/well-known/hims-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/hims-well-known.yml
- group: auth
  href: https://artifacts.apis.io/hims/well-known/hims-well-known.yml
  title: ''
  type: SecurityTxt
  url: well-known/hims-well-known.yml
- group: company
  title: ''
  type: Website
  url: https://forhims.com
created: '2026-07-17'
description: 'Hims is the men''s brand of Hims & Hers Health, Inc. (NYSE: HIMS), a U.S.-based direct-to-consumer telehealth platform. Through forhims.com it connects patients with licensed medical providers and affiliated pharmacies to offer treatment for sexual health, hair loss, dermatology and skincare, mental health, and weight loss, including provider consultations, personalized prescriptions, and recurring subscription fulfillment shipped to the customer. Hims & Hers operates the sibling Hers brand for women and runs its own pharmacy and fulfillment operations. This API Evangelist profile tracks the company''s public developer, security, and trust surface; Hims does not currently publish a public developer API, so this record is identity- and security-focused rather than spec-bearing.'
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/hims.png
layout: provider
modified: '2026-07-19'
name: Hims
nav: Providers
network: true
overview: Hims is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Health, Healthcare, Telehealth, and Wellness.
random_paper: 33
score:
  band: minimal
  composite: 6.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.06
      facet: regulatory
      mean: 12.1
      score: 12.5
      weight: 0.15
    base: 6.78
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 6.84
  coverage:
    artifact_dirs: 5
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 55.4
    operational_transparency: 9.5
  previous_composite: 6.8
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 12.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/hims/hims-2026-10-11T185744.png
security:
- kind: domain-security
  name: Hims Domain Security
  slug: hims-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Hims Vulnerability Disclosure
  slug: hims-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: hims
tags:
- Company
- Health
- Healthcare
- Telehealth
- Wellness
- Pharmacy
- Consumer
- E-Commerce
website: https://forhims.com
---
