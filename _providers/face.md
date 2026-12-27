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
    consent_identity: signal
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
  score: 1.1
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Face++ provides facial recognition, computer vision, and AI-powered APIs. Documentation is available at the pricing page.
  name: Face++ API
  slug: face-api
artifact_total: 3
common:
- group: auth
  title: ''
  type: Security
  url: https://clarity.com/vdp
- group: other
  href: https://artifacts.apis.io/face/hosts/face-hosts.yml
  title: ''
  type: Hosts
  url: hosts/face-hosts.yml
- group: build
  title: ''
  type: SDKs
  url: https://www.faceplusplus.com/sdk/filter/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.faceplusplus.com/privacy-policy/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.faceplusplus.com/v2/pricing/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/FacePlusPlus
- group: company
  title: ''
  type: Blog
  url: https://www.faceplusplus.com/blog
- group: auth
  href: https://artifacts.apis.io/face/security/face-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/face-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/face/security/face-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/face-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.faceplusplus.com/
created: '2026-12-01'
description: Face++ (Face Plus Plus) provides a comprehensive suite of facial recognition, computer vision, and AI-powered APIs and SDKs. Their platform offers capabilities such as face detection, comparison, search, landmark detection, emotion and beauty scoring, liveness detection, body and gesture recognition, OCR, and industry-specific solutions for fintech, security, and digital banking. Developers can integrate these services via RESTful APIs and language-specific SDKs for rapid deployment across web, mobile, and enterprise applications.
layout: provider
modified: '2026-12-01'
name: Face
nav: Providers
network: true
overview: 'Face is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Facial Recognition, Identity Verification, Computer Vision, KYC, and Access Control.


  Face''s developer surface includes pricing, engineering blog, and 8 more developer resources.'
random_paper: 39
score:
  band: emerging
  composite: 11.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.95
      facet: regulatory
      mean: 19.5
      score: 13.2
      weight: 0.15
    base: 12.48
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.53
  coverage:
    artifact_dirs: 8
    catalog_earned: 30.0
    catalog_earned_first_party: 0.0
    catalog_gap: 85.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 9.3
    discoverability: 53.6
    operational_transparency: 14.3
  previous_composite: 11.5
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 13.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Face Domain Security
  slug: face-domain-security
  summary_line: TLSv1.3
- kind: vulnerability-disclosure
  name: Face Vulnerability Disclosure
  slug: face-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: face
tags:
- Facial Recognition
- Identity Verification
- Computer Vision
- KYC
- Access Control
- Biometric Payments
- Body Detection
website: https://www.faceplusplus.com/
---
