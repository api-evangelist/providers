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
  href: https://artifacts.apis.io/periphery/security/periphery-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/periphery-domain-security.yml
- group: design
  href: https://artifacts.apis.io/periphery/conformance/periphery-conformance.yml
  title: ''
  type: Conformance
  url: conformance/periphery-conformance.yml
- group: auth
  title: ''
  type: Compliance
  url: https://www.periphery.security/
- group: company
  title: ''
  type: Website
  url: https://periphery.security/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.periphery.security/privacy-policy
- group: company
  title: ''
  type: Blog
  url: https://www.periphery.security/newsandblog
- group: operate
  title: ''
  type: Support
  url: mailto:contact-us@periphery.security
- group: start
  title: ''
  type: Login
  url: https://app.periphery.security
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/peripherysecurity/
- group: other
  href: https://artifacts.apis.io/periphery/privacy/periphery-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/periphery-privacy-policy.yml
created: '2026-07-17'
description: 'Periphery is a cybersecurity company providing embedded, device-level threat management for critical industrial and defence platforms. Its lightweight, architecture-agnostic agent secures, fingerprints, and continuously monitors devices, detecting unauthorized changes and hardening what is risky even in constrained, offline, or air-gapped environments. The platform spans three products: Insights (point-in-time security evaluation with agent-based pen-testing and SBOM risk analysis), Vantage (on-prem intelligence that establishes a known-good baseline, detects change, and restores devices), and Outpost (real-time on-device threat detection and prevention for air-gapped deployments). Periphery targets regulatory compliance across NDAA, EU CRA, NIS2, UN R155, UN R156, and IEC 62443. It is a Techstars portfolio company.'
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/periphery.png
layout: provider
modified: '2026-07-20'
name: Periphery
nav: Providers
network: true
overview: 'Periphery is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Security, Cybersecurity, Critical Infrastructure, and Embedded Systems.


  Periphery''s developer surface includes engineering blog, support, and 8 more developer resources.'
random_paper: 24
score:
  band: emerging
  composite: 14.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.34
      facet: regulatory
      mean: 15.1
      score: 17.4
      weight: 0.15
    base: 14.36
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.71
  coverage:
    artifact_dirs: 7
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 29.8
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 14.7
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: nis2
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 17.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/periphery/periphery-2026-09-02T151103.png
security:
- kind: domain-security
  name: Periphery Domain Security
  slug: periphery-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: periphery
tags:
- Company
- Security
- Cybersecurity
- Critical Infrastructure
- Embedded Systems
- Device Security
- Threat Detection
- Compliance
- Defense
website: https://periphery.security/
---
