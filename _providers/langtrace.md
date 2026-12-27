---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Self-serve signup
  onboarding: self-serve
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 25.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 4
  human_in_the_loop: 0
  name: Langtrace AI Agentic Access
  operation_count: 5
  slug: langtrace-agentic-access
  summary_line: 5 operations · 4 acting
api_count: 1
apis:
- baseURL: https://app.langtrace.ai/api
  baseurl_source: declared
  description: Project and API key management.
  name: Langtrace AI Projects API
  slug: langtrace-projects-api
- baseURL: https://app.langtrace.ai/api
  baseurl_source: declared
  description: Versioned prompt storage and retrieval.
  name: Langtrace AI Prompt Registry API
  slug: langtrace-prompt-registry-api
- baseURL: https://app.langtrace.ai/api
  baseurl_source: declared
  description: OpenTelemetry trace ingestion and retrieval.
  name: Langtrace AI Traces API
  slug: langtrace-traces-api
artifact_total: 14
collections:
- collection_type: open
  name: Langtrace AI Projects API
  slug: open-langtrace-projects-api
- collection_type: open
  name: Langtrace AI Projects Prompt Registry API
  slug: open-langtrace-prompt-registry-api
- collection_type: open
  name: Langtrace AI Projects Traces API
  slug: open-langtrace-traces-api
- collection_type: open
  name: Langtrace AI API
  slug: open-langtrace
common:
- group: other
  href: https://artifacts.apis.io/langtrace/capabilities/langtrace-capability-edges.yml
  title: Langtrace AI Business Capability Map
  type: CapabilityMap
  url: capabilities/langtrace-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/langtrace/agentic-access/langtrace-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/langtrace-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/langtrace/security/langtrace-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/langtrace-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/langtrace/authentication/langtrace-authentication.yml
  title: ''
  type: Authentication
  url: authentication/langtrace-authentication.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Scale3-Labs
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/langtrace
- group: company
  title: ''
  type: Website
  url: https://www.langtrace.ai
- group: docs
  title: ''
  type: Documentation
  url: https://docs.langtrace.ai
- group: commercial
  href: https://artifacts.apis.io/langtrace/plans/langtrace-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/langtrace-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/langtrace/rate-limits/langtrace-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/langtrace-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/langtrace/finops/langtrace-finops.yml
  title: ''
  type: FinOps
  url: finops/langtrace-finops.yml
created: '2026-06-20'
description: Langtrace is an open-source, OpenTelemetry-based end-to-end observability platform for LLM applications, built by Scale3 Labs. It captures real-time traces, metrics, and evaluations for popular LLMs, agent frameworks, and vector databases. Traces are ingested via an OTLP/HTTP endpoint and a REST API exposes projects, prompt registry, and trace retrieval. Available as a free self-hosted deployment or as Langtrace Cloud.
finops:
- has_sources: true
  method: generated
  name: Langtrace AI Finops
  primary_unit: ''
  service_category: Observability and Monitoring
  slug: langtrace-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/langtrace.png
layout: provider
modified: '2026-06-20'
name: Langtrace AI
nav: Providers
network: true
overview: 'Langtrace AI publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 3 APIs: Projects API, Prompt Registry API, and Traces API. Tagged areas include Artificial Intelligence, LLM, Observability, OpenTelemetry, and Tracing.


  The Langtrace AI catalog on APIs.io includes 1 Spectral governance ruleset.


  Langtrace AI''s developer surface includes authentication, documentation, and 9 more developer resources.'
plans:
- name: Langtrace AI Plans Pricing
  plan_count: 4
  slug: langtrace-plans-pricing
random_paper: 25
rate_limits:
- limit_count: 4
  name: Langtrace AI Rate Limits
  slug: langtrace-rate-limits
rules:
- authorship: generated
  effective_rule_count: 107
  extends:
  - spectral:oas
  name: Langtrace AI API Rules
  rule_count: 66
  severity_counts:
    error: 64
    hint: 0
    info: 1
    warn: 1
  slug: langtrace-rules
score:
  band: thin
  composite: 28.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.18
      facet: regulatory
      mean: 15.1
      score: 7.2
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 30.06
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 28.17
  coverage:
    artifact_dirs: 14
    catalog_earned: 47.5
    catalog_earned_first_party: 0.0
    catalog_gap: 67.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 13.6
    contract_quality: 52.7
    developer_ergonomics: 29.1
    discoverability: 66.1
    operational_transparency: 11.9
  previous_composite: 28.2
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 3
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 7.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/langtrace/langtrace-2026-06-20T184310.png
security:
- kind: authentication
  name: Langtrace AI Authentication
  slug: langtrace-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Langtrace AI Domain Security
  slug: langtrace-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: langtrace
tags:
- Artificial Intelligence
- LLM
- Observability
- OpenTelemetry
- Tracing
- Open Source
website: https://www.langtrace.ai
---
