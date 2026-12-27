---
access_model:
  confidence: high
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: verified
    agentic_access: false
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
    operation_distinctiveness: false
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 20.3
  scored_at: '2026-12-26'
api_count: 12
apis:
- baseURL: https://api.cpln.io
  baseurl_source: declared
  conformant_ops: 0
  description: The About API from ControlPlane — 1 operation(s) for about.
  name: ControlPlane About API
  phrasing_intents:
  - id: get_about
    intent: Get the ControlPlane API description
    question: What does the ControlPlane API describe?
  phrasing_ops: 1
  slug: controlplane-about-api
- baseURL: https://api.cpln.io
  baseurl_source: declared
  description: The Artifacts API from ControlPlane — 1 operation(s) for artifacts.
  name: ControlPlane Artifacts API
  phrasing_intents:
  - id: get_artifacts_cpln_build_appspot_com_binaries_cpln_2921851532_6959edea_292185153
    intent: Get a ControlPlane build binary artifact
    question: Where can I download a specific binary artifact from a ControlPlane build?
  phrasing_ops: 1
  slug: controlplane-artifacts-api
- baseURL: https://api.cpln.io
  baseurl_source: declared
  description: The Audit API from ControlPlane — 1 operation(s) for audit.
  name: ControlPlane Audit API
  phrasing_intents:
  - id: post_audit_org
    intent: Audit an organization's resources
    question: Can I audit every resource in an organization?
  phrasing_ops: 1
  slug: controlplane-audit-api
- baseURL: https://api.cpln.io
  baseurl_source: declared
  description: The ControlPlane API API from ControlPlane — 1 operation(s) for controlplane api.
  name: ControlPlane ControlPlane API
  phrasing_intents:
  - id: get
    intent: Get the root of the ControlPlane API
    question: What does the ControlPlane root endpoint return?
  phrasing_ops: 1
  slug: controlplane-controlplane-api-api
- baseURL: https://api.cpln.io
  baseurl_source: declared
  description: The Docker API from ControlPlane — 1 operation(s) for docker.
  name: ControlPlane Docker API
  phrasing_intents:
  - id: get_docker_buildx_releases_download_v0_29_1_buildx_v0_29_1_linux_amd64
    intent: Download the Linux amd64 Buildx binary
    question: Where do I download the amd64 Linux binary for Buildx v0.29.1?
  phrasing_ops: 1
  slug: controlplane-docker-api
- baseURL: https://api.cpln.io
  baseurl_source: declared
  description: The Health API from ControlPlane — 1 operation(s) for health.
  name: ControlPlane Health API
  phrasing_intents:
  - id: get_health
    intent: Check the ControlPlane service health
    question: Is the ControlPlane service up and responding?
  phrasing_ops: 1
  slug: controlplane-health-api
- baseURL: https://api.cpln.io
  baseurl_source: declared
  description: The Helm API from ControlPlane — 1 operation(s) for helm.
  name: ControlPlane Helm API
  phrasing_intents:
  - id: get_helm_helm_main_scripts_get_helm_3
    intent: Get the Helm 3 main scripts
    question: Where are the main Helm 3 installation scripts?
  phrasing_ops: 1
  slug: controlplane-helm-api
- baseURL: https://api.cpln.io
  baseurl_source: declared
  description: The Org API from ControlPlane — 13 operation(s) for org.
  name: ControlPlane Org API
  phrasing_intents:
  - id: post_org_my_org_gvc_my_gvc_volumeset_my_volume_set_command
    intent: Run a command on a GVC volume set
    question: How do I expand or shrink a volume in my volume set?
  - id: get_org_my_org_gvc_my_gvc_workload_deployment
    intent: Get the deployment of a GVC workload
    question: What is the current deployment of my GVC workload?
  - id: get_org_my_org_gvc_my_gvc_workload_my_app_deployment
    intent: Get the deployment of a named workload
    question: What is the deployment of my named workload?
  - id: get_org_my_org_gvc_my_gvc_workload_my_app_deployment_aws_eu_central_1
    intent: Get a workload deployment in a region
    question: What is the deployment of my workload in a specific region?
  - id: post_org_my_org_gvc_my_gvc_workload_workloadid_command
    intent: Run a suspended cron workload on demand
    question: Can I run a cron workload on demand even when it is suspended?
  - id: post_org_my_org_quota_increase_requests
    intent: Request a quota increase
    question: How do I request a higher quota for a resource?
  - id: get_org_my_org_quotas
    intent: List my organization's quotas
    question: What quotas does my organization have?
  - id: get_org_org_agent
    intent: Get an organization's agent
    question: What agent is configured for my organization?
  phrasing_ops: 15
  slug: controlplane-org-api
