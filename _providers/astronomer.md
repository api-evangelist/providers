---
access_model:
  confidence: medium
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: verified
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: half
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: verified
    ratelimit_headers_declared: partial
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 31.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 1
  human_in_the_loop: 0
  name: Astronomer Agentic Access
  operation_count: 2
  slug: astronomer-agentic-access
  summary_line: 2 operations · 1 acting
api_count: 1
apis:
- baseURL: https://api.astronomer.io/v1
  baseurl_source: declared
  description: The Mux Create Upload API from Astronomer — 1 operation(s) for mux create upload.
  name: Astronomer Mux Create Upload API
  phrasing_intents:
  - id: createMuxUpload
    intent: Create a Mux direct-upload URL
    question: How do I get a direct upload URL for a Mux video?
  phrasing_ops: 1
  slug: astronomer-mux-create-upload-api
- baseURL: https://api.astronomer.io/v1
  baseurl_source: declared
  description: The Mux Get Playback Id API from Astronomer — 1 operation(s) for mux get playback id.
  name: Astronomer Mux Get Playback Id API
  phrasing_intents:
  - id: getMuxPlaybackId
    intent: Check whether a Mux video is ready to play
    question: Has my Mux video finished processing so I can embed it?
  phrasing_ops: 1
  slug: astronomer-mux-get-playback-id-api
artifact_total: 31
collections:
- collection_type: open
  name: Astro Platform AgentToken API
  slug: open-astronomer-agenttoken-api
- collection_type: open
  name: Astro Platform AgentToken AllowedIpAddressRange API
  slug: open-astronomer-allowedipaddressrange-api
- collection_type: open
  name: Astro Platform AgentToken ApiToken API
  slug: open-astronomer-apitoken-api
- collection_type: open
  name: Astro Platform AgentToken Authorization API
  slug: open-astronomer-authorization-api
- collection_type: open
  name: Astro Platform AgentToken Cluster API
  slug: open-astronomer-cluster-api
- collection_type: open
  name: Astro Platform AgentToken Deploy API
  slug: open-astronomer-deploy-api
- collection_type: open
  name: Astro Platform AgentToken Deployment API
  slug: open-astronomer-deployment-api
- collection_type: open
  name: Astro Platform AgentToken Environment API
  slug: open-astronomer-environment-api
- collection_type: open
  name: Astro Platform AgentToken Invite API
  slug: open-astronomer-invite-api
- collection_type: open
  name: Astro Platform AgentToken Options API
  slug: open-astronomer-options-api
- collection_type: open
  name: Astro Platform AgentToken Organization API
  slug: open-astronomer-organization-api
- collection_type: open
  name: Astro Platform AgentToken Role API
  slug: open-astronomer-role-api
- collection_type: open
  name: Astro Platform AgentToken Team API
  slug: open-astronomer-team-api
- collection_type: open
  name: Astro Platform AgentToken User API
  slug: open-astronomer-user-api
- collection_type: open
  name: Astro Platform AgentToken Workspace API
  slug: open-astronomer-workspace-api
common:
- group: agent
  href: https://artifacts.apis.io/astronomer/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: commercial
  href: https://artifacts.apis.io/astronomer/finops/astronomer-finops.yml
  title: ''
  type: FinOps
  url: finops/astronomer-finops.yml
- group: design
  href: https://artifacts.apis.io/astronomer/rules/astronomer-rules.yml
  title: ''
  type: Spectral
  url: rules/astronomer-rules.yml
- group: design
  href: https://artifacts.apis.io/astronomer/json-ld/astronomer-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/astronomer-context.jsonld
- group: design
  href: https://artifacts.apis.io/astronomer/vocabulary/astronomer-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/astronomer-vocabulary.yml
- group: other
  href: https://artifacts.apis.io/astronomer/hosts/astronomer-hosts.yml
  title: ''
  type: Hosts
  url: hosts/astronomer-hosts.yml
- group: build
  href: https://artifacts.apis.io/astronomer/integrations/astronomer-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/astronomer-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/astronomer/vendors/astronomer-vendors.yml
  title: ''
  type: Vendors
  url: vendors/astronomer-vendors.yml
- group: operate
  title: ''
  type: Support
  url: https://support.astronomer.io/hc/en-us
- group: company
  title: ''
  type: Newsroom
  url: https://www.astronomer.io/press/
- group: docs
  title: ''
  type: APIReference
  url: https://www.astronomer.io/docs/
