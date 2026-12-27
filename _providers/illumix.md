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
  href: https://artifacts.apis.io/illumix/security/illumix-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/illumix-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.illumix.com
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.illumix.com/terms-of-service.html
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.illumix.com/privacy-policy.html
- group: operate
  title: ''
  type: Support
  url: https://www.illumix.com/contact.html
- group: auth
  title: ''
  type: Compliance
  url: https://www.illumix.com/technology.html
- group: design
  href: https://artifacts.apis.io/illumix/conformance/illumix-conformance.yml
  title: ''
  type: Conformance
  url: conformance/illumix-conformance.yml
- group: commercial
  href: https://artifacts.apis.io/illumix/terms/illumix-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/illumix-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/illumix/privacy/illumix-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/illumix-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/illumix/compliance/illumix-compliance.yml
  title: ''
  type: Attestations
  url: compliance/illumix-compliance.yml
- group: other
  href: https://artifacts.apis.io/illumix/eligibility/illumix-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/illumix-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/illumix/ai-preferences/illumix-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/illumix-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/illumix/data-license/illumix-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/illumix-data-license.yml
created: '2026-07-17'
description: Illumix is an enterprise-grade spatial AI company spun out of Stanford's Computer Science Department, providing a core stack for real-world location intelligence that runs at the edge with centimeter-level precision. Its hardware-agnostic platform delivers sub-second localization and 3D mapping across mobile devices, AR/VR wearables, and robotics using standard cameras — with no LiDAR or GPS dependency — combining multimodal vision-language AI with long-term memory that learns behavior over time. Illumix serves AI/XR wearables, enterprise and logistics, defense and security, location-based entertainment, and robotics, with deployments referenced for Disney, Six Flags, Cedar Fair, MGM Resorts, Warner Bros, Verizon, and Sony. The company markets developer APIs and an SDK as part of a full-stack offering, but publishes no public developer portal, reference documentation, or machine-readable API specification at this time.
image: https://illumix.com/images/ILLUMIX_PRIMARY_LOGO%20(1).png
layout: provider
modified: '2026-07-19'
name: Illumix
nav: Providers
network: true
overview: 'Illumix is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Spatial AI, Augmented Reality, Computer Vision, and Localization.


  Illumix''s developer surface includes support and 12 more developer resources.'
random_paper: 12
score:
  band: emerging
  composite: 16.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.38
      facet: regulatory
      mean: 15.1
      score: 17.6
      weight: 0.15
    base: 16.46
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 16.84
  coverage:
    artifact_dirs: 10
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 4.7
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 16.8
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    - jurisdiction: US
      standard: coppa
    jurisdictions_satisfied: 2
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 17.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/illumix/illumix-2026-07-25T222113.png
security:
- kind: domain-security
  name: Illumix Domain Security
  slug: illumix-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: illumix
tags:
- Company
- Spatial AI
- Augmented Reality
- Computer Vision
- Localization
- Edge AI
- Robotics
- Wearables
- Extended Reality
website: https://www.illumix.com
---