- baseURL: https://api.cpln.io
  baseurl_source: declared
  description: The Quota Catalog API from ControlPlane — 1 operation(s) for quota catalog.
  name: ControlPlane Quota Catalog API
  phrasing_intents:
  - id: get_quota_catalog
    intent: List the quota catalog
    question: What quotas are available for my ControlPlane account?
  phrasing_ops: 1
  slug: controlplane-quota-catalog-api
- baseURL: https://api.cpln.io
  baseurl_source: declared
  description: The Quota Increase Requests API from ControlPlane — 2 operation(s) for quota increase requests.
  name: ControlPlane Quota Increase Requests API
  phrasing_intents:
  - id: get_quota_increase_requests
    intent: List quota increase requests
    question: Which quota increase requests have I submitted?
  - id: get_quota_increase_requests_a1b2c3d4_e5f6_47a8_9b0c_1d2e3f4a5b6c
    intent: Get a quota increase request
    question: What was the status of a particular quota increase request?
  phrasing_ops: 2
  slug: controlplane-quota-increase-requests-api
- baseURL: https://api.cpln.io
  baseurl_source: declared
  description: The Resources API from ControlPlane — 1 operation(s) for resources.
  name: ControlPlane Resources API
  phrasing_intents:
  - id: get_resources_yaml
    intent: Get the resources YAML
    question: Where is the resources.yaml file?
  phrasing_ops: 1
  slug: controlplane-resources-api
- baseURL: https://api.cpln.io
  baseurl_source: declared
  description: The Signups API from ControlPlane — 1 operation(s) for signups.
  name: ControlPlane Signups API
  phrasing_intents:
  - id: get_signups
    intent: Observe your workload
    question: How do I see the signups on my account?
  - id: post_signups
    intent: Observe your workload
    question: How do I observe my workload with a POST request?
  phrasing_ops: 2
  slug: controlplane-signups-api
artifact_total: 26
common:
- group: commercial
  href: https://artifacts.apis.io/controlplane/plans/controlplane-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/controlplane-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/controlplane/rate-limits/controlplane-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/controlplane-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/controlplane/rules/controlplane-rules.yml
  title: ''
  type: Spectral
  url: rules/controlplane-rules.yml
- group: design
  href: https://artifacts.apis.io/controlplane/json-ld/controlplane-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/controlplane-context.jsonld
- group: design
  href: https://artifacts.apis.io/controlplane/vocabulary/controlplane-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/controlplane-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/controlplane/data-model/controlplane-data-model.yml
  title: ''
  type: DataModel
  url: data-model/controlplane-data-model.yml
- group: operate
  href: https://artifacts.apis.io/controlplane/changelog/controlplane-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/controlplane-changelog.yml
- group: auth
  href: https://artifacts.apis.io/controlplane/authentication/controlplane-authentication.yml
  title: ''
  type: Authentication
  url: authentication/controlplane-authentication.yml
- group: design
  href: https://artifacts.apis.io/controlplane/conformance/controlplane-conformance.yml
  title: ''
  type: Conformance
  url: conformance/controlplane-conformance.yml
- group: agent
  href: https://artifacts.apis.io/controlplane/llms/controlplane-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/controlplane-llms.txt
- group: other
  href: https://artifacts.apis.io/controlplane/a2a/controlplane-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/controlplane-a2a.yml
- group: other
  href: https://artifacts.apis.io/controlplane/hosts/controlplane-hosts.yml
  title: ''
  type: Hosts
  url: hosts/controlplane-hosts.yml
- group: other
  href: https://artifacts.apis.io/controlplane/vendors/controlplane-vendors.yml
  title: ''
  type: Vendors
  url: vendors/controlplane-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://controlplane.com/terms-of-use
- group: auth
  title: ''
  type: Security
  url: https://controlplane.com/benefits/tenfold-enhancement/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://controlplane.com/privacy-policy
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/controlplane-com
- group: operate
  title: ''
  type: ChangeLog
  url: https://docs.controlplane.com/releases
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.controlplane.com\
- group: auth
  href: https://artifacts.apis.io/controlplane/security/controlplane-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/controlplane-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://controlplane.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.controlplane.com/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.controlplane.com/reference/
- group: start
  title: ''
  type: GettingStarted
  url: https://controlplane.com/pricing
- group: company
  title: ''
  type: Blog
  url: https://controlplane.com/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://controlplane.com/pricing
- group: start
  title: ''
  type: SignUp
  url: https://controlplane.com/requestdemo