- group: commercial
  href: https://artifacts.apis.io/astronomer/plans/astronomer-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/astronomer-plans-pricing.yml
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/astronomer/overview
- group: company
  title: ''
  type: Blog
  url: https://www.astronomer.io/blog/
- group: company
  title: ''
  type: BlogRSS
  url: https://www.astronomer.io/blog/rss.xml
- group: other
  href: https://artifacts.apis.io/astronomer/capabilities/astronomer-capability-edges.yml
  title: Astronomer Business Capability Map
  type: CapabilityMap
  url: capabilities/astronomer-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/astronomer/overlays/astronomer-astro-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/astronomer-astro-overlay.yaml
- group: auth
  href: https://artifacts.apis.io/astronomer/security/astronomer-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/astronomer-trust-center.yml
- group: company
  title: ''
  type: Website
  url: https://astronomer.io
- group: docs
  title: ''
  type: Documentation
  url: https://www.astronomer.io/docs
- group: start
  title: ''
  type: GettingStarted
  url: https://www.astronomer.io/docs/astro/api/v-1/get-started
- group: company
  title: ''
  type: Blog
  url: https://www.astronomer.io/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/astronomer
- group: commercial
  title: ''
  type: Pricing
  url: https://www.astronomer.io/pricing
- group: start
  title: ''
  type: SignUp
  url: https://www.astronomer.io/try-astro/
- group: start
  title: ''
  type: Login
  url: https://cloud.astronomer.io
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.astronomer.io/legal/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.astronomer.io/privacy
- group: operate
  title: ''
  type: StatusPage
  url: https://status.astronomer.io
- group: auth
  title: ''
  type: Compliance
  url: https://trust.astronomer.io
- group: auth
  title: ''
  type: Security
  url: https://www.astronomer.io/vulnerability-disclosure/
- group: agent
  href: https://artifacts.apis.io/astronomer/mcp/astronomer-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/astronomer-mcp.yml
- group: agent
  href: https://artifacts.apis.io/astronomer/llms/astronomer-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/astronomer-llms.txt
- group: build
  href: https://artifacts.apis.io/astronomer/packages/astronomer-packages.yml
  title: ''
  type: Packages
  url: packages/astronomer-packages.yml
- group: build
  href: https://artifacts.apis.io/astronomer/packages/astronomer-packages.yml
  title: ''
  type: SDKs
  url: packages/astronomer-packages.yml
- group: build
  href: https://artifacts.apis.io/astronomer/cli/astronomer-cli.yml
  title: ''
  type: CLI
  url: cli/astronomer-cli.yml
- group: design
  href: https://artifacts.apis.io/astronomer/lifecycle/astronomer-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/astronomer-lifecycle.yml
- group: operate
  title: ''
  type: Deprecation
  url: https://www.astronomer.io/docs/astro/api/v-1/versioning-and-support
- group: operate
  href: https://artifacts.apis.io/astronomer/changelog/astronomer-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/astronomer-changelog.yml
- group: design
  href: https://artifacts.apis.io/astronomer/conformance/astronomer-conformance.yml
  title: ''
  type: Conformance
  url: conformance/astronomer-conformance.yml
- group: auth
  href: https://artifacts.apis.io/astronomer/authentication/astronomer-authentication.yml
  title: ''
  type: Authentication
  url: authentication/astronomer-authentication.yml
- group: auth
  href: https://artifacts.apis.io/astronomer/security/astronomer-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/astronomer-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/astronomer/security/astronomer-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/astronomer-vulnerability-disclosure.yml
- group: agent
  href: https://artifacts.apis.io/astronomer/well-known/astronomer-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/astronomer-well-known.yml
- group: operate
  href: https://artifacts.apis.io/astronomer/deprecation/astronomer-deprecation-policy.yml
  title: ''
  type: DeprecationSchedule
  url: deprecation/astronomer-deprecation-policy.yml
- group: commercial
  href: https://artifacts.apis.io/astronomer/terms/astronomer-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/astronomer-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/astronomer/privacy/astronomer-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/astronomer-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/astronomer/eligibility/astronomer-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/astronomer-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/astronomer/data-license/astronomer-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/astronomer-data-license.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/astronomer/agents
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/astronomer/ai-orchestration-examples
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/astronomer/best-practices-CICD-demo
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://astronomer.io/.well-known/agent-skills/index.json
coverage:
  checked: '2026-12-07'
  detail: The provider's documented OpenAPI at /.well-known/openapi.json contains no paths, and no other machine‑readable contract was found.
  evidence:
  - status: 200
    url: https://www.astronomer.io/.well-known/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-07-17'
