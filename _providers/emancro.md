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
  href: https://artifacts.apis.io/emancro/security/emancro-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/emancro-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.emancro.ai
- group: company
  title: ''
  type: About
  url: https://www.emancro.ai/about
- group: company
  title: ''
  type: Blog
  url: https://www.emancro.ai/blog
- group: operate
  title: ''
  type: Support
  url: https://www.emancro.ai/contact
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.emancro.ai/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.emancro.ai/terms-and-conditions
- group: commercial
  href: https://artifacts.apis.io/emancro/terms/emancro-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/emancro-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/emancro/privacy/emancro-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/emancro-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/emancro/eligibility/emancro-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/emancro-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/emancro/data-license/emancro-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/emancro-data-license.yml
created: '2026-07-17'
description: 'Emancro is an AI robotics company automating hospital logistics. Its flagship product, EASO, is described as the world''s first fully autonomous robot for hospital medication logistics: it streamlines supply distribution, restocks medication dispensing cabinets, and retrieves medications from pharmacy storage to reduce errors and free clinical staff to focus on patient care. The technology combines vision-language-action (VLA) models with geometric planning, and Emancro is piloting EASO with leading U.S. hospitals. The company is backed by Amplify Partners. Emancro is a physical-robotics and healthcare-AI company with no public developer API, SDK, or documentation surface at this time.'
image: https://cdn.prod.website-files.com/68a311ae4cd489b0d07ebc87/68c029d93f51520f9c951313_open-graph.jpg
layout: provider
modified: '2026-07-19'
name: Emancro
nav: Providers
network: true
overview: 'Emancro is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Robotics, Healthcare, and Hospital Logistics.


  Emancro''s developer surface includes engineering blog, support, and 9 more developer resources.'
random_paper: 21
score:
  band: emerging
  composite: 11.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.72
      facet: regulatory
      mean: 12.1
      score: 7.3
      weight: 0.15
    base: 12.18
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.46
  coverage:
    artifact_dirs: 8
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 29.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 11.5
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 7.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/emancro/emancro-2026-07-25T213233.png
security:
- kind: domain-security
  name: Emancro Domain Security
  slug: emancro-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: emancro
tags:
- Company
- Artificial Intelligence
- Robotics
- Healthcare
- Hospital Logistics
- Medical Robotics
- Automation
- Medication Distribution
website: https://www.emancro.ai
---
