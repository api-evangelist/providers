---
access_model:
  confidence: low
  gated: none
  gated_source:
  - onboarding
  label: Self-serve signup
  onboarding: self-serve
  pricing: unknown
  public: false
  source:
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: quarter
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: verified
    idempotency: derived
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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 25.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 10
  human_in_the_loop: 0
  name: Armory Agentic Access
  operation_count: 56
  slug: armory-agentic-access
  summary_line: 56 operations · 10 acting
api_count: 6
apis:
- description: 'Armory Continuous Deployment ships the Spinnaker Gate API as its programmatic interface. Armory documents how to expose it for automation clients on a second Gate port (8085) secured with x509 client '
  name: Armory Continuous Deployment API (Spinnaker Gate)
  slug: armory-cd-gate-api
- baseURL: https://localhost:7002/
  baseurl_source: spec
  description: The agent-accounts-controller API from Armory — 2 operation(s) for agent-accounts-controller.
  name: Armory Agent Accounts Controller API
  slug: armory-agent-accounts-controller-api
- baseURL: https://localhost:7002/
  baseurl_source: spec
  description: The applications-controller API from Armory — 2 operation(s) for applications-controller.
  name: Armory Applications Controller API
  slug: armory-applications-controller-api
- baseURL: https://localhost:7002/
  baseurl_source: spec
  description: The artifact-controller API from Armory — 1 operation(s) for artifact-controller.
  name: Armory Artifact Controller API
  slug: armory-artifact-controller-api
- baseURL: https://localhost:7002/
  baseurl_source: spec
  description: The cache-controller API from Armory — 2 operation(s) for cache-controller.
  name: Armory Cache Controller API
  slug: armory-cache-controller-api
- baseURL: https://localhost:7002/
  baseurl_source: spec
  description: The cluster-controller API from Armory — 8 operation(s) for cluster-controller.
  name: Armory Cluster Controller API
  slug: armory-cluster-controller-api
- baseURL: https://localhost:7002/
  baseurl_source: spec
  description: The credentials-controller API from Armory — 4 operation(s) for credentials-controller.
  name: Armory Credentials Controller API
  slug: armory-credentials-controller-api
- baseURL: https://localhost:7002/
  baseurl_source: spec
  description: The elastic-ip-controller API from Armory — 1 operation(s) for elastic-ip-controller.
  name: Armory Elastic Ip Controller API
  slug: armory-elastic-ip-controller-api
- baseURL: https://localhost:7002/
  baseurl_source: spec
  description: The function-controller API from Armory — 1 operation(s) for function-controller.
  name: Armory Function Controller API
  slug: armory-function-controller-api
- baseURL: https://localhost:7002/
  baseurl_source: spec
  description: The instance-controller API from Armory — 2 operation(s) for instance-controller.
  name: Armory Instance Controller API
  slug: armory-instance-controller-api
- baseURL: https://localhost:7002/
  baseurl_source: spec
  description: The instance-type-controller API from Armory — 1 operation(s) for instance-type-controller.
  name: Armory Instance Type Controller API
  slug: armory-instance-type-controller-api
- baseURL: https://localhost:7002/
  baseurl_source: spec
  description: The job-controller API from Armory — 2 operation(s) for job-controller.
  name: Armory Job Controller API
  slug: armory-job-controller-api
- baseURL: https://localhost:7002/
  baseurl_source: spec
  description: The load-balancer-controller API from Armory — 1 operation(s) for load-balancer-controller.
  name: Armory Load Balancer Controller API
  slug: armory-load-balancer-controller-api
- baseURL: https://localhost:7002/
  baseurl_source: spec
  description: The network-controller API from Armory — 2 operation(s) for network-controller.
  name: Armory Network Controller API
  slug: armory-network-controller-api
- baseURL: https://localhost:7002/
  baseurl_source: spec
  description: The operations-controller API from Armory — 7 operation(s) for operations-controller.
  name: Armory Operations Controller API
  slug: armory-operations-controller-api
- baseURL: https://localhost:7002/
  baseurl_source: spec
  description: The raw-resource-controller API from Armory — 1 operation(s) for raw-resource-controller.
  name: Armory Raw Resource Controller API
  slug: armory-raw-resource-controller-api
