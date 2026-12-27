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
    markdown_negotiation: true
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
  score: 0.7
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: company
  title: ''
  type: Website
  url: https://www.scarlet.cc/
- group: company
  title: ''
  type: Blog
  url: https://www.scarlet.cc/blog
- group: operate
  title: ''
  type: Support
  url: https://www.scarlet.cc/get-in-touch
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.scarlet.cc/legal/general-terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.scarlet.cc/legal/privacy-policy
- group: auth
  href: https://artifacts.apis.io/scarlet/security/scarlet-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/scarlet-domain-security.yml
- group: docs
  title: ''
  type: Documentation
  url: https://www.scarlet.cc/mission
- group: other
  href: https://artifacts.apis.io/scarlet/privacy/scarlet-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/scarlet-privacy-policy.yml
created: '2026-07-17'
description: Scarlet is Europe's only Notified Body specialised in software and AI-based medical devices. Operating at scarlet.cc, Scarlet certifies Software as a Medical Device (SaMD) and AI as a Medical Device (AIaMD) under the EU Medical Device Regulation (MDR), streamlining conformity assessment, CE marking, and certificate transfers for manufacturers who ship iteratively and release frequently. Backed by Creandum, Scarlet was built to bring modern, fast-moving regulatory certification to AI and software medical-technology companies. Scarlet is a regulatory and certification services provider; it currently publishes no public developer API surface.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/scarlet.png
layout: provider
modified: '2026-07-21'
name: Scarlet
nav: Providers
network: true
overview: 'Scarlet is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Health, Medical Devices, Compliance, and Certification.


  Scarlet''s developer surface includes engineering blog, support, documentation, and 5 more developer resources.'
random_paper: 30
score:
  band: emerging
  composite: 11.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.59
      facet: regulatory
      mean: 12.1
      score: 8.2
      weight: 0.15
    base: 12.34
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.76
  coverage:
    artifact_dirs: 6
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 21.3
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 16.3
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 11.8
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 8.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/scarlet/scarlet-2026-09-02T154514.png
security:
- kind: domain-security
  name: Scarlet Domain Security
  slug: scarlet-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: scarlet
tags:
- Company
- Health
- Medical Devices
- Compliance
- Certification
- Regulatory
- Artificial Intelligence
- SaMD
- Notified Body
- Medical Technology
website: https://www.scarlet.cc/
---
