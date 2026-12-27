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
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: full
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: true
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 31.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 36
  human_in_the_loop: 0
  name: Plural Agentic Access
  operation_count: 86
  slug: plural-agentic-access
  summary_line: 86 operations · 36 acting
api_count: 2
apis:
- description: Plural's primary underlying API, written in GraphQL and integrating data sources across Kubernetes, the Plural Postgres datastore and observability providers. Served at https://{your-console-fqdn}/gql
  name: Plural GraphQL API
  slug: plural-graphql-api
- description: Kubernetes custom resources (deployments.plural.sh and related groups) for declaring clusters, services, pipelines, stacks, MCP servers and other Plural objects on the management cluster, plus the res
  name: Plural Kubernetes Management and Agent API
  slug: plural-kubernetes-api
- description: Protocol Buffers definition of the Database Interface driver contract (Identity and Provisioner services) for creating and deleting databases and granting or revoking access, published by Plural for i
  name: Plural Database Interface gRPC API
  slug: plural-database-interface-api
- baseURL: https://{your-console-fqdn}/v1/api
  baseurl_source: declared
  description: The agent API from Plural, for agent.
  name: Plural Agent API
  slug: plural-agent-api
- baseURL: https://{your-console-fqdn}/v1/api
  baseurl_source: declared
  description: The catalog API from Plural, for catalog.
  name: Plural Catalog API
  slug: plural-catalog-api
- baseURL: https://{your-console-fqdn}/v1/api
  baseurl_source: declared
  description: The cluster API from Plural, for cluster.
  name: Plural Cluster API
  slug: plural-cluster-api
- baseURL: https://{your-console-fqdn}/v1/api
  baseurl_source: declared
  description: The cluster-upgrade API from Plural, for cluster-upgrade.
  name: Plural Cluster Upgrade API
  slug: plural-cluster-upgrade-api
- baseURL: https://{your-console-fqdn}/v1/api
  baseurl_source: declared
  description: The global API from Plural, for global.
  name: Plural Global API
  slug: plural-global-api
- baseURL: https://{your-console-fqdn}/v1/api
  baseurl_source: declared
  description: The pipelines API from Plural, for pipelines.
  name: Plural Pipelines API
  slug: plural-pipelines-api
- baseURL: https://{your-console-fqdn}/v1/api
  baseurl_source: declared
  description: The prautomation API from Plural, for prautomation.
  name: Plural Prautomation API
  slug: plural-prautomation-api
- baseURL: https://{your-console-fqdn}/v1/api
  baseurl_source: declared
  description: The projects API from Plural, for projects.
  name: Plural Projects API
  slug: plural-projects-api
- baseURL: https://{your-console-fqdn}/v1/api
  baseurl_source: declared
  description: The pullrequest API from Plural, for pullrequest.
  name: Plural Pullrequest API
  slug: plural-pullrequest-api
- baseURL: https://{your-console-fqdn}/v1/api
  baseurl_source: declared
  description: The repos API from Plural, for repos.
  name: Plural Repos API
  slug: plural-repos-api
- baseURL: https://{your-console-fqdn}/v1/api
  baseurl_source: declared
  description: The scm API from Plural, for scm.
  name: Plural Scm API
  slug: plural-scm-api
- baseURL: https://{your-console-fqdn}/v1/api
  baseurl_source: declared
  description: The sentinel API from Plural, for sentinel.
  name: Plural Sentinel API
  slug: plural-sentinel-api
- baseURL: https://{your-console-fqdn}/v1/api
  baseurl_source: declared
  description: The service-accounts API from Plural, for service-accounts.
  name: Plural Service Accounts API
  slug: plural-service-accounts-api
- baseURL: https://{your-console-fqdn}/v1/api
  baseurl_source: declared
  description: The service API from Plural, for service.
  name: Plural Service API
  slug: plural-service-api
- baseURL: https://{your-console-fqdn}/v1/api
  baseurl_source: declared
  description: The stacks API from Plural, for stacks.
  name: Plural Stacks API
  slug: plural-stacks-api
- baseURL: https://{your-console-fqdn}/v1/api
  baseurl_source: declared
  description: The user API from Plural, for user.
  name: Plural User API
  slug: plural-user-api
