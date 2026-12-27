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
- acting_count: 22
  human_in_the_loop: 1
  name: Orkes Agentic Access
  operation_count: 35
  slug: orkes-agentic-access
  summary_line: 35 operations · 22 acting · 1 human-in-the-loop
api_count: 1
apis:
- baseURL_template: '{baseUrl}/api'
  baseurl_source: spec_template
  description: The Authentication API from Orkes — 1 operation(s) for authentication.
  name: Orkes Authentication API
  slug: orkes-authentication-api
- baseURL_template: '{baseUrl}/api'
  baseurl_source: spec_template
  description: The Human Tasks API from Orkes — 5 operation(s) for human tasks.
  name: Orkes Human Tasks API
  slug: orkes-human-tasks-api
- baseURL_template: '{baseUrl}/api'
  baseurl_source: spec_template
  description: The Schedules API from Orkes — 4 operation(s) for schedules.
  name: Orkes Schedules API
  slug: orkes-schedules-api
- baseURL_template: '{baseUrl}/api'
  baseurl_source: spec_template
  description: The Secrets API from Orkes — 2 operation(s) for secrets.
  name: Orkes Secrets API
  slug: orkes-secrets-api
- baseURL_template: '{baseUrl}/api'
  baseurl_source: spec_template
  description: The Task Metadata API from Orkes — 2 operation(s) for task metadata.
  name: Orkes Task Metadata API
  slug: orkes-task-metadata-api
- baseURL_template: '{baseUrl}/api'
  baseurl_source: spec_template
  description: The Tasks API from Orkes — 2 operation(s) for tasks.
  name: Orkes Tasks API
  slug: orkes-tasks-api
- baseURL_template: '{baseUrl}/api'
  baseurl_source: spec_template
  description: The Workflow Execution API from Orkes — 7 operation(s) for workflow execution.
  name: Orkes Workflow Execution API
  slug: orkes-workflow-execution-api
- baseURL_template: '{baseUrl}/api'
  baseurl_source: spec_template
  description: The Workflow Metadata API from Orkes — 2 operation(s) for workflow metadata.
  name: Orkes Workflow Metadata API
  slug: orkes-workflow-metadata-api
artifact_total: 26
collections:
- collection_type: open
  name: Orkes Conductor REST Authentication API
  slug: open-orkes-authentication-api
- collection_type: open
  name: Orkes Conductor REST API
  slug: open-orkes-conductor-api
- collection_type: open
  name: Orkes Conductor REST Authentication Human Tasks API
  slug: open-orkes-human-tasks-api
- collection_type: open
  name: Orkes Conductor REST Authentication Schedules API
  slug: open-orkes-schedules-api
- collection_type: open
  name: Orkes Conductor REST Authentication Secrets API
  slug: open-orkes-secrets-api
- collection_type: open
  name: Orkes Conductor REST Authentication Task Metadata API
  slug: open-orkes-task-metadata-api
- collection_type: open
  name: Orkes Conductor REST Authentication Tasks API
  slug: open-orkes-tasks-api
- collection_type: open
  name: Orkes Conductor REST Authentication Workflow Execution API
  slug: open-orkes-workflow-execution-api
- collection_type: open
  name: Orkes Conductor REST Authentication Workflow Metadata API
  slug: open-orkes-workflow-metadata-api
common:
- group: commercial
  href: https://artifacts.apis.io/orkes/plans/orkes-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/orkes-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/orkes/rate-limits/orkes-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/orkes-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/orkes/finops/orkes-finops.yml
  title: ''
  type: FinOps
  url: finops/orkes-finops.yml
- group: other
  href: https://artifacts.apis.io/orkes/capabilities/orkes-capability-edges.yml
  title: Orkes Business Capability Map
  type: CapabilityMap
  url: capabilities/orkes-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/orkes/agentic-access/orkes-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/orkes-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/orkes/security/orkes-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/orkes-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/orkes/security/orkes-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/orkes-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/orkes/security/orkes-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/orkes-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/orkes/authentication/orkes-authentication.yml
  title: ''
  type: Authentication
  url: authentication/orkes-authentication.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/orkes-io
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/orkes-inc
- group: company
  title: ''
  type: Website
  url: https://orkes.io/
- group: agent
  title: ''
  type: LlmsText
  url: https://orkes.io/llms.txt
- group: company
  title: ''
  type: Blog
  url: https://orkes.io/blog
- group: other
  href: https://artifacts.apis.io/orkes/compliance/orkes-compliance.yml
  title: ''
  type: Attestations
  url: compliance/orkes-compliance.yml
created: '2026-03-26'
description: Orkes is a modern workflow orchestration platform built on Netflix Conductor for orchestrating microservices, AI agents, and durable workflows.
finops:
- has_sources: false
  method: generated
  name: Orkes Finops
  primary_unit: request
  service_category: API
  slug: orkes-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/orkes.png
layout: provider
modified: '2026-05-19'
name: Orkes
nav: Providers
network: true
overview: 'Orkes publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 8 APIs, including Authentication API, Human Tasks API, Schedules API, and 5 more. Tagged areas include Microservices.


  The Orkes catalog on APIs.io includes 1 Spectral governance ruleset.


  Orkes'' developer surface includes authentication, engineering blog, and 13 more developer resources.'
plans:
- name: Orkes Plans Pricing
  plan_count: 3
  slug: orkes-plans-pricing
random_paper: 28
rate_limits:
- limit_count: 5
  name: Orkes Rate Limits
  slug: orkes-rate-limits
rules:
- authorship: generated
  effective_rule_count: 99
  extends:
  - spectral:oas
  name: Orkes API Rules
  rule_count: 58
  severity_counts:
    error: 54
    hint: 0
    info: 1
    warn: 3
  slug: orkes-rules
score:
  band: thin
  composite: 32.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.43
      facet: regulatory
      mean: 15.1
      score: 24.6
      weight: 0.15
    - against: peer mean
      contribution: 1.51
      facet: upsert
      mean: 7.06
      score: 22.2
      weight: 0.1
    base: 29.55
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 32.49
  coverage:
    artifact_dirs: 19
    catalog_earned: 32.5
    catalog_earned_first_party: 0.0
    catalog_gap: 82.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 13.6
    contract_quality: 57.2
    developer_ergonomics: 14.0
    discoverability: 46.4
    operational_transparency: 21.4
  previous_composite: 32.5
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 8
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 24.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 22.2
screenshot: https://apis.io/screenshots/orkes/orkes-2026-06-20T191209.png
security:
- kind: authentication
  name: Orkes Authentication
  slug: orkes-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Orkes Domain Security
  slug: orkes-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: vulnerability-disclosure
  name: Orkes Vulnerability Disclosure
  slug: orkes-vulnerability-disclosure
  summary_line: no policy recorded
- kind: trust-center
  name: Orkes Trust Center
  slug: orkes-trust-center
  summary_line: SOC 2
slug: orkes
tags:
- Microservices
website: https://orkes.io/
---
