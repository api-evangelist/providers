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
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: false
    event_surface_described: false
    idempotency: verified
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: paginated
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 49.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 35
  human_in_the_loop: 3
  name: Semaphore Agentic Access
  operation_count: 59
  slug: semaphore-agentic-access
  summary_line: 59 operations · 35 acting · 3 human-in-the-loop
api_count: 1
apis:
- baseURL: https://{organization}.semaphoreci.com/api/v1alpha
  baseurl_source: declared
  description: Dashboard management
  name: Semaphore Dashboards API
  slug: semaphore-dashboards-api
- baseURL: https://{organization}.semaphoreci.com/api/v1alpha
  baseurl_source: declared
  description: Deployment target management
  name: Semaphore DeploymentTargets API
  slug: semaphore-deploymenttargets-api
- baseURL: https://{organization}.semaphoreci.com/api/v1alpha
  baseurl_source: declared
  description: Notification management
  name: Semaphore Notifications API
  slug: semaphore-notifications-api
- baseURL: https://{organization}.semaphoreci.com/api/v1alpha
  baseurl_source: declared
  description: Pipeline management
  name: Semaphore Pipelines API
  slug: semaphore-pipelines-api
- baseURL: https://{organization}.semaphoreci.com/api/v1alpha
  baseurl_source: declared
  description: Project management
  name: Semaphore Projects API
  slug: semaphore-projects-api
- baseURL: https://{organization}.semaphoreci.com/api/v1alpha
  baseurl_source: declared
  description: Project-level secrets
  name: Semaphore ProjectSecrets API
  slug: semaphore-projectsecrets-api
- baseURL: https://{organization}.semaphoreci.com/api/v1alpha
  baseurl_source: declared
  description: Organization-level secrets
  name: Semaphore Secrets API
  slug: semaphore-secrets-api
- baseURL: https://{organization}.semaphoreci.com/api/v1alpha
  baseurl_source: declared
  description: Self-hosted agent management
  name: Semaphore SelfHostedAgents API
  slug: semaphore-selfhostedagents-api
- baseURL: https://{organization}.semaphoreci.com/api/v1alpha
  baseurl_source: declared
  description: Self-hosted agent type management
  name: Semaphore SelfHostedAgentTypes API
  slug: semaphore-selfhostedagenttypes-api
- baseURL: https://{organization}.semaphoreci.com/api/v1alpha
  baseurl_source: declared
  description: Task management
  name: Semaphore Tasks API
  slug: semaphore-tasks-api
- baseURL: https://{organization}.semaphoreci.com/api/v1alpha
  baseurl_source: declared
  description: Workflow management
  name: Semaphore Workflows API
  slug: semaphore-workflows-api
artifact_total: 32
collections:
- collection_type: open
  name: Semaphore Public Dashboards API
  slug: open-semaphore-dashboards-api
- collection_type: open
  name: Semaphore Public Dashboards DeploymentTargets API
  slug: open-semaphore-deploymenttargets-api
- collection_type: open
  name: Semaphore Public Dashboards Notifications API
  slug: open-semaphore-notifications-api
- collection_type: open
  name: Semaphore Public Dashboards Pipelines API
  slug: open-semaphore-pipelines-api
- collection_type: open
  name: Semaphore Public Dashboards Projects API
  slug: open-semaphore-projects-api
- collection_type: open
  name: Semaphore Public Dashboards ProjectSecrets API
  slug: open-semaphore-projectsecrets-api
- collection_type: open
  name: Semaphore Public Dashboards Secrets API
  slug: open-semaphore-secrets-api
- collection_type: open
  name: Semaphore Public Dashboards SelfHostedAgents API
  slug: open-semaphore-selfhostedagents-api
- collection_type: open
  name: Semaphore Public Dashboards SelfHostedAgentTypes API
  slug: open-semaphore-selfhostedagenttypes-api
- collection_type: open
  name: Semaphore Public Dashboards Tasks API
  slug: open-semaphore-tasks-api
- collection_type: open
  name: Semaphore Public Dashboards Workflows API
  slug: open-semaphore-workflows-api
common:
- group: other
  href: https://artifacts.apis.io/semaphore/capabilities/semaphore-capability-edges.yml
  title: Semaphore Business Capability Map
  type: CapabilityMap
  url: capabilities/semaphore-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/semaphore/agentic-access/semaphore-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/semaphore-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/semaphore/security/semaphore-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/semaphore-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/semaphore/security/semaphore-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/semaphore-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/semaphore/security/semaphore-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/semaphore-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/semaphore/authentication/semaphore-authentication.yml
  title: ''
  type: Authentication
  url: authentication/semaphore-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://semaphore.io
