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
- group: company
  title: ''
  type: Website
  url: https://retrocausal.ai/
- group: company
  title: ''
  type: Blog
  url: https://retrocausal.ai/blog/
- group: operate
  title: ''
  type: Support
  url: https://retrocausal.ai/contact/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://retrocausal.ai/privacy-policy/
- group: auth
  title: ''
  type: Compliance
  url: https://retrocausal.ai/security/
- group: auth
  href: https://artifacts.apis.io/retrocausal/security/retrocausal-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/retrocausal-trust-center.yml
- group: design
  href: https://artifacts.apis.io/retrocausal/conformance/retrocausal-conformance.yml
  title: ''
  type: Conformance
  url: conformance/retrocausal-conformance.yml
- group: auth
  href: https://artifacts.apis.io/retrocausal/security/retrocausal-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/retrocausal-domain-security.yml
- group: other
  href: https://artifacts.apis.io/retrocausal/privacy/retrocausal-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/retrocausal-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/retrocausal/compliance/retrocausal-compliance.yml
  title: ''
  type: Attestations
  url: compliance/retrocausal-compliance.yml
created: '2026-07-17'
description: Retrocausal builds AI-powered copilot software for manufacturing operations, applying patented computer vision and machine learning to manual assembly lines. Its products include Assembly Copilot (real-time AI-tracked work instructions, poka-yoke error prevention, and cycle-level video traceability), Kaizen Copilot (AI-powered time studies, standard work, automatic line balancing, and ergonomic analysis for industrial engineers), and Ergo Copilot (ergonomic risk assessment from smartphone video). The platform runs on AWS, is ISO 27001 certified, and integrates with MES systems, OPC UA for PLCs and smart tools, barcode scanners, torque wrenches, light towers, and projectors, with SSO via Azure Active Directory and Okta. Retrocausal is a Techstars portfolio company. It publishes no public developer API; integrations are delivered as custom MES/OPC UA and identity connections rather than a developer platform.
image: https://i0.wp.com/retrocausal.ai/wp-content/uploads/2023/04/cropped-new-logo.png
layout: provider
modified: '2026-07-20'
name: Retrocausal
nav: Providers
network: true
overview: 'Retrocausal is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Manufacturing, Artificial Intelligence, Computer Vision, and Industrial IoT.


  Retrocausal''s developer surface includes engineering blog, support, and 8 more developer resources.'
random_paper: 29
score:
  band: emerging
  composite: 14.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.01
      facet: regulatory
      mean: 15.1
      score: 15.2
      weight: 0.15
    base: 14.36
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.38
  coverage:
    artifact_dirs: 9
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
  previous_composite: 14.4
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 15.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/retrocausal/retrocausal-2026-09-02T153644.png
security:
- kind: domain-security
  name: Retrocausal Domain Security
  slug: retrocausal-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Retrocausal Trust Center
  slug: retrocausal-trust-center
  summary_line: ISO 27001
slug: retrocausal
tags:
- Company
- Manufacturing
- Artificial Intelligence
- Computer Vision
- Industrial IoT
- Assembly
- Worker Safety
- Ergonomics
website: https://retrocausal.ai/
---
