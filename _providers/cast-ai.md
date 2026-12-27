---
access_model:
  confidence: low
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
  public: false
  source:
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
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
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 38.4
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 18
  human_in_the_loop: 0
  name: CAST AI Agentic Access
  operation_count: 38
  slug: cast-ai-agentic-access
  summary_line: 38 operations · 18 acting
api_count: 1
apis:
- baseURL: https://api.cast.ai
  baseurl_source: declared
  description: Manage LLM provider integrations and AI enabler functionality for intelligent optimization.
  name: CAST AI AI Enabler API
  slug: cast-ai-ai-enabler-api
- baseURL: https://api.cast.ai
  baseurl_source: declared
  description: Manage allocation groups and view efficiency metrics for grouped workloads.
  name: CAST AI Allocation Groups API
  slug: cast-ai-allocation-groups-api
- baseURL: https://api.cast.ai
  baseurl_source: declared
  description: Autoscaler operations including triggering rebalancing plans and managing cluster scaling behavior.
  name: CAST AI Autoscaler API
  slug: cast-ai-autoscaler-api
- baseURL: https://api.cast.ai
  baseurl_source: declared
  description: Manage cluster controller actions including acknowledging completed actions and ingesting logs.
  name: CAST AI Cluster Actions API
  slug: cast-ai-cluster-actions-api
- baseURL: https://api.cast.ai
  baseurl_source: declared
  description: Access cost reporting and efficiency data at the cluster, namespace, and workload levels.
  name: CAST AI Cost Reports API
  slug: cast-ai-cost-reports-api
- baseURL: https://api.cast.ai
  baseurl_source: declared
  description: Manage external Kubernetes clusters connected to CAST AI, including listing nodes, draining nodes, and cluster operations.
  name: CAST AI External Clusters API
  slug: cast-ai-external-clusters-api
- baseURL: https://api.cast.ai
  baseurl_source: declared
  description: Create and manage hibernation schedules for clusters to reduce costs during off-peak hours.
  name: CAST AI Hibernation Schedules API
  slug: cast-ai-hibernation-schedules-api
- baseURL: https://api.cast.ai
  baseurl_source: declared
  description: Access security insights, best practices reports, and container image scanning information.
  name: CAST AI Insights API
  slug: cast-ai-insights-api
- baseURL: https://api.cast.ai
  baseurl_source: declared
  description: Manage inventory resources and blacklists for instance types and regions.
  name: CAST AI Inventory API
  slug: cast-ai-inventory-api
- baseURL: https://api.cast.ai
  baseurl_source: declared
  description: Manage node configurations for clusters, which define how nodes are provisioned and configured.
  name: CAST AI Node Configuration API
  slug: cast-ai-node-configuration-api
- baseURL: https://api.cast.ai
  baseurl_source: declared
  description: Manage node templates that define instance types, constraints, and configuration for autoscaled nodes.
  name: CAST AI Node Templates API
  slug: cast-ai-node-templates-api
- baseURL: https://api.cast.ai
  baseurl_source: declared
  description: Track and manage long-running operations within CAST AI.
  name: CAST AI Operations API
  slug: cast-ai-operations-api
- baseURL: https://api.cast.ai
  baseurl_source: declared
  description: Manage autoscaler policies configuration for clusters, including unscheduled pods, node downscaler, and spot instance policies.
  name: CAST AI Policies API
  slug: cast-ai-policies-api
- baseURL: https://api.cast.ai
  baseurl_source: declared
  description: Access pricing information for cloud provider instances and sync billing data.
  name: CAST AI Pricing API
  slug: cast-ai-pricing-api
- baseURL: https://api.cast.ai
  baseurl_source: declared
  description: Create and manage scheduled rebalancing jobs that periodically optimize cluster node allocation.
  name: CAST AI Scheduled Rebalancing API
  slug: cast-ai-scheduled-rebalancing-api
- baseURL: https://api.cast.ai
  baseurl_source: declared
  description: Manage API key settings and organization-level configuration.
  name: CAST AI Settings API
  slug: cast-ai-settings-api
