---
access_model:
  confidence: medium
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
  public: false
  source:
  - authentication
  - scopes
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: hosted
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 40.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 30
  human_in_the_loop: 0
  name: CloudBees Unify Agentic Access
  operation_count: 78
  slug: cloudbees-io-agentic-access
  summary_line: 78 operations · 30 acting
api_count: 2
apis:
- description: CloudBees-hosted remote Model Context Protocol server (streamable HTTP) that exposes Cloudbees Unify toolsets for organization administration, access management, components, workflows, feature managem
  name: CloudBees Unify MCP Server
  slug: cloudbees-unify-mcp-server
- baseURL: https://api.cloudbees.io
  baseurl_source: declared
  description: Read the security issues found on one branch of a component, grouped by issue, with their findings, and the values you can filter them by.
  name: CloudBees Unify Component Security Issues API
  slug: cloudbees-io-component-security-issues-api
- baseURL: https://api.cloudbees.io
  baseurl_source: declared
  description: Create and manage the components in an organization. A component represents a source code repository that CloudBees Unify tracks. Components can be onboarded with or without an SCM integration, and an
  name: CloudBees Unify Components API
  slug: cloudbees-io-components-api
- baseURL: https://api.cloudbees.io
  baseurl_source: declared
  description: Edge runners execute jobs on your own infrastructure rather than CloudBees-hosted systems, running builds and other work closer to private resources such as source control, artifact stores, and intern
  name: CloudBees Unify Edge runners API
  slug: cloudbees-io-edge-runners-api
- baseURL: https://api.cloudbees.io
  baseurl_source: declared
  description: Discover and manage environments within your organization. Use environments to maintain an up-to-date inventory for feature flag targeting, deployment scripts, and monitoring workflows.
  name: CloudBees Unify Environments API
  slug: cloudbees-io-environments-api
- baseURL: https://api.cloudbees.io
  baseurl_source: declared
  description: Set flag state (enabled or disabled) and targeting rules for a specific environment to determine which users or segments receive each variation.
  name: CloudBees Unify Flag configurations API
  slug: cloudbees-io-flag-configurations-api
- baseURL: https://api.cloudbees.io
  baseurl_source: declared
  description: Create, read, update, and delete custom properties used in targeting conditions and target groups.
  name: CloudBees Unify Flag custom properties API
  slug: cloudbees-io-flag-custom-properties-api
- baseURL: https://api.cloudbees.io
  baseurl_source: declared
  description: Track how often each feature flag variation is served within an environment. Use impression data to monitor flag adoption, validate rollout progress, and analyze which variations are being evaluated b
  name: CloudBees Unify Flag lifecycle API
  slug: cloudbees-io-flag-lifecycle-api
- baseURL: https://api.cloudbees.io
  baseurl_source: declared
  description: Control runtime feature visibility and behavior to enable gradual rollouts, A/B testing, progressive delivery, and safe deployments without redeployment.
  name: CloudBees Unify Flags API
  slug: cloudbees-io-flags-api
- baseURL: https://api.cloudbees.io
  baseurl_source: declared
  description: Define the structural and governance boundaries within a CloudBees Unify tenant. Organizations model business units or departments, support parent-child hierarchies, and inherit configuration—properti
  name: CloudBees Unify Organizations API
  slug: cloudbees-io-organizations-api
- baseURL: https://api.cloudbees.io
  baseurl_source: declared
  description: Create, update, and retrieve CI/CD runs for a component. Attach and list test results, artifacts, security results, evidences, and deployments.
  name: CloudBees Unify Runs API
  slug: cloudbees-io-runs-api
- baseURL: https://api.cloudbees.io
  baseurl_source: declared
  description: Read the security issues found across an organization and its sub-organizations. List issues and their occurrences, get counts by severity, and look up the applications, components and branches to fil
  name: CloudBees Unify Security Hub API
  slug: cloudbees-io-security-hub-api
- baseURL: https://api.cloudbees.io
  baseurl_source: declared
  description: Define reusable sets of targeting conditions for feature flags. Specify rules once (such as matching users by role, region, or custom property) and apply them across multiple flags. Changes to a targe
  name: CloudBees Unify Target groups API
  slug: cloudbees-io-target-groups-api
- baseURL: https://api.cloudbees.io
  baseurl_source: declared
  description: The Team Memberships API from CloudBees Unify, for team memberships.
  name: CloudBees Unify Team Memberships API
  slug: cloudbees-io-team-memberships-api
- baseURL: https://api.cloudbees.io
  baseurl_source: declared
  description: List teams within an organization. Teams group users to manage access and permissions across resources in CloudBees Unify.
  name: CloudBees Unify Teams API
  slug: cloudbees-io-teams-api
- baseURL: https://api.cloudbees.io
  baseurl_source: declared
  description: Invite or remove users, and define custom attributes for feature flag targeting based on application-specific criteria such as account tier, region, or subscription status.
  name: CloudBees Unify Users API
  slug: cloudbees-io-users-api
artifact_total: 42
common:
- group: build
  href: https://artifacts.apis.io/cloudbees-io/integrations/cloudbees-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/cloudbees-io-integration-edges.yml