- baseURL: https://localhost:7002/
  baseurl_source: spec
  description: The reservation-report-controller API from Armory — 2 operation(s) for reservation-report-controller.
  name: Armory Reservation Report Controller API
  slug: armory-reservation-report-controller-api
- baseURL: https://localhost:7002/
  baseurl_source: spec
  description: The search-controller API from Armory — 1 operation(s) for search-controller.
  name: Armory Search Controller API
  slug: armory-search-controller-api
- baseURL: https://localhost:7002/
  baseurl_source: spec
  description: The security-group-controller API from Armory — 5 operation(s) for security-group-controller.
  name: Armory Security Group Controller API
  slug: armory-security-group-controller-api
- baseURL: https://localhost:7002/
  baseurl_source: spec
  description: The server-group-controller API from Armory — 2 operation(s) for server-group-controller.
  name: Armory Server Group Controller API
  slug: armory-server-group-controller-api
- baseURL: https://localhost:7002/
  baseurl_source: spec
  description: The server-group-manager-controller API from Armory — 1 operation(s) for server-group-manager-controller.
  name: Armory Server Group Manager Controller API
  slug: armory-server-group-manager-controller-api
- baseURL: https://localhost:7002/
  baseurl_source: spec
  description: The subnet-controller API from Armory — 2 operation(s) for subnet-controller.
  name: Armory Subnet Controller API
  slug: armory-subnet-controller-api
- baseURL: https://localhost:7002/
  baseurl_source: spec
  description: The vpc-controller API from Armory — 1 operation(s) for vpc-controller.
  name: Armory Vpc Controller API
  slug: armory-vpc-controller-api
artifact_total: 53
asyncapis:
- description: ''
  name: Armory Webhooks
  slug: armory-webhooks
collections:
- collection_type: open
  name: Armory Scale Agent Dynamic Accounts Agent Accounts Controller API
  slug: open-armory-agent-accounts-controller-api
- collection_type: open
  name: Armory Scale Agent Applications & Clusters Applications Controller API
  slug: open-armory-applications-controller-api
- collection_type: open
  name: Armory Scale Agent Credentials Artifact Controller API
  slug: open-armory-artifact-controller-api
- collection_type: open
  name: Armory Scale Agent Operations & Tasks Cache Controller API
  slug: open-armory-cache-controller-api
- collection_type: open
  name: Armory Scale Agent Applications & Clusters Cluster Controller API
  slug: open-armory-cluster-controller-api
- collection_type: open
  name: Armory Scale Agent Credentials Credentials Controller API
  slug: open-armory-credentials-controller-api
- collection_type: open
  name: Armory Scale Agent Infrastructure Elastic Ip Controller API
  slug: open-armory-elastic-ip-controller-api
- collection_type: open
  name: Armory Scale Agent Applications & Clusters Function Controller API
  slug: open-armory-function-controller-api
- collection_type: open
  name: Armory Scale Agent Applications & Clusters Instance Controller API
  slug: open-armory-instance-controller-api
- collection_type: open
  name: Armory Scale Agent Infrastructure Instance Type Controller API
  slug: open-armory-instance-type-controller-api
- collection_type: open
  name: Armory Scale Agent Applications & Clusters Job Controller API
  slug: open-armory-job-controller-api
- collection_type: open
  name: Armory Scale Agent Applications & Clusters Load Balancer Controller API
  slug: open-armory-load-balancer-controller-api
- collection_type: open
  name: Armory Scale Agent Infrastructure Network Controller API
  slug: open-armory-network-controller-api
- collection_type: open
  name: Armory Scale Agent Operations & Tasks Operations Controller API
  slug: open-armory-operations-controller-api
- collection_type: open
  name: Armory Scale Agent Applications & Clusters Raw Resource Controller API
  slug: open-armory-raw-resource-controller-api
- collection_type: open
  name: Armory Scale Agent Infrastructure Reservation Report Controller API
  slug: open-armory-reservation-report-controller-api
- collection_type: open
  name: Armory Scale Agent Infrastructure Search Controller API
  slug: open-armory-search-controller-api
- collection_type: open
  name: Armory Scale Agent Infrastructure Security Group Controller API
  slug: open-armory-security-group-controller-api