- baseURL: https://{your-console-fqdn}/v1/api
  baseurl_source: declared
  description: The workbench API from Plural, for workbench.
  name: Plural Workbench API
  slug: plural-workbench-api
artifact_total: 43
common:
- group: auth
  title: ''
  type: Compliance
  url: https://app.secureframe.com/ext/trust-center/plural/
- group: auth
  href: https://artifacts.apis.io/plural/security/plural-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/plural-trust-center.yml
- group: agent
  href: https://artifacts.apis.io/plural/agentic-access/plural-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/plural-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/plural/plans/plural-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/plural-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/plural/rules/plural-rules.yml
  title: ''
  type: Spectral
  url: rules/plural-rules.yml
- group: design
  href: https://artifacts.apis.io/plural/json-ld/plural-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/plural-context.jsonld
- group: design
  href: https://artifacts.apis.io/plural/vocabulary/plural-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/plural-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/plural/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/plural/data-model/plural-data-model.yml
  title: ''
  type: DataModel
  url: data-model/plural-data-model.yml
- group: build
  href: https://artifacts.apis.io/plural/cli/plural-cli.yml
  title: ''
  type: CLI
  url: cli/plural-cli.yml
- group: operate
  href: https://artifacts.apis.io/plural/changelog/plural-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/plural-changelog.yml
- group: design
  href: https://artifacts.apis.io/plural/conventions/plural-conventions.yml
  title: ''
  type: Conventions
  url: conventions/plural-conventions.yml
- group: design
  href: https://artifacts.apis.io/plural/lifecycle/plural-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/plural-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/plural/conformance/plural-conformance.yml
  title: ''
  type: Conformance
  url: conformance/plural-conformance.yml
- group: other
  href: https://artifacts.apis.io/plural/overlays/plural-rest-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/plural-rest-api-overlay.yaml
- group: other
  href: https://artifacts.apis.io/plural/hosts/plural-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/plural-hosts.yml
- group: build
  href: https://artifacts.apis.io/plural/integrations/plural-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/plural-integration-edges.yml
- group: build
  href: https://artifacts.apis.io/plural/packages/plural-packages.yml
  title: ''
  type: SDKs
  url: packages/plural-packages.yml
- group: build
  href: https://artifacts.apis.io/plural/packages/plural-packages.yml
  title: ''
  type: Packages
  url: packages/plural-packages.yml
- group: auth
  href: https://artifacts.apis.io/plural/authentication/plural-authentication.yml
  title: ''
  type: Authentication
  url: authentication/plural-authentication.yml
- group: auth
  href: https://artifacts.apis.io/plural/security/plural-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/plural-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.plural.sh/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.plural.sh/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.plural.sh/api-reference/rest
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.plural.sh/getting-started/how-to-use
- group: company
  title: ''
  type: Blog
  url: https://www.plural.sh/blog
- group: operate
  title: ''
  type: ChangeLog
  url: https://docs.plural.sh/resources/release-notes
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/pluralsh
- group: commercial
  title: ''
  type: Pricing
  url: https://www.plural.sh/pricing
- group: start
  title: ''
  type: Login
  url: https://app.plural.sh/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.plural.sh/legal/terms-and-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.plural.sh/legal/privacy-policy
- group: operate
  title: ''
  type: Support
  url: https://www.plural.sh/community
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/pluralsh
- group: operate
  title: ''
  type: Discord
  url: https://discord.com/invite/bEBAMXV64s
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/@pluralsh
- group: other
  title: ''
  type: X
  url: https://x.com/plural_sh
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://www.plural.sh/legal/privacy-policy
created: '2026-12-23'
description: 'Plural (plural.sh) is an AI-for-infrastructure and Kubernetes fleet management platform: its Console control plane handles multi-cluster continuous deployment, infrastructure-as-code stacks, PR automations, policy management, observability and AI agents (Workbenches, Sentinels, Flows, Devboxes) that run in the customer''s environment and land changes as pull requests. Developers reach it through a REST API and the GraphQL API that underlies the Console, Kubernetes CRDs for the management plane and deployment agent, a Terraform provider, a Pulumi SDK and the plural CLI.'
image: https://www.plural.sh/api/og
json_schemas:
- name: AgentRun
  property_count: 19
  slug: plural-agent-run