- group: agent
  href: https://artifacts.apis.io/cloudbees-io/agentic-access/cloudbees-io-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/cloudbees-io-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/cloudbees-io/rules/cloudbees-io-rules.yml
  title: ''
  type: Spectral
  url: rules/cloudbees-io-rules.yml
- group: design
  href: https://artifacts.apis.io/cloudbees-io/json-ld/cloudbees-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/cloudbees-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/cloudbees-io/vocabulary/cloudbees-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/cloudbees-io-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/cloudbees-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/cloudbees-io/data-model/cloudbees-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/cloudbees-io-data-model.yml
- group: operate
  href: https://artifacts.apis.io/cloudbees-io/changelog/cloudbees-io-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/cloudbees-io-changelog.yml
- group: design
  href: https://artifacts.apis.io/cloudbees-io/conventions/cloudbees-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/cloudbees-io-conventions.yml
- group: auth
  title: ''
  type: Compliance
  url: https://trust.cloudbees.com/
- group: auth
  href: https://artifacts.apis.io/cloudbees-io/security/cloudbees-io-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/cloudbees-io-trust-center.yml
- group: auth
  title: ''
  type: Security
  url: https://www.cloudbees.com/security-advisories
- group: auth
  href: https://artifacts.apis.io/cloudbees-io/security/cloudbees-io-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/cloudbees-io-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/cloudbees-io/scopes/cloudbees-io-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/cloudbees-io-scopes.yml
- group: operate
  title: ''
  type: Deprecation
  url: https://docs.cloudbees.com/docs/cloudbees-unify/latest/unify-ai/how-to-guides/migrate-to-the-remote-mcp-server
- group: operate
  title: ''
  type: StatusPage
  url: https://www.cloudbeesstatus.com/
- group: design
  href: https://artifacts.apis.io/cloudbees-io/lifecycle/cloudbees-io-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/cloudbees-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/cloudbees-io/errors/cloudbees-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/cloudbees-io-problem-types.yml
- group: design
  href: https://artifacts.apis.io/cloudbees-io/conformance/cloudbees-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/cloudbees-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/cloudbees-io/llms/cloudbees-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/cloudbees-io-llms.txt
- group: build
  href: https://artifacts.apis.io/cloudbees-io/mcp/cloudbees-io-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/cloudbees-io-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/cloudbees-io/mcp/cloudbees-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/cloudbees-io-mcp.yml
- group: agent
  href: https://artifacts.apis.io/cloudbees-io/well-known/cloudbees-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/cloudbees-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/cloudbees-io/hosts/cloudbees-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/cloudbees-io-hosts.yml
- group: other
  href: https://artifacts.apis.io/cloudbees-io/vendors/cloudbees-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/cloudbees-io-vendors.yml
- group: build
  href: https://artifacts.apis.io/cloudbees-io/packages/cloudbees-io-packages.yml
  title: ''
  type: SDKs
  url: packages/cloudbees-io-packages.yml
- group: build
  href: https://artifacts.apis.io/cloudbees-io/packages/cloudbees-io-packages.yml
  title: ''
  type: Packages
  url: packages/cloudbees-io-packages.yml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.cloudbees.com/
- group: company
  title: ''
  type: Website
  url: https://www.cloudbees.com/unify
- group: auth
  href: https://artifacts.apis.io/cloudbees-io/authentication/cloudbees-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/cloudbees-io-authentication.yml
- group: auth
  href: https://artifacts.apis.io/cloudbees-io/security/cloudbees-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/cloudbees-io-domain-security.yml
- group: start
  title: ''
  type: Login
  url: https://cloudbees.io/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.cloudbees.com/docs/cloudbees-unify/latest/
- group: docs
  title: ''
  type: APIReference
  url: https://apidocs.cloudbees.io/docs
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.cloudbees.com/docs/cloudbees-unify/latest/getting-started/
- group: operate
  title: ''
  type: ChangeLog
  url: https://docs.cloudbees.com/docs/cloudbees-unify-changelog/latest/
- group: operate
  title: ''
  type: Support
  url: https://support.cloudbees.com/hc/en-us
- group: company
  title: ''
  type: Blog
  url: https://www.cloudbees.com/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/cloudbees
- group: commercial
  title: ''
  type: Pricing
  url: https://www.cloudbees.com/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.cloudbees.com/company/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.cloudbees.com/legal/privacy-policy
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://www.cloudbees.com/legal/privacy-policy
created: '2026-12-24'
description: CloudBees Unify is the CloudBees software delivery control plane that connects CI/CD, release orchestration, feature management, application security posture management and DevOps analytics across the tools an enterprise already uses. It exposes a REST API at api.cloudbees.io for organizations, components, workflow runs and their evidence, feature flags, target groups, Security Hub findings, teams and users, and a hosted remote MCP server at mcp.cloudbees.io that lets AI agents work with the platform through OAuth sign-in and role-based access control. It is a product of CloudBees, the enterprise Jenkins company.
image: https://www.cloudbees.com/favicon.ico
json_schemas:
- name: api.asset.ListIssueOccurrencesRequestForAssetService_ListIssueOccurrences
  property_count: 11
  slug: cloudbees-io-api-asset-list-issue-occurrences-request-for-asset-service-list-issue-occurrences