- group: commercial
  href: https://artifacts.apis.io/controlplane/terms/controlplane-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/controlplane-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/controlplane/privacy/controlplane-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/controlplane-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/controlplane/eligibility/controlplane-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/controlplane-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/controlplane/ai-preferences/controlplane-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/controlplane-ai-preferences.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/controlplane-com/ai-plugin
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://docs.controlplane.com/.well-known/agent-skills/index.json
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://docs.controlplane.com/.well-known/skills/index.json
coverage:
  checked: '2026-10-10'
  detail: No OpenAPI or other machine-readable contract was found despite probing known API hosts and documentation pages.
  evidence:
  - status: error
    url: https://api.controlplane.com/openapi.json
  - status: 200
    url: https://console.cpln.io/openapi/core
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-10-10'
description: ControlPlane provides a virtual cloud platform that unifies compute, networking, identity, and services across multiple clouds, bare metal, and on‑prem environments. It enables teams to build, ship, and scale applications with AI‑native automation, universal cloud identity, and zero‑ops operations, offering high availability and compliance features for enterprise workloads.
finops:
- has_sources: true
  method: derived
  name: ControlPlane Finops
  primary_unit: gpu-hour
  service_category: ''
  slug: controlplane-finops
  template: false
image: https://controlplane.com/opengraph-image?9bc49be7543d6542
json_schemas:
- name: GetQuotaCatalogResponse
  property_count: 10
  slug: controlplane-get-quota-catalog-response
- name: PatchOrgOrgAgentNameResponse
  property_count: 10
  slug: controlplane-patch-org-org-agent-name-response
- name: PostAuditOrgRequest
  property_count: 1
  slug: controlplane-post-audit-org-request
- name: PostOrgMyOrgGvcMyGvcVolumesetMyVolumeSetCommandRequest
  property_count: 8
  slug: controlplane-post-org-my-org-gvc-my-gvc-volumeset-my-volume-set-command-request
- name: PostOrgMyOrgGvcMyGvcWorkloadWorkloadidCommandRequest
  property_count: 14
  slug: controlplane-post-org-my-org-gvc-my-gvc-workload-workloadid-command-request
- name: PostOrgMyOrgQuotaIncreaseRequestsResponse
  property_count: 10
  slug: controlplane-post-org-my-org-quota-increase-requests-response
- name: PostOrgOrgAgentResponse
  property_count: 10
  slug: controlplane-post-org-org-agent-response
jsonld:
- class_count: 15
  name: Controlplane Context
  property_count: 36
  slug: controlplane-context
layout: provider
modified: '2026-10-10'
name: ControlPlane
nav: Providers
network: true
overview: 'ControlPlane is listed with 12 APIs on the [APIs.io](https://apis.io/) network, including About API, Artifacts API, Audit API, and 9 more. Tagged areas include Company, Cloud, Virtualization, Artificial Intelligence, and DevOps.


  The ControlPlane catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  ControlPlane''s developer surface includes changelog, authentication, documentation, API reference, getting-started guide, engineering blog, pricing, and 27 more developer resources.'
plans:
- name: ControlPlane Plans Pricing
  plan_count: 24
  slug: controlplane-plans-pricing
random_paper: 17
rate_limits:
- limit_count: 1
  name: ControlPlane Rate Limits
  slug: controlplane-rate-limits
rules:
- authorship: generated
  effective_rule_count: 52
  extends:
  - spectral:oas
  name: ControlPlane API Rules
  rule_count: 11
  severity_counts:
    error: 9
    hint: 0
    info: 1
    warn: 1
  slug: controlplane-rules
score:
  band: developing
  composite: 53.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.28
      facet: regulatory
      mean: 15.1
      score: 23.6
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 52.39
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 52.95
  coverage:
    artifact_dirs: 34
    catalog_earned: 88.8
    catalog_earned_first_party: 20.0
    catalog_gap: 26.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 80.9
    contract_governance: 35.6
    contract_quality: 29.3
    developer_ergonomics: 52.8
    discoverability: 78.6
    operational_transparency: 47.6
  previous_composite: 53.0
  provenance:
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 13
      marker_coverage: 100.0
      total: 13
    mcp: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    - jurisdiction: US
      standard: hipaa
    jurisdictions_satisfied: 2
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 23.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/controlplane/controlplane-2026-11-03T125225.png
security:
- kind: authentication
  name: ControlPlane Authentication
  slug: controlplane-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: ControlPlane Domain Security
  slug: controlplane-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: controlplane
tags:
- Company
- Cloud
- Virtualization
- Artificial Intelligence
- DevOps
website: https://controlplane.com/
---
