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
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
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
  score: 24.4
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 7
  human_in_the_loop: 0
  name: Swimlane Agentic Access
  operation_count: 28
  slug: swimlane-agentic-access
  summary_line: 28 operations · 7 acting
api_count: 1
apis:
- description: 'The Swimlane Turbine API provides access to the cloud-native Turbine platform, enabling integration with 500+ security tools and connectors. The Turbine API connector supports generic API requests to '
  name: Swimlane Turbine API
  slug: swimlane-turbine-api
- description: Swimlane provides a SCIM v2 API for user lifecycle management and provisioning on Business plans. The SCIM endpoint uses a separately generated bearer token for authentication and enables automated us
  name: Swimlane SCIM API
  slug: swimlane-scim-api
- baseURL: https://{your-instance}.swimlane.app/api
  baseurl_source: declared
  description: Application (workspace) management endpoints
  name: Swimlane Applications API
  slug: swimlane-applications-api
- baseURL: https://{your-instance}.swimlane.app/api
  baseurl_source: declared
  description: Endpoints for obtaining and managing authentication tokens
  name: Swimlane Authentication API
  slug: swimlane-authentication-api
- baseURL: https://{your-instance}.swimlane.app/api
  baseurl_source: declared
  description: Group management endpoints
  name: Swimlane Groups API
  slug: swimlane-groups-api
- baseURL: https://{your-instance}.swimlane.app/api
  baseurl_source: declared
  description: Job logging and status endpoints
  name: Swimlane Logging API
  slug: swimlane-logging-api
- baseURL: https://{your-instance}.swimlane.app/api
  baseurl_source: declared
  description: Record CRUD and search endpoints
  name: Swimlane Records API
  slug: swimlane-records-api
- baseURL: https://{your-instance}.swimlane.app/api
  baseurl_source: declared
  description: Report management and execution endpoints
  name: Swimlane Reports API
  slug: swimlane-reports-api
- baseURL: https://{your-instance}.swimlane.app/api
  baseurl_source: declared
  description: Server settings and configuration
  name: Swimlane Settings API
  slug: swimlane-settings-api
- baseURL: https://{your-instance}.swimlane.app/api
  baseurl_source: declared
  description: Task management and execution endpoints
  name: Swimlane Tasks API
  slug: swimlane-tasks-api
- baseURL: https://{your-instance}.swimlane.app/api
  baseurl_source: declared
  description: User management endpoints
  name: Swimlane Users API
  slug: swimlane-users-api
artifact_total: 35
collections:
- collection_type: open
  name: Swimlane REST Applications API
  slug: open-swimlane-applications-api
- collection_type: open
  name: Swimlane REST Applications Authentication API
  slug: open-swimlane-authentication-api
- collection_type: open
  name: Swimlane REST Applications Groups API
  slug: open-swimlane-groups-api
- collection_type: open
  name: Swimlane REST Applications Logging API
  slug: open-swimlane-logging-api
- collection_type: open
  name: Swimlane REST Applications Records API
  slug: open-swimlane-records-api
- collection_type: open
  name: Swimlane REST Applications Reports API
  slug: open-swimlane-reports-api
- collection_type: open
  name: Swimlane REST Applications Settings API
  slug: open-swimlane-settings-api
- collection_type: open
  name: Swimlane REST Applications Tasks API
  slug: open-swimlane-tasks-api
- collection_type: open
  name: Swimlane REST Applications Users API
  slug: open-swimlane-users-api
common:
- group: agent
  href: https://artifacts.apis.io/swimlane/agentic-access/swimlane-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/swimlane-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/swimlane/security/swimlane-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/swimlane-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/swimlane/security/swimlane-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/swimlane-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/swimlane/authentication/swimlane-authentication.yml
  title: ''
  type: Authentication
  url: authentication/swimlane-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://swimlane.com
- group: docs
  title: ''
  type: Documentation
  url: https://docs.swimlane.com
- group: build
  title: ''
  type: GitHubOrg
  url: https://github.com/swimlane
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/swimlane
- group: company
  title: ''
  type: Blog
  url: https://swimlane.com/blog/
- group: commercial
  title: ''
  type: Pricing
  url: https://swimlane.com/platform/
- group: other
  title: ''
  type: X
  url: https://twitter.com/swimlane
- group: commercial
  href: https://artifacts.apis.io/swimlane/plans/swimlane-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/swimlane-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/swimlane/rate-limits/swimlane-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/swimlane-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/swimlane/finops/swimlane-finops.yml
  title: ''
  type: FinOps
  url: finops/swimlane-finops.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/swimlane/swimlane-turbine-plugin
created: '2026-06-13'
description: Swimlane is a security orchestration, automation, and response (SOAR) platform that provides a REST API for managing playbooks, cases, alerts, workflows, and integrating with security tools. The Swimlane Turbine platform offers agentic AI automation for security operations, enabling enterprise security teams and MSSPs to automate threat detection, incident response, and compliance workflows at scale. The REST API supports bearer token and personal access token (PAT) authentication and exposes endpoints for users, roles, records, applications, playbooks, and more.
examples:
- key_count: 4
  name: Swimlane Authenticate Example
  slug: swimlane-authenticate-example
- key_count: 3
  name: Swimlane Create Record Example
  slug: swimlane-create-record-example
- key_count: 3
  name: Swimlane Search Records Example
  slug: swimlane-search-records-example
finops:
- has_sources: false
  method: generated
  name: Swimlane Finops
  primary_unit: ''
  service_category: ''
  slug: swimlane-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/swimlane.png
json_schemas:
- name: Swimlane Application
  property_count: 5
  slug: swimlane-app
- name: Swimlane Record
  property_count: 8
  slug: swimlane-record
- name: Swimlane User
  property_count: 9
  slug: swimlane-user
jsonld:
- class_count: 11
  name: Swimlane Context
  property_count: 30
  slug: swimlane-context
layout: provider
modified: '2026-06-13'
name: Swimlane
nav: Providers
network: true
overview: 'Swimlane publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 11 APIs, including Applications API, Authentication API, Groups API, and 8 more. Tagged areas include SOAR, Security Orchestration, Automation, Incident Response, and Playbooks.


  The Swimlane catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Swimlane''s developer surface includes authentication, documentation, engineering blog, pricing, and 11 more developer resources.'
plans:
- name: Swimlane Plans Pricing
  plan_count: 2
  slug: swimlane-plans-pricing
random_paper: 24
rate_limits:
- limit_count: 1
  name: Swimlane Rate Limits
  slug: swimlane-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Swimlane — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: swimlane-jsonschema-spectral-rules
score:
  band: thin
  composite: 35.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.77
      facet: regulatory
      mean: 15.1
      score: 26.9
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 34.85
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 35.92
  coverage:
    artifact_dirs: 19
    catalog_earned: 55.3
    catalog_earned_first_party: 0.0
    catalog_gap: 59.8
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 12.8
    contract_governance: 9.8
    contract_quality: 61.7
    developer_ergonomics: 29.5
    discoverability: 73.2
    operational_transparency: 19.0
  previous_composite: 35.9
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 9
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 26.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/swimlane/swimlane-2026-06-20T194822.png
security:
- kind: authentication
  name: Swimlane Authentication
  slug: swimlane-authentication
  summary_line: apiKey/http · 2 schemes
- kind: domain-security
  name: Swimlane Domain Security
  slug: swimlane-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Swimlane Vulnerability Disclosure
  slug: swimlane-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: swimlane
tags:
- SOAR
- Security Orchestration
- Automation
- Incident Response
- Playbooks
- Case Management
- Security Operations
- AI Agents
website: https://swimlane.com
---