- baseURL: https://api.cast.ai
  baseurl_source: declared
  description: Manage workload optimization settings, view workload recommendations, and configure workload autoscaling.
  name: CAST AI Workload Optimization API
  slug: cast-ai-workload-optimization-api
artifact_total: 133
collections:
- collection_type: postman
  name: CAST AI Kubernetes Cost Optimization AI Enabler API
  slug: postman-cast-ai-ai-enabler-api
- collection_type: postman
  name: CAST AI Kubernetes Cost Optimization AI Enabler Allocation Groups API
  slug: postman-cast-ai-allocation-groups-api
- collection_type: postman
  name: CAST AI Kubernetes Cost Optimization AI Enabler Autoscaler API
  slug: postman-cast-ai-autoscaler-api
- collection_type: postman
  name: CAST AI Kubernetes Cost Optimization AI Enabler Cluster Actions API
  slug: postman-cast-ai-cluster-actions-api
- collection_type: postman
  name: CAST AI Kubernetes Cost Optimization AI Enabler Cost Reports API
  slug: postman-cast-ai-cost-reports-api
- collection_type: postman
  name: CAST AI Kubernetes Cost Optimization AI Enabler External Clusters API
  slug: postman-cast-ai-external-clusters-api
- collection_type: postman
  name: CAST AI Kubernetes Cost Optimization AI Enabler Hibernation Schedules API
  slug: postman-cast-ai-hibernation-schedules-api
- collection_type: postman
  name: CAST AI Kubernetes Cost Optimization AI Enabler Insights API
  slug: postman-cast-ai-insights-api
- collection_type: postman
  name: CAST AI Kubernetes Cost Optimization AI Enabler Inventory API
  slug: postman-cast-ai-inventory-api
- collection_type: postman
  name: CAST AI Kubernetes Cost Optimization AI Enabler Node Configuration API
  slug: postman-cast-ai-node-configuration-api
- collection_type: postman
  name: CAST AI Kubernetes Cost Optimization AI Enabler Node Templates API
  slug: postman-cast-ai-node-templates-api
- collection_type: postman
  name: CAST AI Kubernetes Cost Optimization AI Enabler Operations API
  slug: postman-cast-ai-operations-api
- collection_type: postman
  name: CAST AI Kubernetes Cost Optimization AI Enabler Policies API
  slug: postman-cast-ai-policies-api
- collection_type: postman
  name: CAST AI Kubernetes Cost Optimization AI Enabler Pricing API
  slug: postman-cast-ai-pricing-api
- collection_type: postman
  name: CAST AI Kubernetes Cost Optimization AI Enabler Scheduled Rebalancing API
  slug: postman-cast-ai-scheduled-rebalancing-api
- collection_type: postman
  name: CAST AI Kubernetes Cost Optimization AI Enabler Settings API
  slug: postman-cast-ai-settings-api
- collection_type: postman
  name: CAST AI Kubernetes Cost Optimization AI Enabler Workload Optimization API
  slug: postman-cast-ai-workload-optimization-api
- collection_type: open
  name: CAST AI Kubernetes Cost Optimization AI Enabler API
  slug: open-cast-ai-ai-enabler-api
- collection_type: open
  name: CAST AI Kubernetes Cost Optimization AI Enabler Allocation Groups API
  slug: open-cast-ai-allocation-groups-api
- collection_type: open
  name: CAST AI Kubernetes Cost Optimization AI Enabler Autoscaler API
  slug: open-cast-ai-autoscaler-api
- collection_type: open
  name: CAST AI Kubernetes Cost Optimization AI Enabler Cluster Actions API
  slug: open-cast-ai-cluster-actions-api
- collection_type: open
  name: CAST AI Kubernetes Cost Optimization AI Enabler Cost Reports API
  slug: open-cast-ai-cost-reports-api
- collection_type: open
  name: CAST AI Kubernetes Cost Optimization AI Enabler External Clusters API
  slug: open-cast-ai-external-clusters-api
- collection_type: open
  name: CAST AI Kubernetes Cost Optimization AI Enabler Hibernation Schedules API
  slug: open-cast-ai-hibernation-schedules-api
- collection_type: open
  name: CAST AI Kubernetes Cost Optimization AI Enabler Insights API
  slug: open-cast-ai-insights-api
