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
  - '{''url'': ''https://robocorp.com'', ''status'': 301, ''note'': ''declared website redirects to https://sema4.ai/ — a different registrable domain (robocorp.com -> sema4.ai), possible rename or acquisition (probed 2026-09-03, roadmap#169)''}'
  trial: false
  try_now: true
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: verified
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
  score: 26.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 22
  human_in_the_loop: 1
  name: Robocorp Agentic Access
  operation_count: 44
  slug: robocorp-agentic-access
  summary_line: 44 operations · 22 acting · 1 human-in-the-loop
api_count: 1
apis:
- description: The RPA Framework is an open-source collection of Python libraries for robotic process automation designed for use with Robot Framework and Python. It includes libraries for browser automation, deskto
  name: RPA Framework
  slug: rpa-framework
- baseURL: https://cloud.robocorp.com/api/v1
  baseurl_source: declared
  description: Asset storage management
  name: Robocorp Assets API
  slug: robocorp-assets-api
- baseURL: https://cloud.robocorp.com/api/v1
  baseurl_source: declared
  description: AI assistant management
  name: Robocorp Assistants API
  slug: robocorp-assistants-api
- baseURL: https://cloud.robocorp.com/api/v1
  baseurl_source: declared
  description: Process execution and monitoring
  name: Robocorp Process Runs API
  slug: robocorp-process-runs-api
- baseURL: https://cloud.robocorp.com/api/v1
  baseurl_source: declared
  description: Process definition and management
  name: Robocorp Processes API
  slug: robocorp-processes-api
- baseURL: https://cloud.robocorp.com/api/v1
  baseurl_source: declared
  description: Individual step execution details
  name: Robocorp Step Runs API
  slug: robocorp-step-runs-api
- baseURL: https://cloud.robocorp.com/api/v1
  baseurl_source: declared
  description: Task package deployment
  name: Robocorp Task Packages API
  slug: robocorp-task-packages-api
- baseURL: https://cloud.robocorp.com/api/v1
  baseurl_source: declared
  description: Secret management
  name: Robocorp Vault API
  slug: robocorp-vault-api
- baseURL: https://cloud.robocorp.com/api/v1
  baseurl_source: declared
  description: Webhook configuration
  name: Robocorp Webhooks API
  slug: robocorp-webhooks-api
- baseURL: https://cloud.robocorp.com/api/v1
  baseurl_source: declared
  description: Work item queue management
  name: Robocorp Work Items API
  slug: robocorp-work-items-api
- baseURL: https://cloud.robocorp.com/api/v1
  baseurl_source: declared
  description: Worker group organization
  name: Robocorp Worker Groups API
  slug: robocorp-worker-groups-api
- baseURL: https://cloud.robocorp.com/api/v1
  baseurl_source: declared
  description: Worker agent management
  name: Robocorp Workers API
  slug: robocorp-workers-api
- baseURL: https://cloud.robocorp.com/api/v1
  baseurl_source: declared
  description: Workspace information
  name: Robocorp Workspace API
  slug: robocorp-workspace-api
artifact_total: 52
collections:
- collection_type: postman
  name: Robocorp Control Room Assets API
  slug: postman-robocorp-assets-api
- collection_type: postman
  name: Robocorp Control Room Assets Assistants API
  slug: postman-robocorp-assistants-api
- collection_type: postman
  name: Robocorp Control Room Assets Process Runs API
  slug: postman-robocorp-process-runs-api
- collection_type: postman
  name: Robocorp Control Room Assets Processes API
  slug: postman-robocorp-processes-api
- collection_type: postman
  name: Robocorp Control Room Assets Step Runs API
  slug: postman-robocorp-step-runs-api
- collection_type: postman
  name: Robocorp Control Room Assets Task Packages API
  slug: postman-robocorp-task-packages-api
- collection_type: postman
  name: Robocorp Control Room Assets Vault API
  slug: postman-robocorp-vault-api
- collection_type: postman
  name: Robocorp Control Room Assets Webhooks API
  slug: postman-robocorp-webhooks-api
- collection_type: postman
  name: Robocorp Control Room Assets Work Items API
  slug: postman-robocorp-work-items-api
- collection_type: postman
  name: Robocorp Control Room Assets Worker Groups API
  slug: postman-robocorp-worker-groups-api
- collection_type: postman
  name: Robocorp Control Room Assets Workers API
  slug: postman-robocorp-workers-api
- collection_type: postman
  name: Robocorp Control Room Assets Workspace API
  slug: postman-robocorp-workspace-api
- collection_type: open
  name: Robocorp Control Room Assets API
  slug: open-robocorp-assets-api
- collection_type: open
  name: Robocorp Control Room Assets Assistants API
  slug: open-robocorp-assistants-api
- collection_type: open
  name: Robocorp Control Room API
  slug: open-robocorp-control-room
- collection_type: open
  name: Robocorp Control Room Assets Process Runs API
  slug: open-robocorp-process-runs-api
- collection_type: open
  name: Robocorp Control Room Assets Processes API
  slug: open-robocorp-processes-api
- collection_type: open
  name: Robocorp Control Room Assets Step Runs API
  slug: open-robocorp-step-runs-api
- collection_type: open
  name: Robocorp Control Room Assets Task Packages API
  slug: open-robocorp-task-packages-api
- collection_type: open
  name: Robocorp Control Room Assets Vault API
  slug: open-robocorp-vault-api
