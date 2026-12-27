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
  href: https://artifacts.apis.io/armstrong-robotics/security/armstrong-robotics-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/armstrong-robotics-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://armstrong.ai/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://armstrong.ai/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://armstrong.ai/terms-of-service
- group: commercial
  href: https://artifacts.apis.io/armstrong-robotics/terms/armstrong-robotics-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/armstrong-robotics-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/armstrong-robotics/privacy/armstrong-robotics-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/armstrong-robotics-privacy-policy.yml
created: '2026-07-17'
description: Armstrong Robotics is building general-purpose robots for commercial kitchens, beginning with autonomous dishwashing systems that load, run, and unload dishware without human intervention. Backed by Bloomberg Beta, the company is an early-stage robotics startup focused on kitchen labor automation. It currently exposes no public developer API, SDK, or documentation; it was added to the API Evangelist network as a portfolio-sourced lead awaiting a public API surface, and this profile carries only the identity and domain-security signals that could be verified from its public website.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/armstrong-robotics.png
layout: provider
modified: '2026-07-18'
name: Armstrong Robotics
nav: Providers
network: true
overview: Armstrong Robotics is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Robotics, Automation, Artificial Intelligence, and Hardware.
random_paper: 23
score:
  band: minimal
  composite: 9.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.84
      facet: regulatory
      mean: 15.1
      score: 9.5
      weight: 0.15
    base: 9.92
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.08
  coverage:
    artifact_dirs: 6
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 25.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 9.1
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 9.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/armstrong-robotics/armstrong-robotics-2026-07-25T201237.png
security:
- kind: domain-security
  name: Armstrong Robotics Domain Security
  slug: armstrong-robotics-domain-security
  summary_line: DMARC
slug: armstrong-robotics
tags:
- Company
- Robotics
- Automation
- Artificial Intelligence
- Hardware
- Kitchen Technology
website: https://armstrong.ai/
---