- collection_type: open
  name: CAST AI Kubernetes Cost Optimization AI Enabler Inventory API
  slug: open-cast-ai-inventory-api
- collection_type: open
  name: CAST AI Kubernetes Cost Optimization API
  slug: open-cast-ai-kubernetes-cost-optimization
- collection_type: open
  name: CAST AI Kubernetes Cost Optimization AI Enabler Node Configuration API
  slug: open-cast-ai-node-configuration-api
- collection_type: open
  name: CAST AI Kubernetes Cost Optimization AI Enabler Node Templates API
  slug: open-cast-ai-node-templates-api
- collection_type: open
  name: CAST AI Kubernetes Cost Optimization AI Enabler Operations API
  slug: open-cast-ai-operations-api
- collection_type: open
  name: CAST AI Kubernetes Cost Optimization AI Enabler Policies API
  slug: open-cast-ai-policies-api
- collection_type: open
  name: CAST AI Kubernetes Cost Optimization AI Enabler Pricing API
  slug: open-cast-ai-pricing-api
- collection_type: open
  name: CAST AI Kubernetes Cost Optimization AI Enabler Scheduled Rebalancing API
  slug: open-cast-ai-scheduled-rebalancing-api
- collection_type: open
  name: CAST AI Kubernetes Cost Optimization AI Enabler Settings API
  slug: open-cast-ai-settings-api
- collection_type: open
  name: CAST AI Kubernetes Cost Optimization AI Enabler Workload Optimization API
  slug: open-cast-ai-workload-optimization-api
common:
- group: design
  href: https://artifacts.apis.io/cast-ai/rules/cast-ai-rules.yml
  title: ''
  type: Spectral
  url: rules/cast-ai-rules.yml
- group: design
  href: https://artifacts.apis.io/cast-ai/rules/cast-ai-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/cast-ai-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/cast-ai/vocabulary/cast-ai-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/cast-ai-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/cast-ai/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/cast-ai/data-model/cast-ai-data-model.yml
  title: ''
  type: DataModel
  url: data-model/cast-ai-data-model.yml
- group: operate
  href: https://artifacts.apis.io/cast-ai/changelog/cast-ai-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/cast-ai-changelog.yml
- group: auth
  title: ''
  type: Compliance
  url: https://trust.cast.ai/
- group: design
  href: https://artifacts.apis.io/cast-ai/errors/cast-ai-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/cast-ai-problem-types.yml
- group: design
  href: https://artifacts.apis.io/cast-ai/conformance/cast-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/cast-ai-conformance.yml
- group: agent
  href: https://artifacts.apis.io/cast-ai/llms/cast-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/cast-ai-llms.txt
- group: agent
  href: https://artifacts.apis.io/cast-ai/mcp/cast-ai-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/cast-ai-mcp.yml
- group: agent
  href: https://artifacts.apis.io/cast-ai/well-known/cast-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/cast-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/cast-ai/hosts/cast-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/cast-ai-hosts.yml
- group: build
  href: https://artifacts.apis.io/cast-ai/integrations/cast-ai-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/cast-ai-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/cast-ai/vendors/cast-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/cast-ai-vendors.yml
- group: build
  href: https://artifacts.apis.io/cast-ai/packages/cast-ai-packages.yml
  title: ''
  type: SDKs
  url: packages/cast-ai-packages.yml
- group: build
  href: https://artifacts.apis.io/cast-ai/packages/cast-ai-packages.yml
  title: ''
  type: Packages
  url: packages/cast-ai-packages.yml
- group: company
  title: ''
  type: Newsroom
  url: https://cast.ai/newsroom/
- group: auth
  href: https://artifacts.apis.io/cast-ai/security/cast-ai-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/cast-ai-trust-center.yml
- group: commercial
  href: https://artifacts.apis.io/cast-ai/plans/cast-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/cast-ai-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/cast-ai/rate-limits/cast-ai-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/cast-ai-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/cast-ai/finops/cast-ai-finops.yml
  title: ''
  type: FinOps
  url: finops/cast-ai-finops.yml
