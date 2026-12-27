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
artifact_total: 3
common:
- group: company
  title: ''
  type: Website
  url: https://mate.security/
- group: company
  title: ''
  type: Blog
  url: https://mate.security/blog
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://mate.security/privacy-policy
- group: auth
  title: ''
  type: TrustCenter
  url: https://trust.mate.security/
- group: auth
  title: ''
  type: Security
  url: https://mate.security/report-a-bug
- group: auth
  href: https://artifacts.apis.io/mate-security/security/mate-security-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/mate-security-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/mate-security/security/mate-security-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/mate-security-domain-security.yml
- group: other
  href: https://artifacts.apis.io/mate-security/privacy/mate-security-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/mate-security-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/mate-security/compliance/mate-security-compliance.yml
  title: ''
  type: Attestations
  url: compliance/mate-security-compliance.yml
created: '2026-07-17'
description: 'Mate Security operates an AI-powered Security Operations Center (SOC) platform built on a "Security Context Graph." It learns an organization''s unique security environment, tools, and procedures within 24 hours of integration, then runs a continuous detection and response (CD/CR) framework: AI agents automatically investigate, triage, and respond to alerts using organizational context, generate new detections from closed investigations, and support human-in-the-loop threat hunting across disparate security tools and data sources. Mate Security is backed by Insight Partners. No public API, SDK, or developer documentation is published at this time; this profile captures the company''s identity and security posture.'
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/mate-security.png
layout: provider
modified: '2026-07-20'
name: Mate Security
nav: Providers
network: true
overview: 'Mate Security is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Cybersecurity, Security, Security Operations, and SOC.


  Mate Security''s developer surface includes engineering blog and 8 more developer resources.'
random_paper: 36
score:
  band: emerging
  composite: 11.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.59
      facet: regulatory
      mean: 15.1
      score: 19.0
      weight: 0.15
    base: 10.64
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.22
  coverage:
    artifact_dirs: 7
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
    developer_ergonomics: 2.3
    discoverability: 55.4
    operational_transparency: 9.5
  previous_composite: 11.2
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 19.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/mate-security/mate-security-2026-07-25T230355.png
security:
- kind: domain-security
  name: Mate Security Domain Security
  slug: mate-security-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Mate Security Vulnerability Disclosure
  slug: mate-security-vulnerability-disclosure
  summary_line: contact published
- kind: trust-center
  name: Mate Security Trust Center
  slug: mate-security-trust-center
  summary_line: trust center published
slug: mate-security
tags:
- Company
- Cybersecurity
- Security
- Security Operations
- SOC
- Artificial Intelligence
- Threat Detection
- Incident Response
website: https://mate.security/
---
