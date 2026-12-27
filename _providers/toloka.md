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
    agent_skills: partial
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
    pagination_ratio: paginated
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
  score: 23.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 20
  human_in_the_loop: 0
  name: Toloka Agentic Access
  operation_count: 39
  slug: toloka-agentic-access
  summary_line: 39 operations · 20 acting
api_count: 1
apis:
- baseURL: https://api.toloka.ai/api/v1
  baseurl_source: declared
  description: Retrieve Toloker responses and accept or reject completed assignments.
  name: Toloka Assignments API
  slug: toloka-assignments-api
- baseURL: https://api.toloka.ai/api/v1
  baseurl_source: declared
  description: Retrieve files Tolokers attached to their assignments.
  name: Toloka Attachments API
  slug: toloka-attachments-api
- baseURL: https://api.toloka.ai/api/v1
  baseurl_source: declared
  description: Track the status of asynchronous operations.
  name: Toloka Operations API
  slug: toloka-operations-api
- baseURL: https://api.toloka.ai/api/v1
  baseurl_source: declared
  description: Create, configure, open, and close pools of tasks for Tolokers.
  name: Toloka Pools API
  slug: toloka-pools-api
- baseURL: https://api.toloka.ai/api/v1
  baseurl_source: declared
  description: Create and manage projects that define task interface and instructions.
  name: Toloka Projects API
  slug: toloka-projects-api
- baseURL: https://api.toloka.ai/api/v1
  baseurl_source: declared
  description: Create and manage skills assigned to Tolokers.
  name: Toloka Skills API
  slug: toloka-skills-api
- baseURL: https://api.toloka.ai/api/v1
  baseurl_source: declared
  description: Upload and retrieve task suites (groups of tasks shown together).
  name: Toloka Task Suites API
  slug: toloka-task-suites-api
- baseURL: https://api.toloka.ai/api/v1
  baseurl_source: declared
  description: Upload and retrieve individual tasks.
  name: Toloka Tasks API
  slug: toloka-tasks-api
- baseURL: https://api.toloka.ai/api/v1
  baseurl_source: declared
  description: Create and manage training pools used to qualify Tolokers.
  name: Toloka Training API
  slug: toloka-training-api
- baseURL: https://api.toloka.ai/api/v1
  baseurl_source: declared
  description: Issue bonus payments to Tolokers.
  name: Toloka User Bonuses API
  slug: toloka-user-bonuses-api
- baseURL: https://api.toloka.ai/api/v1
  baseurl_source: declared
  description: Restrict Tolokers from a pool, project, or all projects.
  name: Toloka User Restrictions API
  slug: toloka-user-restrictions-api
- baseURL: https://api.toloka.ai/api/v1
  baseurl_source: declared
  description: Subscribe to platform events delivered to your endpoint.
  name: Toloka Webhook Subscriptions API
  slug: toloka-webhook-subscriptions-api
artifact_total: 33
collections:
- collection_type: open
  name: Toloka Assignments API
  slug: open-toloka-assignments-api
- collection_type: open
  name: Toloka Assignments Attachments API
  slug: open-toloka-attachments-api
- collection_type: open
  name: Toloka Assignments Operations API
  slug: open-toloka-operations-api
- collection_type: open
  name: Toloka Assignments Pools API
  slug: open-toloka-pools-api
- collection_type: open
  name: Toloka Assignments Projects API
  slug: open-toloka-projects-api
- collection_type: open
  name: Toloka Assignments Skills API
  slug: open-toloka-skills-api
- collection_type: open
  name: Toloka Assignments Task Suites API
  slug: open-toloka-task-suites-api
- collection_type: open
  name: Toloka Assignments Tasks API
  slug: open-toloka-tasks-api
- collection_type: open
  name: Toloka Assignments Training API
  slug: open-toloka-training-api
- collection_type: open
  name: Toloka Assignments User Bonuses API
  slug: open-toloka-user-bonuses-api
