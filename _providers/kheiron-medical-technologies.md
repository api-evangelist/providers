---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - security
  - '{''url'': ''https://www.kheironmed.com'', ''status'': 301, ''note'': ''declared website redirects to https://deephealth.com/kheiron-medical-technologies/ — a different registrable domain (kheironmed.com -> deephealth.com), possible rename or acquisition (probed 2026-09-03, roadmap#169)''}'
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
- group: company
  title: ''
  type: Website
  url: https://www.kheironmed.com
- group: company
  title: DeepHealth (operative site)
  type: Website
  url: https://deephealth.com/kheiron-medical-technologies/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://deephealth.com/privacy-policy/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://deephealth.com/terms-of-service/
- group: operate
  title: Contact
  type: Support
  url: https://deephealth.com/contact/
- group: agent
  href: https://artifacts.apis.io/kheiron-medical-technologies/well-known/kheiron-medical-technologies-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/kheiron-medical-technologies-well-known.yml
- group: auth
  href: https://artifacts.apis.io/kheiron-medical-technologies/well-known/kheiron-medical-technologies-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/kheiron-medical-technologies-security.txt
- group: auth
  href: https://artifacts.apis.io/kheiron-medical-technologies/security/kheiron-medical-technologies-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/kheiron-medical-technologies-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/kheiron-medical-technologies/security/kheiron-medical-technologies-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/kheiron-medical-technologies-vulnerability-disclosure.yml
- group: auth
  title: Responsible disclosure / bug bounty
  type: Security
  url: https://deephealth.com/.well-known/security.txt
created: '2026-07-17'
description: Kheiron Medical Technologies is a London-founded medical-imaging AI company best known for Mia (Mammography Intelligent Assessment), a deep-learning solution that supports radiologists in breast-cancer screening as an independent, concurrent, or triage reader. Founded in 2016 and backed by investors including Atomico, Kheiron now operates as part of RadNet's DeepHealth, whose portfolio spans breast, prostate, lung, brain, and thyroid imaging plus the Diagnostic, Operations, and TechLive suites. This API Evangelist profile tracks Kheiron/DeepHealth as a health-AI provider; the company exposes clinical products and enterprise integrations rather than a public self-serve developer API, so most machine-readable API artifacts are not applicable and this record captures its identity, security, and legal surface.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/kheiron-medical-technologies.png
layout: provider
modified: '2026-07-19'
name: Kheiron Medical Technologies
nav: Providers
network: true
overview: 'Kheiron Medical Technologies is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Health, Medical Imaging, Artificial Intelligence, and Radiology.


  Kheiron Medical Technologies'' developer surface includes support and 9 more developer resources.'
random_paper: 5
score:
  band: minimal
  composite: 11.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.56
      facet: regulatory
      mean: 12.1
      score: 15.8
      weight: 0.15
    base: 10.4
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.95
  coverage:
    artifact_dirs: 4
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
    developer_ergonomics: 4.7
    discoverability: 48.2
    operational_transparency: 9.5
  previous_composite: 11.0
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 15.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/kheiron-medical-technologies/kheiron-medical-technologies-2026-07-25T223710.png
security:
- kind: domain-security
  name: Kheiron Medical Technologies Domain Security
  slug: kheiron-medical-technologies-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: vulnerability-disclosure
  name: Kheiron Medical Technologies Vulnerability Disclosure
  slug: kheiron-medical-technologies-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: kheiron-medical-technologies
tags:
- Company
- Health
- Medical Imaging
- Artificial Intelligence
- Radiology
- Breast Cancer Screening
- Diagnostics
website: https://www.kheironmed.com
---