- name: api.asset.ListSecurityIssuesRequestForAssetService_ListSecurityIssues
  property_count: 11
  slug: cloudbees-io-api-asset-list-security-issues-request-for-asset-service-list-security-issues
- name: api.v4.ComponentForUpdate
  property_count: 9
  slug: cloudbees-io-api-v4-component-for-update
- name: api.v4.Component
  property_count: 11
  slug: cloudbees-io-api-v4-component
- name: api.v4.ListTeamMembershipsResponse
  property_count: 2
  slug: cloudbees-io-api-v4-list-team-memberships-response
- name: api.v4.ListTeamsResponse
  property_count: 3
  slug: cloudbees-io-api-v4-list-teams-response
- name: api.v4.ListUsersResponse
  property_count: 3
  slug: cloudbees-io-api-v4-list-users-response
- name: api.v4.RunForCreate
  property_count: 19
  slug: cloudbees-io-api-v4-run-for-create
- name: api.v4.Run
  property_count: 21
  slug: cloudbees-io-api-v4-run
- name: api.v4.TeamMember
  property_count: 2
  slug: cloudbees-io-api-v4-team-member
- name: api.v4.Team
  property_count: 7
  slug: cloudbees-io-api-v4-team
- name: api.v4.TeamWithExpansions
  property_count: 8
  slug: cloudbees-io-api-v4-team-with-expansions
jsonld:
- class_count: 120
  name: Cloudbees Io Context
  property_count: 296
  slug: cloudbees-io-context
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.cloudbees.io over streamable HTTP requiring OAuth; 106 tools listed.
  name: CloudBees Unify MCP Server
  slug: io-github-cloudbees-unify-mcp-server
modified: '2026-12-24'
name: CloudBees Unify
nav: Providers
network: true
overview: 'CloudBees Unify publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 16 APIs, including Component Security Issues API, Components API, Edge runners API, and 13 more. Tagged areas include CI/CD, DevOps, Feature Flags, Application Security, and MCP.


  The CloudBees Unify catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  CloudBees Unify''s developer surface includes changelog, authentication, documentation, API reference, getting-started guide, support, engineering blog, and 36 more developer resources.'
plans:
- name: CloudBees Unify Plans Pricing
  plan_count: 0
  slug: cloudbees-io-plans-pricing
random_paper: 11
rate_limits:
- limit_count: 0
  name: CloudBees Unify Rate Limits
  slug: cloudbees-io-rate-limits
rules:
- authorship: generated
  effective_rule_count: 95
  extends:
  - spectral:oas
  name: CloudBees Unify API Rules
  rule_count: 54
  severity_counts:
    error: 40
    hint: 0
    info: 1
    warn: 13
  slug: cloudbees-io-rules
scopes:
- name: CloudBees Unify Scopes
  scope_count: 4
  slug: cloudbees-io-scopes
  summary_line: 4 scopes
score:
  band: strong
  composite: 61.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 5.18
      facet: regulatory
      mean: 15.1
      score: 49.6
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 57.07
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 61.54
  coverage:
    artifact_dirs: 27
    catalog_earned: 62.8
    catalog_earned_first_party: 0.0
    catalog_gap: 52.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 48.9
    contract_governance: 22.0
    contract_quality: 71.0
    developer_ergonomics: 64.5
    discoverability: 75.0
    operational_transparency: 50.0
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 86.7
      total: 15
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 49.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: CloudBees Unify Authentication
  slug: cloudbees-io-authentication
  summary_line: http/oauth2 · 2 schemes
- kind: domain-security
  name: CloudBees Unify Domain Security
  slug: cloudbees-io-domain-security
  summary_line: TLSv1.2 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: CloudBees Unify Vulnerability Disclosure
  slug: cloudbees-io-vulnerability-disclosure
  summary_line: Hackerone · contact published
- kind: trust-center
  name: CloudBees Unify Trust Center
  slug: cloudbees-io-trust-center
  summary_line: ISO/IEC 27001:2022, ISO/IEC 27017:2015, ISO/IEC 27018:2025, SOC 2 Type II, CSA STAR, NIST Cybersecurity Framework 2.0
skill_count: 3
skills:
- name: cloudbees-io-manage-feature-flags
  slug: cloudbees-io-manage-feature-flags
  url: https://artifacts.apis.io/cloudbees-io/skills/cloudbees-io-manage-feature-flags.md
- name: cloudbees-io-record-run-evidence
  slug: cloudbees-io-record-run-evidence
  url: https://artifacts.apis.io/cloudbees-io/skills/cloudbees-io-record-run-evidence.md
- name: cloudbees-io-triage-security-issues
  slug: cloudbees-io-triage-security-issues
  url: https://artifacts.apis.io/cloudbees-io/skills/cloudbees-io-triage-security-issues.md
slug: cloudbees-io
tags:
- CI/CD
- DevOps
- Feature Flags
- Application Security
- MCP
- Software Delivery
- Release Orchestration
website: https://www.cloudbees.com/unify
---