- collection_type: open
  name: Toloka Assignments User Restrictions API
  slug: open-toloka-user-restrictions-api
- collection_type: open
  name: Toloka Assignments Webhook Subscriptions API
  slug: open-toloka-webhook-subscriptions-api
- collection_type: open
  name: Toloka API
  slug: open-toloka
common:
- group: other
  href: https://artifacts.apis.io/toloka/capabilities/toloka-capability-edges.yml
  title: Toloka Business Capability Map
  type: CapabilityMap
  url: capabilities/toloka-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/toloka/agentic-access/toloka-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/toloka-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/toloka/security/toloka-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/toloka-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/toloka/security/toloka-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/toloka-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/toloka/authentication/toloka-authentication.yml
  title: ''
  type: Authentication
  url: authentication/toloka-authentication.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Toloka
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/toloka
- group: company
  title: ''
  type: Website
  url: https://toloka.ai
- group: docs
  title: ''
  type: Documentation
  url: https://toloka.ai/docs/api/
- group: commercial
  href: https://artifacts.apis.io/toloka/plans/toloka-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/toloka-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/toloka/rate-limits/toloka-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/toloka-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/toloka/finops/toloka-finops.yml
  title: ''
  type: FinOps
  url: finops/toloka-finops.yml
- group: company
  title: ''
  type: Blog
  url: https://toloka.ai/blog
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/toloka/tendem-mcp
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/toloka/tolokaforge
created: '2026-06-21'
description: Toloka is a data-labeling and human-data platform that powers human-in-the-loop pipelines for training and evaluating AI. The Toloka API lets requesters programmatically create projects, configure pools of crowdsourced tasks, upload tasks and task suites, collect and review Toloker responses, and track asynchronous operations, with a companion toloka-kit Python SDK.
finops:
- has_sources: true
  method: generated
  name: Toloka Finops
  primary_unit: ''
  service_category: AI and Machine Learning
  slug: toloka-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/toloka.png
layout: provider
modified: '2026-06-21'
name: Toloka
nav: Providers
network: true
overview: 'Toloka publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 12 APIs, including Assignments API, Attachments API, Operations API, and 9 more. Tagged areas include Data Labeling, Crowdsourcing, Human-in-the-loop, Training Data, and Artificial Intelligence.


  The Toloka catalog on APIs.io includes 1 Spectral governance ruleset.


  Toloka''s developer surface includes authentication, documentation, engineering blog, and 12 more developer resources.'
plans:
- name: Toloka Plans Pricing
  plan_count: 2
  slug: toloka-plans-pricing
random_paper: 10
rate_limits:
- limit_count: 4
  name: Toloka Rate Limits
  slug: toloka-rate-limits
rules:
- authorship: generated
  effective_rule_count: 101
  extends:
  - spectral:oas
  name: Toloka API Rules
  rule_count: 60
  severity_counts:
    error: 56
    hint: 0
    info: 1
    warn: 3
  slug: toloka-rules
score:
  band: thin
  composite: 32.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.69
      facet: regulatory
      mean: 15.1
      score: 19.7
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 32.18
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 32.17
  coverage:
    artifact_dirs: 17
    catalog_earned: 46.5
    catalog_earned_first_party: 0.0
    catalog_gap: 68.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 4.3
    contract_governance: 13.6
    contract_quality: 48.2
    developer_ergonomics: 37.7
    discoverability: 73.2
    operational_transparency: 21.4
  previous_composite: 32.2
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 12
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 19.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/toloka/toloka-2026-09-02T163853.png
security:
- kind: authentication
  name: Toloka Authentication
  slug: toloka-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Toloka Domain Security
  slug: toloka-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Toloka Vulnerability Disclosure
  slug: toloka-vulnerability-disclosure
  summary_line: Hackerone · security.txt · contact published
slug: toloka
tags:
- Data Labeling
- Crowdsourcing
- Human-in-the-loop
- Training Data
- Artificial Intelligence
website: https://toloka.ai
---