- group: other
  href: https://artifacts.apis.io/cast-ai/capabilities/cast-ai-capability-edges.yml
  title: CAST AI Business Capability Map
  type: CapabilityMap
  url: capabilities/cast-ai-capability-edges.yml
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/cast-ai/overview
- group: agent
  href: https://artifacts.apis.io/cast-ai/agentic-access/cast-ai-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/cast-ai-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/cast-ai/security/cast-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/cast-ai-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/cast-ai/authentication/cast-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/cast-ai-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://cast.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.cast.ai/docs/
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.cast.ai/docs/getting-started
- group: auth
  title: ''
  type: Authentication
  url: https://docs.cast.ai/docs/authentication
- group: operate
  title: ''
  type: ChangeLog
  url: https://docs.cast.ai/changelog
- group: commercial
  title: ''
  type: Pricing
  url: https://cast.ai/pricing/
- group: company
  title: ''
  type: Blog
  url: https://cast.ai/blog/
- group: other
  title: ''
  type: CaseStudies
  url: https://cast.ai/case-studies/
- group: other
  title: ''
  type: Customers
  url: https://cast.ai/case-studies/
- group: company
  title: ''
  type: Partners
  url: https://cast.ai/partners/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.cast.ai/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://cast.ai/terms-of-service/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://cast.ai/privacy-policy/
- group: build
  title: ''
  type: GitHub
  url: https://github.com/castai/
- group: operate
  title: ''
  type: Slack
  url: https://castai-community.slack.com/
- group: other
  title: ''
  type: X
  url: https://x.com/cast_ai/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/cast-ai/
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/@CASTAI
- group: build
  title: ''
  type: Integrations
  url: https://cast.ai/integrations/
- group: agent
  title: ''
  type: LlmsText
  url: https://docs.cast.ai/llms.txt
- group: commercial
  href: https://artifacts.apis.io/cast-ai/terms/cast-ai-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/cast-ai-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/cast-ai/privacy/cast-ai-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/cast-ai-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/cast-ai/eligibility/cast-ai-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/cast-ai-eligibility.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/castai/k8s-ai-workshop
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/castai/kimchi-workshop
created: '2024-07-02'
description: CAST AI is an Application Performance Automation (APA) platform for Kubernetes that automates cost optimization, autoscaling, workload rightsizing, GPU/LLM workload placement, spot instance selection, and security posture analysis. The platform works across AWS, GCP, Azure, Oracle Cloud, IBM Cloud, AliCloud and on-premises distributions (EKS, GKE, AKS, OpenShift, Rancher, kOps). Everything available in the console UI is also accessible via the REST API at api.cast.ai.
features:
- name: Kubernetes Automation
- name: Cluster Autoscaling
- name: Karpenter Integration
- name: Workload Rightsizing
- name: Bin Packing
- name: Spot Instance Automation
- name: Spot Interruption Prediction
- name: GPU Optimization
- name: LLM Optimization
- name: Database Optimization
- name: Cost Monitoring
- name: Cost Reporting
- name: Savings Analysis
- name: Security Insights
- name: Posture Management
- name: Hibernation Scheduling
- name: Node Templates
- name: Rebalancing
- name: Self-Healing
- name: Policy Enforcement
- name: Drift Remediation
- name: Container Insights
- name: SLO Monitoring
- name: Performance Observability
- name: Multi-Cloud
- name: Air-Gapped Support
finops:
- has_sources: true
  method: derived
  name: CAST AI Finops
  primary_unit: ''
  service_category: ''
  slug: cast-ai-finops
  template: true
image: https://kinlane-productions2.s3.amazonaws.com/apis-json-icons/swagger-ui-n0PWZL5D.png
integrations:
- name: AWS
- name: Google Cloud
- name: Azure
- name: Oracle Cloud
- name: IBM Cloud
- name: AliCloud
- name: EKS
- name: GKE
- name: AKS
- name: OpenShift
- name: Rancher
- name: kOps
- name: Karpenter
- name: Terraform
- name: Prometheus
- name: Grafana
- name: Datadog
- name: OpenTelemetry
- name: Jira
- name: Slack
- name: PagerDuty
- name: ServiceNow
- name: PostgreSQL
- name: MySQL
json_schemas:
- name: CAST AI Cluster
  property_count: 10
  slug: cluster
