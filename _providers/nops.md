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
  score: 26.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 4
  human_in_the_loop: 1
  name: nOps Agentic Access
  operation_count: 12
  slug: nops-agentic-access
  summary_line: 12 operations · 4 acting · 1 human-in-the-loop
api_count: 1
apis:
- baseURL: https://app.nops.io
  baseurl_source: declared
  description: Endpoints for managing the nOps Essentials scheduler, which automates resource management tasks like starting and stopping non-production workloads to reduce costs.
  name: nOps Essentials Scheduler API
  slug: nops-essentials-scheduler-api
- baseURL: https://app.nops.io
  baseurl_source: declared
  description: Endpoints for managing and retrieving information about AWS Migration Acceleration Program (MAP) migration projects, including projects, products, and resources.
  name: nOps MAP Migration API
  slug: nops-map-migration-api
artifact_total: 46
collections:
- collection_type: open
  name: nOps Essentials Scheduler API
  slug: open-nops-essentials-scheduler-api
- collection_type: open
  name: nOps Essentials Scheduler MAP Migration API
  slug: open-nops-map-migration-api
- collection_type: open
  name: nOps API
  slug: open-nops-nops
common:
- group: commercial
  href: https://artifacts.apis.io/nops/plans/nops-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/nops-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/nops/rate-limits/nops-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/nops-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/nops/finops/nops-finops.yml
  title: ''
  type: FinOps
  url: finops/nops-finops.yml
- group: other
  href: https://artifacts.apis.io/nops/capabilities/nops-capability-edges.yml
  title: nOps Business Capability Map
  type: CapabilityMap
  url: capabilities/nops-capability-edges.yml
- group: company
  title: ''
  type: Website
  url: https://www.nops.io/
- group: agent
  href: https://artifacts.apis.io/nops/agentic-access/nops-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/nops-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/nops/security/nops-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/nops-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/nops/authentication/nops-authentication.yml
  title: ''
  type: Authentication
  url: authentication/nops-authentication.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/nops-io
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/nops
- group: company
  title: Technical Blogs & Tutorials | nOps
  type: Blog
  url: https://www.nops.io/blog/
- group: learn
  title: Webcasts and Podcasts | Live & On-Demand | nOps
  type: Webinars
  url: https://www.nops.io/webinars-and-workshops/
- group: other
  title: nCast | nOps
  type: Resources
  url: https://www.nops.io/ncast/
- group: docs
  title: Welcome to the nOps Docs | nOps docs
  type: Documentation
  url: https://help.nops.io/docs/introduction/platform-introduction
- group: docs
  title: nOps Customer Service SLAs | nOps docs
  type: Documentation
  url: https://help.nops.io/docs/support/customer-service-sla
- group: operate
  title: Open a support case with nOps | nOps docs
  type: Support
  url: https://help.nops.io/docs/support/open-support-case
- group: build
  title: Integrations Overview | nOps docs
  type: Integrations
  url: https://help.nops.io/docs/agents-integrations/integrations
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/nops-io/clara-mcp
created: '2026-01-02'
description: nOps is an AI-powered cloud cost visibility and optimization platform that helps organizations reduce their AWS spending by 50% or more through autonomous management and automation. The platform provides 100% visibility into cloud costs across AWS, GCP, Azure, Kubernetes, GenAI, and SaaS applications, enabling teams to allocate and track spending by customer, product, cost center, or any other dimension even without complete tagging.
examples:
- key_count: 3
  name: nOps Nops Map Migration Product Example
  slug: nops-nops-map-migration-product-example
- key_count: 5
  name: nOps Nops Map Migration Project Example
  slug: nops-nops-map-migration-project-example
- key_count: 4
  name: nOps Nops Map Migration Resource Example
  slug: nops-nops-map-migration-resource-example
- key_count: 4
  name: nOps Nops Scheduler Create Request Example
  slug: nops-nops-scheduler-create-request-example
- key_count: 5
  name: nOps Nops Scheduler Example
  slug: nops-nops-scheduler-example
features:
- description: AI-powered autonomous management that identifies and implements cost savings without manual intervention.
  name: Autonomous Cost Optimization
- description: Complete visibility into cloud costs across AWS, GCP, Azure, Kubernetes, GenAI, and SaaS applications.
  name: 100% Cost Visibility
- description: Automated scheduling of non-production workloads to eliminate idle resource costs.
  name: Essentials Scheduler
- description: AWS Migration Acceleration Program tracking for migration projects, products, and resources.
  name: MAP Migration Support