- collection_type: open
  name: Armory Scale Agent Applications & Clusters Server Group Controller API
  slug: open-armory-server-group-controller-api
- collection_type: open
  name: Armory Scale Agent Applications & Clusters Server Group Manager Controller API
  slug: open-armory-server-group-manager-controller-api
- collection_type: open
  name: Armory Scale Agent Infrastructure Subnet Controller API
  slug: open-armory-subnet-controller-api
- collection_type: open
  name: Armory Scale Agent Infrastructure Vpc Controller API
  slug: open-armory-vpc-controller-api
common:
- group: operate
  title: ''
  type: IssueTracker
  url: https://github.com/armory/docs/issues
- group: docs
  title: ''
  type: ContributionGuide
  url: https://github.com/armory/docs/blob/master/CONTRIBUTING.md
- group: commercial
  title: Apache-2.0
  type: License
  url: https://github.com/armory/docs/blob/master/LICENSE
- group: company
  title: ''
  type: Website
  url: https://docs.armory.io/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.armory.io/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.armory.io/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.armory.io/plugins/scale-agent/reference/
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.armory.io/plugins/scale-agent/install/quickstart/
- group: operate
  title: ''
  type: Support
  url: https://support.armory.io/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/armory
- group: operate
  href: https://artifacts.apis.io/armory/changelog/armory-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/armory-changelog.yml
- group: operate
  title: ''
  type: ReleaseNotes
  url: https://docs.armory.io/continuous-deployment/release-notes/
- group: agent
  href: https://artifacts.apis.io/armory/agentic-access/armory-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/armory-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/armory/authentication/armory-authentication.yml
  title: ''
  type: Authentication
  url: authentication/armory-authentication.yml
- group: design
  href: https://artifacts.apis.io/armory/conventions/armory-conventions.yml
  title: ''
  type: Conventions
  url: conventions/armory-conventions.yml
- group: design
  href: https://artifacts.apis.io/armory/conventions/armory-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/armory-conventions.yml
- group: design
  href: https://artifacts.apis.io/armory/errors/armory-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/armory-problem-types.yml
- group: design
  href: https://artifacts.apis.io/armory/data-model/armory-data-model.yml
  title: ''
  type: DataModel
  url: data-model/armory-data-model.yml
- group: design
  href: https://artifacts.apis.io/armory/lifecycle/armory-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/armory-lifecycle.yml
- group: operate
  title: ''
  type: Deprecation
  url: https://docs.armory.io/continuous-deployment/feature-status/deprecations/
- group: other
  href: https://artifacts.apis.io/armory/overlays/armory-scale-agent-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/armory-scale-agent-overlay.yaml
- group: design
  href: https://artifacts.apis.io/armory/conformance/armory-conformance.yml
  title: ''
  type: Conformance
  url: conformance/armory-conformance.yml
- group: build
  href: https://artifacts.apis.io/armory/packages/armory-packages.yml
  title: ''
  type: Packages
  url: packages/armory-packages.yml
- group: build
  href: https://artifacts.apis.io/armory/packages/armory-packages.yml
  title: ''
  type: SDKs
  url: packages/armory-packages.yml
- group: build
  href: https://artifacts.apis.io/armory/cli/armory-cli.yml
  title: ''
  type: CLI
  url: cli/armory-cli.yml
- group: design
  href: https://artifacts.apis.io/armory/asyncapi/armory-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/armory-webhooks.yml
- group: agent
  href: https://artifacts.apis.io/armory/mcp/armory-mcp.yml
  title: ''
  type: MCPCandidate
  url: mcp/armory-mcp.yml
- group: build
  href: https://artifacts.apis.io/armory/mcp/armory-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/armory-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/armory/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/armory/llms/armory-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/armory-llms.txt
- group: agent
  href: https://artifacts.apis.io/armory/well-known/armory-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/armory-well-known.yml
- group: auth
  href: https://artifacts.apis.io/armory/security/armory-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/armory-domain-security.yml
- group: build
  title: ''
  type: SourceCode
  url: https://github.com/armory
- group: other
  title: ''
  type: DockerHub
  url: https://hub.docker.com/u/armory
- group: operate
  title: ''
  type: Community
  url: https://join.slack.com/t/spinnakerteam/shared_invite/zt-7juwxmx0-nQ4Ud4pJcbuPykX3SXwQrg
