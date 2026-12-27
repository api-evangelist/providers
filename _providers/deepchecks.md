---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Freemium (free trial) · Self-serve signup
  onboarding: self-serve
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - security
  trial: true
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
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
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
  score: 18.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 5
  human_in_the_loop: 0
  name: Deepchecks Agentic Access
  operation_count: 12
  slug: deepchecks-agentic-access
  summary_line: 12 operations · 5 acting
api_count: 1
apis:
- description: The AGPL-3.0 licensed open-source Python package for continuous validation of tabular, computer-vision, and LLM/NLP data and models. Distributed via PyPI (pip install deepchecks); a Python library rat
  name: Deepchecks Open-Source Testing
  slug: open-source-testing
- baseURL: https://app.llm.deepchecks.com/api/v1
  baseurl_source: declared
  description: Versions of an evaluation application.
  name: Deepchecks Application Versions API
  slug: deepchecks-application-versions-api
- baseURL: https://app.llm.deepchecks.com/api/v1
  baseurl_source: declared
  description: Evaluation applications.
  name: Deepchecks Applications API
  slug: deepchecks-applications-api
- baseURL: https://app.llm.deepchecks.com/api/v1
  baseurl_source: declared
  description: LLM interaction logging and retrieval.
  name: Deepchecks Interactions API
  slug: deepchecks-interactions-api
- baseURL: https://app.llm.deepchecks.com/api/v1
  baseurl_source: declared
  description: LLM property definitions.
  name: Deepchecks Properties API
  slug: deepchecks-properties-api
- baseURL: https://app.llm.deepchecks.com/api/v1
  baseurl_source: declared
  description: Raw tracing spans.
  name: Deepchecks Spans API
  slug: deepchecks-spans-api
- baseURL: https://app.llm.deepchecks.com/api/v1
  baseurl_source: declared
  description: Backend metadata.
  name: Deepchecks System API
  slug: deepchecks-system-api
artifact_total: 21
collections:
- collection_type: open
  name: Deepchecks LLM Evaluation Application Versions API
  slug: open-deepchecks-application-versions-api
- collection_type: open
  name: Deepchecks LLM Evaluation Application Versions Applications API
  slug: open-deepchecks-applications-api
- collection_type: open
  name: Deepchecks LLM Evaluation Application Versions Interactions API
  slug: open-deepchecks-interactions-api
- collection_type: open
  name: Deepchecks LLM Evaluation Application Versions Properties API
  slug: open-deepchecks-properties-api
- collection_type: open
  name: Deepchecks LLM Evaluation Application Versions Spans API
  slug: open-deepchecks-spans-api
- collection_type: open
  name: Deepchecks LLM Evaluation Application Versions System API
  slug: open-deepchecks-system-api
- collection_type: open
  name: Deepchecks LLM Evaluation API
  slug: open-deepchecks
common:
- group: other
  href: https://artifacts.apis.io/deepchecks/capabilities/deepchecks-capability-edges.yml
  title: Deepchecks Business Capability Map
  type: CapabilityMap
  url: capabilities/deepchecks-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/deepchecks/agentic-access/deepchecks-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/deepchecks-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/deepchecks/security/deepchecks-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/deepchecks-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/deepchecks/authentication/deepchecks-authentication.yml
  title: ''
  type: Authentication
  url: authentication/deepchecks-authentication.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/deepchecks
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/deepchecks
- group: company
  title: ''
  type: Website
  url: https://www.deepchecks.com
- group: docs
  title: ''
  type: Documentation
  url: https://llmdocs.deepchecks.com
- group: commercial
  href: https://artifacts.apis.io/deepchecks/plans/deepchecks-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/deepchecks-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/deepchecks/rate-limits/deepchecks-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/deepchecks-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/deepchecks/finops/deepchecks-finops.yml
  title: ''
  type: FinOps
  url: finops/deepchecks-finops.yml
created: '2026-06-20'
description: Deepchecks is an ML and LLM testing, evaluation, and monitoring platform. Its cloud LLM Evaluation product exposes a REST API for logging LLM interactions, managing applications and versions, retrieving annotations, and configuring evaluation properties, while its open-source Python packages provide continuous validation of tabular, computer-vision, and LLM data and models.
finops:
- has_sources: true
  method: generated
  name: Deepchecks Finops
  primary_unit: ''
  service_category: AI and Machine Learning
  slug: deepchecks-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/deepchecks.png
layout: provider
modified: '2026-06-20'
name: Deepchecks
nav: Providers
network: true
overview: 'Deepchecks publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 7 APIs, including Application Versions API, Applications API, Interactions API, and 4 more. Tagged areas include Artificial Intelligence, LLM, Evaluation, Testing, and Monitoring.


  The Deepchecks catalog on APIs.io includes 1 Spectral governance ruleset.


  Deepchecks'' developer surface includes authentication, documentation, and 9 more developer resources.'
plans:
- name: Deepchecks Plans Pricing
  plan_count: 4
  slug: deepchecks-plans-pricing
random_paper: 39
rate_limits:
- limit_count: 4
  name: Deepchecks Rate Limits
  slug: deepchecks-rate-limits
rules:
- authorship: generated
  effective_rule_count: 103
  extends:
  - spectral:oas
  name: Deepchecks API Rules
  rule_count: 62
  severity_counts:
    error: 59
    hint: 0
    info: 2
    warn: 1
  slug: deepchecks-rules
score:
  band: emerging
  composite: 25.4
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
    base: 27.31
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 25.42
  coverage:
    artifact_dirs: 16
    catalog_earned: 47.5
    catalog_earned_first_party: 0.0
    catalog_gap: 67.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 13.6
    contract_quality: 46.3
    developer_ergonomics: 19.8
    discoverability: 73.2
    operational_transparency: 11.9
  previous_composite: 25.4
  provenance:
    agentic_access: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 6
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
screenshot: https://apis.io/screenshots/deepchecks/deepchecks-2026-06-20T175801.png
security:
- kind: authentication
  name: Deepchecks Authentication
  slug: deepchecks-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Deepchecks Domain Security
  slug: deepchecks-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: deepchecks
tags:
- Artificial Intelligence
- LLM
- Evaluation
- Testing
- Monitoring
website: https://www.deepchecks.com
---
