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
  href: https://artifacts.apis.io/radnet/security/radnet-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/radnet-vulnerability-disclosure.yml
- group: company
  title: ''
  type: Website
  url: https://www.radnet.com
- group: auth
  href: https://artifacts.apis.io/radnet/well-known/radnet-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/radnet-security.txt
- group: agent
  href: https://artifacts.apis.io/radnet/well-known/radnet-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/radnet-well-known.yml
- group: auth
  title: ''
  type: Security
  url: https://www.radnet.com/.well-known/security.txt
- group: auth
  href: https://artifacts.apis.io/radnet/security/radnet-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/radnet-domain-security.yml
- group: company
  title: ''
  type: InvestorRelations
  url: https://www.radnet.com/about-radnet/investor-relations
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.radnet.com/legal/privacy-statement
- group: company
  title: ''
  type: Blog
  url: https://www.radnet.com/about-radnet/news
- group: agent
  href: https://artifacts.apis.io/radnet/llms/radnet-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/radnet-llms.txt
- group: other
  href: https://artifacts.apis.io/radnet/privacy/radnet-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/radnet-privacy-policy.yml
created: '2026-07-17'
description: 'RadNet, Inc. (NASDAQ: RDNT) is the largest provider of freestanding, fixed-site outpatient diagnostic imaging services in the United States, operating roughly 440 imaging centers offering MRI, CT, PET/CT, ultrasound, mammography, and other modalities. Beyond its clinical network, RadNet runs a health-technology business spanning eRAD (web-based, cloud imaging workflow, PACS and RIS solutions) and DeepHealth, its AI and digital-health division whose cloud-native "DeepHealth OS" unifies enterprise imaging (Diagnostic Suite, Operations Suite, TechLive) with AI-powered population-health screening for breast, lung, prostate, neuro, and thyroid imaging. RadNet was surfaced as a portfolio company of Battery Ventures and profiled in the API Evangelist network. RadNet does not publish a public developer API or developer portal; its technology is delivered as enterprise imaging platforms and AI products through eRAD and DeepHealth.'
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/radnet.png
layout: provider
modified: '2026-07-20'
name: RADNET
nav: Providers
network: true
overview: 'RADNET is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Healthcare, Medical Imaging, Radiology, and Diagnostic Imaging.


  RADNET''s developer surface includes engineering blog and 10 more developer resources.'
random_paper: 38
score:
  band: minimal
  composite: 9.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.26
      facet: regulatory
      mean: 12.1
      score: 13.8
      weight: 0.15
    base: 9.18
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.44
  coverage:
    artifact_dirs: 8
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 12.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 55.4
    operational_transparency: 4.8
  previous_composite: 9.4
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 13.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/radnet/radnet-2026-09-02T152801.png
security:
- kind: domain-security
  name: RADNET Domain Security
  slug: radnet-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: RADNET Vulnerability Disclosure
  slug: radnet-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: radnet
tags:
- Company
- Healthcare
- Medical Imaging
- Radiology
- Diagnostic Imaging
- Artificial Intelligence
- Health Tech
- PACS
- RIS
- Digital Health
website: https://www.radnet.com
---
