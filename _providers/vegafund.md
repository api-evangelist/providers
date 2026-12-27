---
access_model:
  confidence: low
  gated: private
  gated_source:
  - x-api-posture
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
- group: other
  title: OpenAI
  type: ParentCompany
  url: https://apis.io/providers/openai/
- group: auth
  href: https://artifacts.apis.io/vegafund/security/vegafund-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/vegafund-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/vegafund/llms/vegafund-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/vegafund-llms.txt
- group: company
  title: ''
  type: Website
  url: https://getroi.app
created: '2026-07-17'
description: Vegafund Inc was the company behind Roi (getroi.app), an AI-powered personal finance and investing app that delivered individually tailored insights, education, and guidance in real time. A 500 Global portfolio company, Roi was acquired by OpenAI in 2025 and wound down operations with a final day of service on October 15, 2025. The company published no public API or developer program, and getroi.app is no longer reachable.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/vegafund.png
layout: provider
modified: '2026-07-21'
name: Vegafund
nav: Providers
network: true
overview: Vegafund is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Fintech, Investing, Personal Finance, and Artificial Intelligence.
random_paper: 8
score:
  band: minimal
  composite: 0.0
  coverage:
    artifact_dirs: 3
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
    developer_ergonomics: 0.0
    discoverability: 0.0
    operational_transparency: 0.0
  lifecycle: defunct
  previous_composite: 0.0
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 1.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Vegafund Domain Security
  slug: vegafund-domain-security
  summary_line: DMARC
slug: vegafund
tags:
- Company
- Fintech
- Investing
- Personal Finance
- Artificial Intelligence
- Acquired
- Defunct
website: https://getroi.app
---
