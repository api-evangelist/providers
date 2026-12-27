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
    markdown_negotiation: true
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
  score: 0.7
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: company
  title: ''
  type: Website
  url: https://raft.ai/
- group: company
  title: ''
  type: Blog
  url: https://raft.ai/resources
- group: operate
  title: ''
  type: Contact
  url: https://raft.ai/contact
- group: start
  title: ''
  type: Login
  url: https://app.raft.ai/auth/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://raft.ai/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://raft.ai/privacy
- group: auth
  href: https://artifacts.apis.io/vectorai/security/vectorai-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/vectorai-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/vectorai/security/vectorai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/vectorai-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/vectorai/llms/vectorai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/vectorai-llms.txt
- group: commercial
  href: https://artifacts.apis.io/vectorai/terms/vectorai-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/vectorai-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/vectorai/privacy/vectorai-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/vectorai-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/vectorai/eligibility/vectorai-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/vectorai-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/vectorai/data-license/vectorai-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/vectorai-data-license.yml
created: '2026-07-17'
description: Vector.ai, now operating as Raft (raft.ai), is an AI-powered logistics automation platform for freight forwarders, customs brokers, and trade finance teams. The Raft Intelligence Engine layers organization data, contextual LLMs, orchestration, and specialized governed agents to automate document processing, invoice matching, data extraction, and exception handling across supply chain operations, reporting 20M+ tasks completed by AI agents and 5M+ shipments processed annually. Raft publishes no public developer API; the platform is an enterprise application that integrates with customers' TMS and ERP systems.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/vectorai.png
layout: provider
modified: '2026-07-21'
name: Vector.ai
nav: Providers
network: true
overview: 'Vector.ai is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Logistics, Freight Forwarding, and Customs.


  Vector.ai''s developer surface includes engineering blog and 12 more developer resources.'
random_paper: 21
score:
  band: emerging
  composite: 15.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.12
      facet: regulatory
      mean: 15.1
      score: 14.3
      weight: 0.15
    base: 15.36
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 15.24
  coverage:
    artifact_dirs: 10
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 46.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 55.4
    operational_transparency: 0.0
  previous_composite: 15.2
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 14.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/vectorai/vectorai-2026-09-02T165541.png
security:
- kind: domain-security
  name: Vector.ai Domain Security
  slug: vectorai-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: trust-center
  name: Vector.ai Trust Center
  slug: vectorai-trust-center
  summary_line: trust center published
slug: vectorai
tags:
- Company
- Artificial Intelligence
- Logistics
- Freight Forwarding
- Customs
- Supply Chain
- Automation
website: https://raft.ai/
---