- name: AgentSession
  property_count: 17
  slug: plural-agent-session
- name: Cluster
  property_count: 27
  slug: plural-cluster
- name: HelmRepositoryInput
  property_count: 3
  slug: plural-helm-repository-input
- name: PrAutomation
  property_count: 18
  slug: plural-pr-automation
- name: Service
  property_count: 22
  slug: plural-service
jsonld:
- class_count: 104
  name: Plural Context
  property_count: 212
  slug: plural-context
layout: provider
modified: '2026-12-23'
name: Plural
nav: Providers
network: true
overview: 'Plural publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 20 APIs, including Agent API, Catalog API, Cluster API, and 17 more. Tagged areas include Company, Kubernetes, DevOps, Infrastructure as Code, and Continuous Deployment.


  The Plural catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Plural''s developer surface includes CLI, changelog, authentication, documentation, API reference, getting-started guide, engineering blog, and 31 more developer resources.'
plans:
- name: Plural Plans Pricing
  plan_count: 3
  slug: plural-plans-pricing
random_paper: 16
rate_limits:
- limit_count: 0
  name: Plural Rate Limits
  slug: plural-rate-limits
rules:
- authorship: generated
  effective_rule_count: 95
  extends:
  - spectral:oas
  name: Plural API Rules
  rule_count: 54
  severity_counts:
    error: 51
    hint: 0
    info: 2
    warn: 1
  slug: plural-rules
score:
  band: strong
  composite: 61.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.13
      facet: regulatory
      mean: 15.1
      score: 29.3
      weight: 0.15
    - against: peer mean
      contribution: 1.51
      facet: upsert
      mean: 7.06
      score: 22.2
      weight: 0.1
    base: 58.2
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 61.85
  coverage:
    artifact_dirs: 28
    catalog_earned: 74.8
    catalog_earned_first_party: 12.0
    catalog_gap: 40.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 74.5
    contract_governance: 35.6
    contract_quality: 68.2
    developer_ergonomics: 64.5
    discoverability: 66.1
    operational_transparency: 19.0
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 100.0
      total: 17
    mcp: derived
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
    score: 29.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 22.2
security:
- kind: authentication
  name: Plural Authentication
  slug: plural-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Plural Domain Security
  slug: plural-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Plural Trust Center
  slug: plural-trust-center
  summary_line: SOC 2 Type 2, GDPR
skill_count: 9
skills:
- name: plural-create-workbench-job-with-prompt
  slug: plural-create-workbench-job-with-prompt
  url: https://artifacts.apis.io/plural/skills/plural-create-workbench-job-with-prompt.md
- name: plural-deploy-a-service
  slug: plural-deploy-a-service
  url: https://artifacts.apis.io/plural/skills/plural-deploy-a-service.md
- name: plural-git-repo-management
  slug: plural-git-repo-management
  url: https://artifacts.apis.io/plural/skills/plural-git-repo-management.md
- name: plural-invoke-a-pr-automation
  slug: plural-invoke-a-pr-automation
  url: https://artifacts.apis.io/plural/skills/plural-invoke-a-pr-automation.md
- name: plural-manage-catalog
  slug: plural-manage-catalog
  url: https://artifacts.apis.io/plural/skills/plural-manage-catalog.md
- name: plural-manage-service
  slug: plural-manage-service
  url: https://artifacts.apis.io/plural/skills/plural-manage-service.md
- name: plural-run-a-workbench-job
  slug: plural-run-a-workbench-job
  url: https://artifacts.apis.io/plural/skills/plural-run-a-workbench-job.md
- name: plural-run-an-iac-stack
  slug: plural-run-an-iac-stack
  url: https://artifacts.apis.io/plural/skills/plural-run-an-iac-stack.md
- name: plural-trigger-a-sentinel
  slug: plural-trigger-a-sentinel
  url: https://artifacts.apis.io/plural/skills/plural-trigger-a-sentinel.md
slug: plural
tags:
- Company
- Kubernetes
- DevOps
- Infrastructure as Code
- Continuous Deployment
- GitOps
- Platform Engineering
- AI Agents
- Fleet Management
website: https://www.plural.sh/
---
