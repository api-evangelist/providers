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
artifact_total: 1
common:
- group: auth
  href: https://artifacts.apis.io/assertsai/security/assertsai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/assertsai-domain-security.yml
- group: company
  title: Asserts.ai Website
  type: Website
  url: https://www.asserts.ai/
- group: docs
  title: Asserts Documentation (Grafana Cloud)
  type: Documentation
  url: https://grafana.com/docs/grafana-cloud/monitor-applications/asserts/
- group: company
  title: Asserts Blog
  type: Blog
  url: https://www.asserts.ai/blog/
- group: company
  title: Asserts Blog RSS
  type: BlogRSS
  url: https://www.asserts.ai/blog/rss/
- group: build
  title: Asserts on GitHub (archived)
  type: GitHubOrganization
  url: https://github.com/asserts
- group: commercial
  title: Terms of Service
  type: TermsOfService
  url: https://policies.asserts.ai/terms-of-service
- group: commercial
  title: Privacy Policy
  type: PrivacyPolicy
  url: https://policies.asserts.ai/privacy-policy
- group: agent
  href: https://artifacts.apis.io/assertsai/llms/assertsai-llms.txt
  title: Generated llms.txt
  type: LLMsTxt
  url: llms/assertsai-llms.txt
- group: commercial
  href: https://artifacts.apis.io/assertsai/terms/assertsai-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/assertsai-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/assertsai/privacy/assertsai-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/assertsai-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/assertsai/eligibility/assertsai-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/assertsai-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/assertsai/ai-preferences/assertsai-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/assertsai-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/assertsai/data-license/assertsai-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/assertsai-data-license.yml
created: '2026-07-17'
description: Asserts.ai is an observability intelligence platform for Prometheus and OpenTelemetry that automatically models the entities in your infrastructure and application metrics, applies golden-signal and SLO PromQL rules to surface anomalies, and correlates related failures into root-cause workbenches to cut mean-time-to-resolution. It also ships a Data Distiller for reducing metric cardinality and observability cost. Asserts was acquired by Grafana Labs in November 2023 and is now delivered as part of Grafana Cloud; its standalone website, docs, and GitHub organization are archived and no longer maintained.
image: https://storage.ghost.io/c/00/4c/004c629c-fae8-4899-adc3-1d46a93ea53e/content/images/2023/04/Share-1.png
layout: provider
modified: '2026-07-18'
name: Asserts.ai
nav: Providers
network: true
overview: 'Asserts.ai is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Observability, Monitoring, Prometheus, and OpenTelemetry.


  Asserts.ai''s developer surface includes documentation, engineering blog, and 12 more developer resources.'
random_paper: 15
score:
  band: emerging
  composite: 13.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.99
      facet: regulatory
      mean: 15.1
      score: 8.5
      weight: 0.15
    base: 14.86
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.87
  coverage:
    artifact_dirs: 13
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 31.9
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 11.6
    discoverability: 55.4
    operational_transparency: 4.8
  previous_composite: 13.9
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 8.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/assertsai/assertsai-2026-07-25T201438.png
security:
- kind: domain-security
  name: Asserts.ai Domain Security
  slug: assertsai-domain-security
  summary_line: TLSv1.3 · DMARC
slug: assertsai
tags:
- Company
- Observability
- Monitoring
- Prometheus
- OpenTelemetry
- Metrics
- SRE
- Root Cause Analysis
- Grafana
website: https://www.asserts.ai/
---