description: Astronomer is the company behind Astro, a fully managed data operations platform powered by Apache Airflow. Astro lets data teams author, orchestrate, run, and observe data pipelines (DAGs) at scale across a managed control plane and data plane. The Astro Platform API is a production-ready REST API for programmatic control of Astro resources — Organizations, Workspaces, Deployments, Clusters, Users, Teams, role-based access control, API tokens, deploys, and environment objects — authenticated with bearer API tokens. Astronomer also ships the Astro CLI, an official Terraform provider, the Astro Python SDK, a documentation MCP server, and Astro Runtime, its distribution of Apache Airflow.
finops:
- has_sources: true
  method: derived
  name: Astronomer Finops
  primary_unit: hour
  service_category: ''
  slug: astronomer-finops
  template: false
image: https://www.astronomer.io/img/logos/astronomer-logo.png
jsonld:
- class_count: 1
  name: Astronomer Context
  property_count: 3
  slug: astronomer-context
layout: provider
mcp_servers:
- description: Official documentation MCP server for https://www.astronomer.io/docs (Fern-hosted). Provides AI-powered search over the Astronomer documentation. Referenced from the Astronomer docs llms.txt for AI cl
  name: Astronomer MCP Server
  slug: fern-docs-mcp-server
modified: '2026-10-06'
name: Astronomer
nav: Providers
network: true
overview: 'Astronomer publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs: Mux Create Upload API and Mux Get Playback Id API. Tagged areas include Company, Data Orchestration, Apache Airflow, Data Pipeline, and Data Engineering.


  The Astronomer catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Astronomer''s developer surface includes support, API reference, engineering blog, documentation, getting-started guide, pricing, signup flow, and 46 more developer resources.'
plans:
- name: Astronomer Plans Pricing
  plan_count: 2
  slug: astronomer-plans-pricing
random_paper: 18
rules:
- authorship: generated
  effective_rule_count: 85
  extends:
  - spectral:oas
  name: Astronomer API Rules
  rule_count: 44
  severity_counts:
    error: 42
    hint: 0
    info: 1
    warn: 1
  slug: astronomer-rules
score:
  band: strong
  composite: 63.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.08
      facet: regulatory
      mean: 15.1
      score: 35.6
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 61.32
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 63.69
  coverage:
    artifact_dirs: 43
    catalog_earned: 58.8
    catalog_earned_first_party: 8.0
    catalog_gap: 56.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 85.1
    contract_governance: 22.0
    contract_quality: 55.6
    developer_ergonomics: 65.7
    discoverability: 75.0
    operational_transparency: 54.8
  previous_composite: 63.7
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 2
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 35.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/astronomer/astronomer-2026-07-25T201511.png
security:
- kind: authentication
  name: Astronomer Authentication
  slug: astronomer-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Astronomer Domain Security
  slug: astronomer-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Astronomer Vulnerability Disclosure
  slug: astronomer-vulnerability-disclosure
  summary_line: Bugcrowd · security.txt · contact published
- kind: trust-center
  name: Astronomer Trust Center
  slug: astronomer-trust-center
  summary_line: SOC 2, PCI DSS, GDPR
skill_count: 4
skills:
- name: deploy-an-image-or-dags-to-a-deployment
  slug: astronomer-deploy-to-deployment
  url: https://artifacts.apis.io/astronomer/skills/astronomer-deploy-to-deployment.md
- name: create-scope-rotate-and-revoke-api-tokens
  slug: astronomer-manage-api-tokens
  url: https://artifacts.apis.io/astronomer/skills/astronomer-manage-api-tokens.md
- name: manage-teams-membership-and-rbac-roles
  slug: astronomer-manage-teams-rbac
  url: https://artifacts.apis.io/astronomer/skills/astronomer-manage-teams-rbac.md
- name: provision-an-astro-deployment-in-a-workspace
  slug: astronomer-provision-deployment
  url: https://artifacts.apis.io/astronomer/skills/astronomer-provision-deployment.md
slug: astronomer
tags:
- Company
- Data Orchestration
- Apache Airflow
- Data Pipeline
- Data Engineering
- Workflow Automation
- MLOps
- Managed Platform
website: https://astronomer.io
---
