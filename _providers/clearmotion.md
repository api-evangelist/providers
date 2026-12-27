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
  href: https://artifacts.apis.io/clearmotion/security/clearmotion-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/clearmotion-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/clearmotion/llms/clearmotion-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/clearmotion-llms.txt
- group: company
  title: ''
  type: Website
  url: https://www.clearmotion.com/
- group: company
  title: ''
  type: About
  url: https://www.clearmotion.com/about-us
- group: other
  title: ''
  type: Product
  url: https://www.clearmotion.com/key-features
- group: other
  title: ''
  type: Overview
  url: https://www.clearmotion.com/how-it-works
- group: company
  title: ''
  type: Partners
  url: https://www.clearmotion.com/clear-motion-for-manufacturers
- group: company
  title: ''
  type: Investors
  url: https://www.clearmotion.com/clear-motion-for-investors
- group: other
  title: ''
  type: Patents
  url: https://www.clearmotion.com/patents
- group: operate
  title: ''
  type: ContactUs
  url: https://www.clearmotion.com/get-in-touch
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.clearmotion.com/policies/privacy-policy
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/clearmotion
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/clearmotion-inc.
- group: learn
  title: ''
  type: Video
  url: https://vimeo.com/clearmotion
- group: other
  href: https://artifacts.apis.io/clearmotion/privacy/clearmotion-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/clearmotion-privacy-policy.yml
created: '2026-08-02'
description: ClearMotion is an automotive motion-technology company founded out of MIT in 2012 by Zack Anderson and Shakeel Avadhany, headquartered at its US innovation lab in Billerica, Massachusetts, with a UK engineering hub at MIRA Technology Park in Nuneaton, a Shanghai office, and a production plant in Changshu, China. Its CM1 fully active suspension system pairs the ActiValve digital hydraulic actuator with software that counteracts road disturbances in milliseconds, and its RoadMotion service is a crowdsourced, cloud-based road-surface intelligence layer that fuses data from vehicle sensors into a high-definition surface map accurate to better than 20mm, feeding proactive suspension, chassis and ADAS decisions. The company absorbed the Bose Ride and Project Sound active-suspension programs, is led by CEO Christian Steinmann, and ships with NIO (ET9, ES9) alongside collaborations with Porsche, BWI Group and Sona Comstar. Marketing material describes RoadMotion as an "end-to-end cloud
  API solution", but ClearMotion publishes no public developer portal, API documentation, machine-readable specification, SDKs or /.well-known discovery surface — the API is an OEM/B2B integration rather than a self-serve public API.
image: https://cdn.prod.website-files.com/67e5838983d440c501cc48ba/685a49923072562fbee16309_CM_preview-image.png
layout: provider
modified: '2026-08-02'
name: ClearMotion
nav: Providers
network: true
overview: ClearMotion is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Automotive, Automotive Technology, Suspension, and Mobility.
random_paper: 21
score:
  band: minimal
  composite: 7.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.44
      facet: regulatory
      mean: 15.1
      score: 5.5
      weight: 0.15
    base: 8.72
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.28
  coverage:
    artifact_dirs: 7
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
    developer_ergonomics: 0.0
    discoverability: 55.4
    operational_transparency: 4.8
  previous_composite: 7.3
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 5.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/clearmotion/clearmotion-2026-08-07T163444.png
security:
- kind: domain-security
  name: ClearMotion Domain Security
  slug: clearmotion-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: clearmotion
tags:
- Company
- Automotive
- Automotive Technology
- Suspension
- Mobility
- Connected Vehicles
- Road Data
- Machine Learning
- ADAS
- Hardware
- Massachusetts
website: https://www.clearmotion.com/
---