- name: CAST AI Cost Report
  property_count: 6
  slug: cost-report
- name: CAST AI Node Template
  property_count: 6
  slug: node-template
- name: CAST AI Node
  property_count: 6
  slug: node
- name: CAST AI Rebalancing Schedule
  property_count: 5
  slug: rebalancing-schedule
- name: CAST AI Workload
  property_count: 6
  slug: workload
jsonld:
- class_count: 0
  name: Cast Ai Context
  property_count: 6
  slug: cast-ai-context
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.cast.ai over HTTP.
  name: CAST AI MCP Server
  slug: cast-ai
modified: '2026-05-19'
name: CAST AI
nav: Providers
network: true
overview: 'CAST AI publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 17 APIs, including AI Enabler API, Allocation Groups API, Autoscaler API, and 14 more. Tagged areas include Auto-Scaling, Cloud Infrastructure, Cost Optimization, DevOps, and FinOps.


  The CAST AI catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  CAST AI''s developer surface includes changelog, authentication, documentation, getting-started guide, pricing, engineering blog, GitHub presence, and 45 more developer resources.'
plans:
- name: CAST AI Plans Pricing
  plan_count: 0
  slug: cast-ai-plans-pricing
random_paper: 34
rate_limits:
- limit_count: 5
  name: CAST AI Rate Limits
  slug: cast-ai-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: CAST AI — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: cast-ai-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 103
  extends:
  - spectral:oas
  name: CAST AI API Rules
  rule_count: 62
  severity_counts:
    error: 58
    hint: 0
    info: 1
    warn: 3
  slug: cast-ai-rules
score:
  band: strong
  composite: 55.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.39
      facet: regulatory
      mean: 15.1
      score: 24.4
      weight: 0.15
    - against: peer mean
      contribution: 1.51
      facet: upsert
      mean: 7.06
      score: 22.2
      weight: 0.1
    base: 52.05
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 54.96
  coverage:
    artifact_dirs: 42
    catalog_earned: 59.8
    catalog_earned_first_party: 0.0
    catalog_gap: 55.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 48.9
    contract_governance: 22.0
    contract_quality: 68.5
    developer_ergonomics: 44.8
    discoverability: 76.7
    operational_transparency: 45.2
  previous_composite: 55.0
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 17
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 24.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 22.2
screenshot: https://apis.io/screenshots/cast-ai/cast-ai-2026-06-20T174036.png
security:
- kind: authentication
  name: CAST AI Authentication
  slug: cast-ai-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: CAST AI Domain Security
  slug: cast-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: trust-center
  name: CAST AI Trust Center
  slug: cast-ai-trust-center
  summary_line: SOC 2, ISO 27001, PCI DSS
skill_count: 4
skills:
- name: cast-ai-drain-and-delete-node
  slug: cast-ai-drain-and-delete-node
  url: https://artifacts.apis.io/cast-ai/skills/cast-ai-drain-and-delete-node.md
- name: cast-ai-node-configuration-management
  slug: cast-ai-node-configuration-management
  url: https://artifacts.apis.io/cast-ai/skills/cast-ai-node-configuration-management.md
- name: cast-ai-node-templates-crud
  slug: cast-ai-node-templates-crud
  url: https://artifacts.apis.io/cast-ai/skills/cast-ai-node-templates-crud.md
- name: cast-ai-scheduled-rebalancing
  slug: cast-ai-scheduled-rebalancing
  url: https://artifacts.apis.io/cast-ai/skills/cast-ai-scheduled-rebalancing.md
slug: cast-ai
tags:
- Auto-Scaling
- Cloud Infrastructure
- Cost Optimization
- DevOps
- FinOps
- Kubernetes
- Observability
use_cases:
- name: Kubernetes Cost Reduction
- name: Cluster Right-Sizing
- name: Automated Spot Instance Adoption
- name: GPU Workload Placement
- name: LLM Inference Cost Optimization
- name: FinOps Reporting
- name: Security Posture Assessment
- name: Reserved Instance Planning
- name: Multi-Cluster Management
- name: Hibernation of Non-Production Clusters
website: https://cast.ai/
---
