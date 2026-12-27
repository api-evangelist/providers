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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 18.3
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: company
  title: ''
  type: Website
  url: https://swiftmedical.com
- group: company
  title: ''
  type: Blog
  url: https://swiftmedical.com/blog/
- group: operate
  title: ''
  type: Support
  url: https://swiftmedical.com/support/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://swiftmedical.com/privacy
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/swiftmedical
- group: start
  title: ''
  type: SignUp
  url: https://info.swiftmedical.com/book-a-demo
- group: auth
  title: ''
  type: Compliance
  url: https://swiftmedical.com/technology/
- group: design
  href: https://artifacts.apis.io/swift-medical/conformance/swift-medical-conformance.yml
  title: ''
  type: Conformance
  url: conformance/swift-medical-conformance.yml
- group: auth
  href: https://artifacts.apis.io/swift-medical/security/swift-medical-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/swift-medical-domain-security.yml
- group: other
  href: https://artifacts.apis.io/swift-medical/privacy/swift-medical-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/swift-medical-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/swift-medical/compliance/swift-medical-compliance.yml
  title: ''
  type: Attestations
  url: compliance/swift-medical-compliance.yml
created: '2026-07-17'
description: Swift Medical develops AI-powered wound and skin care management software for healthcare organizations across acute, post-acute, home health, and hospice settings. Its flagship Skin & Wound app captures calibrated wound images on mobile devices, applies computer-vision tissue analytics and auto-tracing to measure and classify wounds, and coordinates care through longitudinal documentation backed by the company's database of more than 32 million wound images. The platform emphasizes secure, compliant handling of protected health information (SOC 2 Type 2, encryption in transit and at rest, role-based access, MFA) and single sign-on via Okta and Microsoft. Swift Medical does not currently publish a public developer API or developer portal; integration is handled through direct engagement and enterprise SSO/EHR arrangements. This profile was surfaced as a portfolio company of DCVC and enriched by the API Evangelist pipeline.
image: https://swiftmedical.com/wp-content/themes/swift-medical/assets/img/logo.svg
layout: provider
modified: '2026-07-21'
name: Swift Medical
nav: Providers
network: true
overview: 'Swift Medical is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Health, Healthcare, Wound Care, and Medical Imaging.


  Swift Medical''s developer surface includes engineering blog, support, signup flow, and 8 more developer resources.'
random_paper: 1
score:
  band: emerging
  composite: 15.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.05
      facet: regulatory
      mean: 12.1
      score: 12.4
      weight: 0.15
    base: 15.83
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 15.87
  coverage:
    artifact_dirs: 10
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 34.0
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 48.2
    operational_transparency: 4.8
  previous_composite: 15.9
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 12.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/swift-medical/swift-medical-2026-09-02T161350.png
security:
- kind: domain-security
  name: Swift Medical Domain Security
  slug: swift-medical-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: swift-medical
tags:
- Company
- Health
- Healthcare
- Wound Care
- Medical Imaging
- Artificial Intelligence
- Digital Health
- Clinical Software
website: https://swiftmedical.com
---