- description: Intelligent spot instance management for maximizing cost savings on compute workloads.
  name: Spot Instance Optimization
finops:
- has_sources: false
  method: generated
  name: nOps Finops
  primary_unit: request
  service_category: API
  slug: nops-finops
  template: true
image: /assets/icons/nops.png
integrations:
- description: Deep integration with AWS billing, CUR, CloudTrail, CloudWatch, and resource management services.
  name: AWS Services
- description: Container cost visibility and optimization for EKS and self-managed Kubernetes clusters.
  name: Kubernetes
- description: Notification integrations for cost alerts, optimization recommendations, and scheduler events.
  name: Slack and Teams
json_schemas:
- name: nOps MAP Migration Product
  property_count: 3
  slug: map-migration-product
- name: nOps MAP Migration Project
  property_count: 5
  slug: map-migration-project
- name: nOps MAP Migration Resource
  property_count: 4
  slug: map-migration-resource
- name: MapMigrationProduct
  property_count: 3
  slug: nops-nops-map-migration-product
- name: MapMigrationProject
  property_count: 5
  slug: nops-nops-map-migration-project
- name: MapMigrationResource
  property_count: 4
  slug: nops-nops-map-migration-resource
- name: SchedulerCreateRequest
  property_count: 4
  slug: nops-nops-scheduler-create-request
- name: Scheduler
  property_count: 5
  slug: nops-nops-scheduler
- name: nOps Scheduler
  property_count: 7
  slug: scheduler
json_structures:
- name: nOps Nops Map Migration Product Structure
  property_count: 3
  slug: nops-nops-map-migration-product-structure
- name: nOps Nops Map Migration Project Structure
  property_count: 5
  slug: nops-nops-map-migration-project-structure
- name: nOps Nops Map Migration Resource Structure
  property_count: 4
  slug: nops-nops-map-migration-resource-structure
- name: nOps Nops Scheduler Create Request Structure
  property_count: 4
  slug: nops-nops-scheduler-create-request-structure
- name: nOps Nops Scheduler Structure
  property_count: 5
  slug: nops-nops-scheduler-structure
jsonld:
- class_count: 0
  name: Nops Context
  property_count: 4
  slug: nops-context
- class_count: 0
  name: Nops Nops Context
  property_count: 0
  slug: nops-nops-context
layout: provider
modified: '2026-05-19'
name: nOps
nav: Providers
network: true
overview: 'nOps publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs: Essentials Scheduler API and MAP Migration API. Tagged areas include Costs and FinOps.


  The nOps catalog on APIs.io includes 2 JSON-LD contexts and 2 Spectral governance rulesets.


  nOps'' developer surface includes authentication, engineering blog, documentation, support, and 14 more developer resources.'
plans:
- name: nOps Plans Pricing
  plan_count: 3
  slug: nops-plans-pricing
random_paper: 8
rate_limits:
- limit_count: 5
  name: nOps Rate Limits
  slug: nops-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: nOps — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 4
  slug: nops-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 57
  extends:
  - spectral:oas
  name: nOps API Rules
  rule_count: 16
  severity_counts:
    error: 8
    hint: 0
    info: 0
    warn: 8
  slug: nops-spectral-rules
score:
  band: thin
  composite: 33.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.4
      facet: regulatory
      mean: 15.1
      score: 12.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 34.48
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 33.37
  coverage:
    artifact_dirs: 21
    catalog_earned: 56.5
    catalog_earned_first_party: 0.0
    catalog_gap: 58.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 13.6
    contract_quality: 69.9
    developer_ergonomics: 34.2
    discoverability: 57.1
    operational_transparency: 11.9
  previous_composite: 33.4
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 2
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 12.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/nops/nops-2026-06-20T190405.png
security:
- kind: authentication
  name: nOps Authentication
  slug: nops-authentication
  summary_line: apiKey · 2 schemes
- kind: domain-security
  name: nOps Domain Security
  slug: nops-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: nops
tags:
- Costs
- FinOps
use_cases:
- description: Automate cloud cost allocation, tracking, and optimization across teams and business units.
  name: FinOps Automation
- description: Track MAP migration projects and measure cost savings from AWS migration programs.
  name: Cloud Migration Tracking
- description: Identify and schedule or terminate idle resources to reduce wasted cloud spending.
  name: Idle Resource Elimination
- description: Real-time detection and alerting on unusual cost spikes and billing anomalies.
  name: Cost Anomaly Detection
website: https://www.nops.io/
---
