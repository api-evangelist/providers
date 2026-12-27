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
- group: company
  title: ''
  type: Blog
  url: https://medigram.com/insights/
- group: company
  title: ''
  type: Website
  url: https://www.medigram.com
- group: company
  title: ''
  type: About
  url: https://www.medigram.com/darwin/
- group: operate
  title: ''
  type: Support
  url: https://www.medigram.com/contact/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/medigram-inc-/
- group: agent
  href: https://artifacts.apis.io/medigram/llms/medigram-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/medigram-llms.txt
- group: auth
  href: https://artifacts.apis.io/medigram/security/medigram-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/medigram-domain-security.yml
created: '2026-07-17'
description: 'Medigram, Inc. is a healthcare AI governance company founded by Sherri Douville that builds Darwin, a governed decision platform for high-stakes clinical and performance AI. Darwin implements the sociotechnical data-governance architecture defined in IEEE UL 2933 (the six-dimension TIPPSS framework: Trust, Identity, Privacy, Protection, Safety, Security) and ANSI/HSI 2800:2025, scoring AI systems against a five-level maturity model and crosswalking them to ten governance frameworks (IEEE UL 2933, ANSI/HSI 2800:2025, ISO 42001, OWASP Agentic AI Top 10, NIST AI RMF, FDA, EU AI Act, and the HSCC guides). Applications include medtech AI governance, health-system IT review, and professional-sports player-health governance. Historically Medigram provided a secure, cloud-based mobile communication platform for healthcare professionals. Medigram is a portfolio company surfaced from the a16z network; it publishes marketing and standards content but no public developer API surface at
  this time.'
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/medigram.png
layout: provider
modified: '2026-10-06'
name: Medigram
nav: Providers
network: true
overview: 'Medigram is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Healthcare, AI Governance, Clinical AI, and Compliance.


  Medigram''s developer surface includes engineering blog, support, and 5 more developer resources.'
random_paper: 38
score:
  band: minimal
  composite: 5.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.54
      facet: regulatory
      mean: 12.1
      score: 1.8
      weight: 0.15
    base: 6.94
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 5.4
  coverage:
    artifact_dirs: 6
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 0.0
  previous_composite: 5.4
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 1.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/medigram/medigram-2026-08-07T172349.png
security:
- kind: domain-security
  name: Medigram Domain Security
  slug: medigram-domain-security
  summary_line: TLSv1.3 · HSTS
slug: medigram
tags:
- Company
- Healthcare
- AI Governance
- Clinical AI
- Compliance
- TIPPSS
- IEEE UL 2933
- Health IT
website: https://www.medigram.com
---
