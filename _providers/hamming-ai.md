---
access_model:
  confidence: medium
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_server: false
    mcp_tool_quality: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    pagination_ratio: false
    protected_resource_metadata: false
    rate_limit_signal: derived
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 23.9
  scored_at: '2026-11-28'
agentic_access:
- acting_count: 11
  human_in_the_loop: 0
  name: Hamming AI Agentic Access
  operation_count: 16
  slug: hamming-ai-agentic-access
  summary_line: 16 operations · 11 acting
api_count: 1
apis:
- baseURL: https://app.hamming.ai/api/rest
  baseurl_source: declared
  description: Manage datasets of test cases and scenarios.
  name: Hamming AI Datasets API
  slug: hamming-ai-datasets-api
- baseURL: https://app.hamming.ai/api/rest
  baseurl_source: declared
  description: Create and run experiments and experiment items.
  name: Hamming AI Experiments API
  slug: hamming-ai-experiments-api
- baseURL: https://app.hamming.ai/api/rest
  baseurl_source: declared
  description: Ingest traces, logs, and production call logs.
  name: Hamming AI Monitoring API
  slug: hamming-ai-monitoring-api
- baseURL: https://app.hamming.ai/api/rest
  baseurl_source: declared
  description: List and fetch versioned prompts from the registry.
  name: Hamming AI Prompts API
  slug: hamming-ai-prompts-api
- baseURL: https://app.hamming.ai/api/rest
  baseurl_source: declared
  description: Register custom scoring functions.
  name: Hamming AI Scoring API
  slug: hamming-ai-scoring-api
- baseURL: https://app.hamming.ai/api/rest
  baseurl_source: declared
  description: Run voice agents against datasets and retrieve experiment calls.
  name: Hamming AI Voice Testing API
  slug: hamming-ai-voice-testing-api
artifact_total: 20
collections:
- collection_type: open
  name: Hamming AI REST Datasets API
  slug: open-hamming-ai-datasets-api
- collection_type: open
  name: Hamming AI REST Datasets Experiments API
  slug: open-hamming-ai-experiments-api
- collection_type: open
  name: Hamming AI REST Datasets Monitoring API
  slug: open-hamming-ai-monitoring-api
- collection_type: open
  name: Hamming AI REST Datasets Prompts API
  slug: open-hamming-ai-prompts-api
- collection_type: open
  name: Hamming AI REST Datasets Scoring API
  slug: open-hamming-ai-scoring-api
- collection_type: open
  name: Hamming AI REST Datasets Voice Testing API
  slug: open-hamming-ai-voice-testing-api
- collection_type: open
  name: Hamming AI REST API
  slug: open-hamming-ai
common:
- group: company
  title: ''
  type: Blog
  url: https://hamming.ai/blog
- group: other
  href: https://artifacts.apis.io/hamming-ai/capabilities/hamming-ai-capability-edges.yml
  title: ''
  type: CapabilityMap
  url: capabilities/hamming-ai-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/hamming-ai/agentic-access/hamming-ai-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/hamming-ai-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/hamming-ai/security/hamming-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/hamming-ai-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/hamming-ai/authentication/hamming-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/hamming-ai-authentication.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/HammingHQ
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/hammingai
- group: company
  title: ''
  type: Website
  url: https://hamming.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.hamming.ai
- group: commercial
  href: https://artifacts.apis.io/hamming-ai/plans/hamming-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/hamming-ai-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/hamming-ai/rate-limits/hamming-ai-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/hamming-ai-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/hamming-ai/finops/hamming-ai-finops.yml
  title: ''
  type: FinOps
  url: finops/hamming-ai-finops.yml
created: '2026-06-21'
description: Hamming AI is a testing, evaluation, and observability platform for voice and LLM AI agents. Its REST API runs experiments and voice/call test runs against your agents, manages datasets, registers custom scorers and evaluations, and ingests traces, logs, and production call logs for monitoring. A prompt optimizer and registry round out the platform.
finops:
- has_sources: true
  method: generated
  name: Hamming AI Finops
  primary_unit: ''
  service_category: AI and Machine Learning
  slug: hamming-ai-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/hamming-ai.png
layout: provider
modified: '2026-10-06'
name: Hamming AI
nav: Providers
network: true
overview: 'Hamming AI publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 6 APIs, including Datasets API, Experiments API, Monitoring API, and 3 more. Tagged areas include Artificial Intelligence, Voice Agents, LLM, Testing, and Evaluation.


  The Hamming AI catalog on APIs.io includes 1 Spectral governance ruleset.


  Hamming AI''s developer surface includes engineering blog, authentication, documentation, and 9 more developer resources.'
plans:
- name: Hamming AI Plans Pricing
  plan_count: 2
  slug: hamming-ai-plans-pricing
random_paper: 22
rate_limits:
- limit_count: 3
  name: Hamming AI Rate Limits
  slug: hamming-ai-rate-limits
rules:
- authorship: generated
  effective_rule_count: 109
  extends:
  - spectral:oas
  name: Hamming AI API Rules
  rule_count: 68
  severity_counts:
    error: 64
    hint: 0
    info: 1
    warn: 3
  slug: hamming-ai-rules
score:
  band: emerging
  composite: 25.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.86
      facet: regulatory
      mean: 17.9
      score: 5.5
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 27.67
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 25.11
  coverage:
    artifact_dirs: 16
    catalog_earned: 46.5
    catalog_earned_first_party: 0.0
    catalog_gap: 68.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 4.3
    contract_governance: 13.6
    contract_quality: 55.7
    developer_ergonomics: 15.5
    discoverability: 66.1
    operational_transparency: 11.9
  previous_composite: 25.1
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 6
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 5.5
  schema_version: 0.30.0
  scored_at: '2026-11-28'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/hamming-ai/hamming-ai-2026-07-25T220600.png
security:
- kind: authentication
  name: Hamming AI Authentication
  slug: hamming-ai-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Hamming AI Domain Security
  slug: hamming-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: hamming-ai
tags:
- Artificial Intelligence
- Voice Agents
- LLM
- Testing
- Evaluation
- Observability
website: https://hamming.ai/
---
