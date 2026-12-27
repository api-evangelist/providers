---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - security
  - '{''url'': ''https://www.aidence.com'', ''status'': 301, ''note'': ''declared website redirects to https://deephealth.com/aidence/ — a different registrable domain (aidence.com -> deephealth.com), possible rename or acquisition (probed 2026-09-03, roadmap#169)''}'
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
artifact_total: 3
common:
- group: other
  title: RadNet
  type: ParentCompany
  url: https://apis.io/providers/radnet/
- group: company
  title: ''
  type: Website
  url: https://www.aidence.com
- group: company
  title: DeepHealth (operating brand)
  type: Website
  url: https://deephealth.com/aidence/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://deephealth.com/privacy-policy/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://deephealth.com/terms-of-service/
- group: operate
  title: ''
  type: Support
  url: https://deephealth.com/contact/
- group: company
  title: DeepHealth press releases
  type: Blog
  url: https://deephealth.com/press-releases/
- group: agent
  href: https://artifacts.apis.io/aidence/well-known/aidence-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/aidence-well-known.yml
- group: auth
  href: https://artifacts.apis.io/aidence/well-known/aidence-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/aidence-security.txt
- group: auth
  href: https://artifacts.apis.io/aidence/security/aidence-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/aidence-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/aidence/security/aidence-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/aidence-vulnerability-disclosure.yml
- group: auth
  title: Responsible disclosure (security.txt + Inspectiv bug bounty)
  type: Security
  url: https://deephealth.com/.well-known/security.txt
- group: auth
  href: https://artifacts.apis.io/aidence/security/aidence-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/aidence-trust-center.yml
- group: auth
  title: DeepHealth Trust Center
  type: Trust
  url: https://trust.deephealth.com/
created: '2026-07-17'
description: Aidence is a radiology AI company founded in Amsterdam in 2015 that builds clinical AI for the lung cancer pathway. Its flagship product, Veye Lung Nodules (now DeepHealth Lung), is a CE-marked AI solution that detects, classifies, quantifies, and measures growth of pulmonary nodules on chest CT scans, and is the AI of choice in NHS England's Targeted Lung Health Checks screening programme. Aidence was acquired by RadNet in 2022 and now operates under the DeepHealth brand; aidence.com redirects to deephealth.com/aidence. The product integrates with hospital systems over DICOM/PACS via the Veye Engine rather than a public developer REST API — no public API, developer portal, or SDKs are published. This profile captures the company's identity plus its probed security and disclosure posture.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/aidence.png
layout: provider
modified: '2026-07-17'
name: Aidence
nav: Providers
network: true
overview: 'Aidence is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Healthcare, Artificial Intelligence, Radiology, and Medical Imaging.


  Aidence''s developer surface includes support, engineering blog, and 12 more developer resources.'
random_paper: 33
score:
  band: emerging
  composite: 13.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.08
      facet: regulatory
      mean: 12.1
      score: 19.3
      weight: 0.15
    base: 12.14
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.22
  coverage:
    artifact_dirs: 6
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 23.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 48.2
    operational_transparency: 9.5
  previous_composite: 13.2
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 19.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/aidence/aidence-2026-07-25T195349.png
security:
- kind: domain-security
  name: Aidence Domain Security
  slug: aidence-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: vulnerability-disclosure
  name: Aidence Vulnerability Disclosure
  slug: aidence-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: Aidence Trust Center
  slug: aidence-trust-center
  summary_line: trust center published
slug: aidence
tags:
- Company
- Healthcare
- Artificial Intelligence
- Radiology
- Medical Imaging
- Lung Cancer Screening
- Clinical Decision Support
- DICOM
website: https://www.aidence.com
---