- collection_type: open
  name: Robocorp Control Room Assets Webhooks API
  slug: open-robocorp-webhooks-api
- collection_type: open
  name: Robocorp Control Room Assets Work Items API
  slug: open-robocorp-work-items-api
- collection_type: open
  name: Robocorp Control Room Assets Worker Groups API
  slug: open-robocorp-worker-groups-api
- collection_type: open
  name: Robocorp Control Room Assets Workers API
  slug: open-robocorp-workers-api
- collection_type: open
  name: Robocorp Control Room Assets Workspace API
  slug: open-robocorp-workspace-api
common:
- group: commercial
  href: https://artifacts.apis.io/robocorp/plans/robocorp-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/robocorp-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/robocorp/rate-limits/robocorp-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/robocorp-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/robocorp/finops/robocorp-finops.yml
  title: ''
  type: FinOps
  url: finops/robocorp-finops.yml
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/robocorp/overview
- group: agent
  href: https://artifacts.apis.io/robocorp/agentic-access/robocorp-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/robocorp-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/robocorp/security/robocorp-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/robocorp-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/robocorp/authentication/robocorp-authentication.yml
  title: ''
  type: Authentication
  url: authentication/robocorp-authentication.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/robocorp
- group: company
  title: ''
  type: Website
  url: https://robocorp.com
- group: docs
  title: ''
  type: Documentation
  url: https://robocorp.com/docs
- group: build
  title: ''
  type: GitHub
  url: https://github.com/robocorp
- group: other
  title: ''
  type: PyPI
  url: https://pypi.org/project/robocorp/
- group: company
  title: ''
  type: Blog
  url: https://robocorp.com/blog
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://robocorp.com/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://robocorp.com/terms-of-service
- group: operate
  title: ''
  type: StatusPage
  url: https://status.robocorp.com
- group: operate
  title: ''
  type: ChangeLog
  url: https://robocorp.com/docs/changelog
- group: design
  title: ''
  type: JSONLDContext
  url: https://raw.githubusercontent.com/api-evangelist/robocorp/refs/heads/main/json-ld/robocorp-context.jsonld
- group: design
  title: ''
  type: Vocabulary
  url: https://raw.githubusercontent.com/api-evangelist/robocorp/refs/heads/main/vocabulary/robocorp-vocabulary.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/robocorp/robocorp
created: '2026-03-27'
description: Robocorp is an open source RPA and workflow automation platform for building Python-based automation bots. The platform provides the Control Room API for managing workspaces, workers, processes, work items, assets, vaults, webhooks, and task packages. Robocorp also provides the RPA Framework, an open-source collection of Python libraries for robotic process automation including browser, desktop, email, Excel, PDF, and cloud service automation. The platform has evolved toward Sema4 AI for AI-powered automation actions.
examples:
- key_count: 2
  name: Robocorp Create Work Item Example
  slug: robocorp-create-work-item-example
- key_count: 2
  name: Robocorp Start Process Run Example
  slug: robocorp-start-process-run-example
finops:
- has_sources: false
  method: generated
  name: Robocorp Finops
  primary_unit: request
  service_category: API
  slug: robocorp-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/robocorp.png
json_schemas:
- name: Robocorp Process
  property_count: 7
  slug: robocorp-process
- name: Robocorp Work Item
  property_count: 7
  slug: robocorp-work-item
json_structures:
- name: Robocorp Process Structure
  property_count: 0
  slug: robocorp-process-structure
jsonld:
- class_count: 34
  name: Robocorp Context
  property_count: 0
  slug: robocorp-context
layout: provider
modified: '2026-05-19'
name: Robocorp
nav: Providers
network: true
overview: 'Robocorp publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 13 APIs, including Assets API, Assistants API, Process Runs API, and 10 more. Tagged areas include RPA, Workflow Automation, Python, Open Source, and Automation.


  The Robocorp catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  Robocorp''s developer surface includes authentication, documentation, GitHub presence, engineering blog, changelog, and 15 more developer resources.'
plans:
- name: Robocorp Plans Pricing
  plan_count: 3
  slug: robocorp-plans-pricing
random_paper: 30
rate_limits:
- limit_count: 5
  name: Robocorp Rate Limits
  slug: robocorp-rate-limits
rules:
- authorship: unmarked
  effective_rule_count: 54
  extends:
  - spectral:oas
  name: Robocorp — control room rules
  rule_count: 13
  severity_counts:
    error: 2
    hint: 0
    info: 4
    warn: 7
  slug: robocorp-control-room-rules
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Robocorp — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 4
  slug: robocorp-jsonschema-spectral-rules
score:
  band: thin
  composite: 36.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.48
      facet: regulatory
      mean: 15.1
      score: 18.3
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 36.26
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 36.03
  coverage:
    artifact_dirs: 21
    catalog_earned: 59.5
    catalog_earned_first_party: 0.0
    catalog_gap: 55.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 14.9
    contract_governance: 13.6
    contract_quality: 67.4
    developer_ergonomics: 28.4
    discoverability: 57.1
    operational_transparency: 26.2
  previous_composite: 36.0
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
    score: 18.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/robocorp/robocorp-2026-06-20T193143.png
security:
- kind: authentication
  name: Robocorp Authentication
  slug: robocorp-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Robocorp Domain Security
  slug: robocorp-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: robocorp
tags:
- RPA
- Workflow Automation
- Python
- Open Source
- Automation
website: https://robocorp.com
---