- group: company
  title: ''
  type: Twitter
  url: https://twitter.com/cloudarmory
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/channel/UC9ESNuSCMXLsdRdBDhjSzcA/
- group: other
  title: ''
  type: SecondaryMarket
  url: https://forgeglobal.com/armory_stock/
- group: operate
  href: https://artifacts.apis.io/armory/deprecation/armory-deprecation-policy.yml
  title: ''
  type: DeprecationSchedule
  url: deprecation/armory-deprecation-policy.yml
created: '2026-08-06'
description: Armory, Inc. is a San Mateo, California software company founded in 2016 that built and sold an enterprise distribution of the open source Spinnaker continuous delivery platform. Its product line covered Armory Continuous Deployment (self-hosted and Armory-managed Spinnaker), Armory Continuous Deployment-as-a-Service, and a set of proprietary Spinnaker plugins - the Armory Scale Agent for Spinnaker and Kubernetes, Pipelines-as-Code (Dinghy), an OPA-backed Policy Engine, Terraform Integration, GitHub Integration and AWS Event Cache. Armory raised more than $82M including a $40M Series C, and its assets were acquired by Harness in January 2024. www.armory.io now redirects to harness.io, but docs.armory.io remains live and still publishes the full product documentation plus a real Swagger 2.0 API reference for the Armory Scale Agent Clouddriver surface.
image: https://docs.armory.io/favicons/android-192x192.png
layout: provider
modified: '2026-08-06'
name: Armory
nav: Providers
network: true
overview: 'Armory publishes 6 API contracts, indexed on the [APIs.io](https://apis.io/) network as 23 APIs, including Agent Accounts Controller API, Applications Controller API, Artifact Controller API, and 20 more. Tagged areas include Continuous Delivery, Spinnaker, Kubernetes, DevOps, and Deployment Automation.


  The Armory catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Armory''s developer surface includes documentation, API reference, getting-started guide, support, changelog, release notes, authentication, and 32 more developer resources.'
random_paper: 26
rules:
- authorship: generated
  effective_rule_count: 92
  extends:
  - spectral:oas
  name: Armory API Rules
  rule_count: 51
  severity_counts:
    error: 44
    hint: 0
    info: 3
    warn: 4
  slug: armory-rules
score:
  band: thin
  composite: 36.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.24
      facet: regulatory
      mean: 15.1
      score: 13.5
      weight: 0.15
    - against: base
      contribution: -1.38
      facet: open_source
      score: 25.0
      weight: 0.1
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 38.84
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 36.51
  coverage:
    artifact_dirs: 27
    catalog_earned: 39.5
    catalog_earned_first_party: 0.0
    catalog_gap: 75.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 18.2
    contract_quality: 48.3
    developer_ergonomics: 66.9
    discoverability: 62.5
    operational_transparency: 38.1
  open_source:
    applies: true
    score: 25.0
  previous_composite: 36.5
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 100.0
      total: 22
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 13.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/armory/armory-2026-08-07T161731.png
security:
- kind: authentication
  name: Armory Authentication
  slug: armory-authentication
  summary_line: mutualTLS/x509/oauth2/saml/ldap/basic · 4 schemes
- kind: domain-security
  name: Armory Domain Security
  slug: armory-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
skill_count: 3
skills:
- name: Inspect what is actually deployed - applications, clusters, server groups, instances
  slug: armory-inspect-deployed-topology
  url: https://artifacts.apis.io/armory/skills/armory-inspect-deployed-topology.md
- name: Manage Kubernetes accounts across Clouddriver and the Armory Scale Agent
  slug: armory-manage-scale-agent-accounts
  url: https://artifacts.apis.io/armory/skills/armory-manage-scale-agent-accounts.md
- name: Submit a cloud operation and poll its task to completion
  slug: armory-submit-operation-and-poll-task
  url: https://artifacts.apis.io/armory/skills/armory-submit-operation-and-poll-task.md
slug: armory
tags:
- Continuous Delivery
- Spinnaker
- Kubernetes
- DevOps
- Deployment Automation
- Multi-Cloud
- Pipelines
- Developer Tools
- Plugins
- Continuous Deployment
website: https://docs.armory.io/
---