- group: docs
  title: ''
  type: Documentation
  url: https://docs.semaphore.io
- group: build
  title: ''
  type: GitHubOrg
  url: https://github.com/semaphoreci
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/semaphore-software
- group: company
  title: ''
  type: Blog
  url: https://semaphore.io/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://semaphore.io/pricing
- group: operate
  title: ''
  type: StatusPage
  url: https://status.semaphore.io
- group: other
  title: ''
  type: X
  url: https://twitter.com/semaphoreci
- group: commercial
  href: https://artifacts.apis.io/semaphore/plans/semaphore-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/semaphore-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/semaphore/rate-limits/semaphore-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/semaphore-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/semaphore/finops/semaphore-finops.yml
  title: ''
  type: FinOps
  url: finops/semaphore-finops.yml
- group: other
  href: https://artifacts.apis.io/semaphore/compliance/semaphore-compliance.yml
  title: ''
  type: Attestations
  url: compliance/semaphore-compliance.yml
created: '2026-06-12'
description: Semaphore is a cloud-based CI/CD platform designed for high-performance engineering teams, providing fast and reliable continuous integration and continuous delivery pipelines. The platform offers a comprehensive REST API that enables programmatic management of pipelines, workflows, jobs, secrets, projects, and deployment targets for software delivery automation. Semaphore supports OAS 3.0-compliant API definitions with Swagger documentation, covering resources such as artifacts, test results, self-hosted agents, and build insights. Teams can use the API to integrate with external tools, build custom interfaces, trigger promotions, and automate their entire software delivery lifecycle.
finops:
- has_sources: false
  method: generated
  name: Semaphore Finops
  primary_unit: ''
  service_category: ''
  slug: semaphore-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/semaphore.png
jsonld:
- class_count: 18
  name: Semaphore Context
  property_count: 18
  slug: semaphore-context
layout: provider
modified: '2026-06-12'
name: Semaphore
nav: Providers
network: true
overview: 'Semaphore publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 11 APIs, including Dashboards API, DeploymentTargets API, Notifications API, and 8 more. Tagged areas include CI/CD, Continuous Integration, Continuous Delivery, Pipelines, and Workflows.


  The Semaphore catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Semaphore''s developer surface includes authentication, documentation, engineering blog, pricing, and 14 more developer resources.'
plans:
- name: Semaphore Plans Pricing
  plan_count: 4
  slug: semaphore-plans-pricing
random_paper: 4
rate_limits:
- limit_count: 6
  name: Semaphore Rate Limits
  slug: semaphore-rate-limits
rules:
- authorship: generated
  effective_rule_count: 113
  extends:
  - spectral:oas
  name: Semaphore API Rules
  rule_count: 72
  severity_counts:
    error: 64
    hint: 0
    info: 2
    warn: 6
  slug: semaphore-rules
score:
  band: developing
  composite: 43.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.95
      facet: regulatory
      mean: 15.1
      score: 28.1
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 42.3
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 43.54
  coverage:
    artifact_dirs: 22
    catalog_earned: 63.0
    catalog_earned_first_party: 0.0
    catalog_gap: 52.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 25.5
    contract_governance: 27.3
    contract_quality: 69.2
    developer_ergonomics: 23.3
    discoverability: 73.2
    operational_transparency: 35.7
  previous_composite: 43.5
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 11
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 28.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/semaphore/semaphore-2026-06-20T193644.png
security:
- kind: authentication
  name: Semaphore Authentication
  slug: semaphore-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Semaphore Domain Security
  slug: semaphore-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: vulnerability-disclosure
  name: Semaphore Vulnerability Disclosure
  slug: semaphore-vulnerability-disclosure
  summary_line: no policy recorded
- kind: trust-center
  name: Semaphore Trust Center
  slug: semaphore-trust-center
  summary_line: SOC 2, ISO 27001, PCI DSS
slug: semaphore
tags:
- CI/CD
- Continuous Integration
- Continuous Delivery
- Pipelines
- Workflows
- DevOps
- Build Automation
- Software Delivery
- Deployment
- Artifacts
- Developer Tools
website: https://semaphore.io
---
