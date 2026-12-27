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
  - scopes
  - rate-limits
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
    cli: full
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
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
    pagination_ratio: paginated
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: true
    well_known_catalog: true
  schema_version: '0.2'
  score: 62.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 66
  human_in_the_loop: 0
  name: Control Plane Agentic Access
  operation_count: 196
  slug: cpln-io-agentic-access
  summary_line: 196 operations · 66 acting
api_count: 3
apis:
- description: Billing API for a Control Plane billing account covering charges, invoices, spend limits and alerts, billing service account tokens and org quotas. Documented in prose; no machine-readable contract is
  name: Control Plane Billing API
  slug: control-plane-billing-api
- description: Remote Model Context Protocol server that lets AI tools deploy and operate Control Plane resources, with job tools that complete a whole task in one call and toolset profiles (readonly, core, mk8s, fu
  name: Control Plane MCP Server
  slug: control-plane-mcp-server
- baseURL: https://api.cpln.io
  baseurl_source: declared
  description: The agent API from Control Plane, for agent.
  name: Control Plane Agent API
  slug: cpln-io-agent-api
- baseURL: https://api.cpln.io
  baseurl_source: declared
  description: The auditctx API from Control Plane, for auditctx.
  name: Control Plane Auditctx API
  slug: cpln-io-auditctx-api
- baseURL: https://api.cpln.io
  baseurl_source: declared
  description: The cloudaccount API from Control Plane, for cloudaccount.
  name: Control Plane Cloudaccount API
  slug: cpln-io-cloudaccount-api
- baseURL: https://api.cpln.io
  baseurl_source: declared
  description: The domain API from Control Plane, for domain.
  name: Control Plane Domain API
  slug: cpln-io-domain-api
- baseURL: https://api.cpln.io
  baseurl_source: declared
  description: The group API from Control Plane, for group.
  name: Control Plane Group API
  slug: cpln-io-group-api
- baseURL: https://api.cpln.io
  baseurl_source: declared
  description: The gvc API from Control Plane, for gvc.
  name: Control Plane Gvc API
  slug: cpln-io-gvc-api
- baseURL: https://api.cpln.io
  baseurl_source: declared
  description: The identity API from Control Plane, for identity.
  name: Control Plane Identity API
  slug: cpln-io-identity-api
- baseURL: https://api.cpln.io
  baseurl_source: declared
  description: The image API from Control Plane, for image.
  name: Control Plane Image API
  slug: cpln-io-image-api
- baseURL: https://api.cpln.io
  baseurl_source: declared
  description: The ipset API from Control Plane, for ipset.
  name: Control Plane Ipset API
  slug: cpln-io-ipset-api
- baseURL: https://api.cpln.io
  baseurl_source: declared
  description: The location API from Control Plane, for location.
  name: Control Plane Location API
  slug: cpln-io-location-api
- baseURL: https://api.cpln.io
  baseurl_source: declared
  description: The mk8s API from Control Plane, for mk8s.
  name: Control Plane Mk8s API
  slug: cpln-io-mk8s-api
- baseURL: https://api.cpln.io
  baseurl_source: declared
  description: The org API from Control Plane, for org.
  name: Control Plane Org API
  slug: cpln-io-org-api
- baseURL: https://api.cpln.io
  baseurl_source: declared
  description: The policy API from Control Plane, for policy.
  name: Control Plane Policy API
  slug: cpln-io-policy-api
- baseURL: https://audit.cpln.io/audit
  baseurl_source: declared
  description: Audit event producer
  name: Control Plane Producer API
  slug: cpln-io-producer-api
- baseURL: https://audit.cpln.io/audit
  baseurl_source: declared
  description: Audit event queries
  name: Control Plane Query API
  slug: cpln-io-query-api
- baseURL: https://api.cpln.io
  baseurl_source: declared
  description: The quota API from Control Plane, for quota.
  name: Control Plane Quota API
  slug: cpln-io-quota-api
- baseURL: https://api.cpln.io
  baseurl_source: declared
  description: The sandboximage API from Control Plane, for sandboximage.
  name: Control Plane Sandboximage API
  slug: cpln-io-sandboximage-api
- baseURL: https://api.cpln.io
  baseurl_source: declared
  description: The secret API from Control Plane, for secret.
  name: Control Plane Secret API
  slug: cpln-io-secret-api
- baseURL: https://api.cpln.io
  baseurl_source: declared
  description: The task API from Control Plane, for task.
  name: Control Plane Task API
  slug: cpln-io-task-api
- baseURL: https://api.cpln.io
  baseurl_source: declared
  description: The user API from Control Plane, for user.
  name: Control Plane User API
  slug: cpln-io-user-api
- baseURL: https://api.cpln.io
  baseurl_source: declared
  description: The volumeset API from Control Plane, for volumeset.
  name: Control Plane Volumeset API
  slug: cpln-io-volumeset-api
- baseURL: https://api.cpln.io
  baseurl_source: declared
  description: The workload API from Control Plane, for workload.
  name: Control Plane Workload API
  slug: cpln-io-workload-api
- baseURL: https://api.cpln.io
  baseurl_source: declared
  description: The Service Account API from Control Plane, for service account.
  name: Control Plane Service Account API
  slug: cpln-io-service-account-api
artifact_total: 49
common:
- group: build
  href: https://artifacts.apis.io/cpln-io/integrations/cpln-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/cpln-io-integration-edges.yml
- group: agent
  href: https://artifacts.apis.io/cpln-io/agentic-access/cpln-io-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/cpln-io-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/cpln-io/rate-limits/cpln-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/cpln-io-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/cpln-io/plans/cpln-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/cpln-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/cpln-io/rules/cpln-io-rules.yml
  title: ''
  type: Spectral
  url: rules/cpln-io-rules.yml
- group: design
  href: https://artifacts.apis.io/cpln-io/json-ld/cpln-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/cpln-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/cpln-io/vocabulary/cpln-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/cpln-io-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/cpln-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/cpln-io/data-model/cpln-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/cpln-io-data-model.yml
- group: build
  href: https://artifacts.apis.io/cpln-io/cli/cpln-io-cli.yml
  title: ''
  type: CLI
  url: cli/cpln-io-cli.yml
- group: operate
  href: https://artifacts.apis.io/cpln-io/changelog/cpln-io-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/cpln-io-changelog.yml
- group: design
  href: https://artifacts.apis.io/cpln-io/conventions/cpln-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/cpln-io-conventions.yml
- group: auth
  title: ''
  type: Compliance
  url: https://docs.controlplane.com/compliance
- group: auth
  href: https://artifacts.apis.io/cpln-io/security/cpln-io-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/cpln-io-trust-center.yml
- group: auth
  title: ''
  type: Security
  url: https://github.com/controlplane-com/ai-plugin/blob/main/SECURITY.md
- group: auth
  href: https://artifacts.apis.io/cpln-io/security/cpln-io-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/cpln-io-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/cpln-io/scopes/cpln-io-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/cpln-io-scopes.yml
- group: operate
  href: https://artifacts.apis.io/cpln-io/lifecycle/cpln-io-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/cpln-io-lifecycle.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.cpln.io/
- group: design
  href: https://artifacts.apis.io/cpln-io/lifecycle/cpln-io-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/cpln-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/cpln-io/errors/cpln-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/cpln-io-problem-types.yml
- group: design
  href: https://artifacts.apis.io/cpln-io/conformance/cpln-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/cpln-io-conformance.yml
- group: other
  href: https://artifacts.apis.io/cpln-io/overlays/cpln-io-core-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/cpln-io-core-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/cpln-io/llms/cpln-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/cpln-io-llms.txt
- group: other
  href: https://artifacts.apis.io/cpln-io/a2a/cpln-io-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/cpln-io-a2a.yml
- group: build
  href: https://artifacts.apis.io/cpln-io/mcp/cpln-io-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/cpln-io-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/cpln-io/mcp/cpln-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/cpln-io-mcp.yml
- group: agent
  href: https://artifacts.apis.io/cpln-io/well-known/cpln-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/cpln-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/cpln-io/hosts/cpln-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/cpln-io-hosts.yml
- group: other
  href: https://artifacts.apis.io/cpln-io/vendors/cpln-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/cpln-io-vendors.yml
- group: build
  href: https://artifacts.apis.io/cpln-io/packages/cpln-io-packages.yml
  title: ''
  type: SDKs
  url: packages/cpln-io-packages.yml
- group: build
  href: https://artifacts.apis.io/cpln-io/packages/cpln-io-packages.yml
  title: ''
  type: Packages
  url: packages/cpln-io-packages.yml
- group: auth
  href: https://artifacts.apis.io/cpln-io/security/cpln-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/cpln-io-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/cpln-io/authentication/cpln-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/cpln-io-authentication.yml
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
  url: https://docs.controlplane.com/api-reference/api
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.controlplane.com/quickstart/overview
- group: commercial
  title: ''
  type: Pricing
  url: https://controlplane.com/pricing
- group: start
  title: ''
  type: SignUp
  url: https://console.cpln.io/signup
- group: start
  title: ''
  type: Login
  url: https://console.cpln.io/signin
- group: start
  title: ''
  type: Console
  url: https://console.cpln.io/
- group: company
  title: ''
  type: Blog
  url: https://controlplane.com/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/controlplane-com
- group: operate
  title: ''
  type: Support
  url: https://controlplane.com/contactus
- group: operate
  title: ''
  type: FAQ
  url: https://controlplane.com/faq
- group: commercial
  title: ''
  type: TermsOfService
  url: https://controlplane.com/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://controlplane.com/privacy-policy
- group: operate
  title: ''
  type: ChangeLog
  url: https://docs.controlplane.com/releases
- group: company
  title: ''
  type: Partners
  url: https://controlplane.com/partners
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/control-plane-corporation
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/@controlplanecorporation
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://controlplane.com/privacy-policy
created: '2026-12-24'
description: Control Plane (Control Plane Corporation) runs a global virtual cloud that combines AWS, GCP, Azure, Oracle, neoclouds, bare metal and customer-run Kubernetes clusters into one platform, so containers, virtual machines and AI agents run in every location of a Global Virtual Cloud (GVC). The platform is operated through the Console, the cpln CLI, the Core REST API at api.cpln.io, the Audit API at audit.cpln.io, a billing API, Terraform and Pulumi providers, and a remote MCP server at mcp.cpln.io for AI agents.
image: https://controlplane.com/opengraph-image?ec090d55142bb1df
json_schemas:
- name: AuditCreateResponse
  property_count: 2
  slug: cpln-io-audit-create-response
- name: AuditEvent
  property_count: 10
  slug: cpln-io-audit-event
- name: AuditQueryResponseById
  property_count: 5
  slug: cpln-io-audit-query-response-by-id
- name: AuditQueryResponse
  property_count: 5
  slug: cpln-io-audit-query-response
- name: patch_domain
  property_count: 7
  slug: cpln-io-patch-domain
- name: patch_gvc
  property_count: 7
  slug: cpln-io-patch-gvc
- name: patch_mk8s_cluster
  property_count: 7
  slug: cpln-io-patch-mk8s-cluster
- name: patch_org
  property_count: 7
  slug: cpln-io-patch-org
- name: patch_workload
  property_count: 9
  slug: cpln-io-patch-workload
- name: workload
  property_count: 12
  slug: cpln-io-workload
jsonld:
- class_count: 110
  name: Cpln Io Context
  property_count: 193
  slug: cpln-io-context
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.cpln.io requiring OAuth; 101 tools listed.
  name: Control Plane MCP Server
  slug: control-plane-mcp-server
modified: '2026-12-24'
name: Control Plane
nav: Providers
network: true
overview: 'Control Plane publishes 3 API contracts, indexed on the [APIs.io](https://apis.io/) network as 25 APIs, including Agent API, Auditctx API, Cloudaccount API, and 22 more. Tagged areas include Company, Cloud Infrastructure, Kubernetes, Multi-Cloud, and Containers.


  The Control Plane catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Control Plane''s developer surface includes CLI, changelog, authentication, documentation, API reference, getting-started guide, pricing, and 46 more developer resources.'
plans:
- name: Control Plane Plans Pricing
  plan_count: 17
  slug: cpln-io-plans-pricing
random_paper: 10
rate_limits:
- limit_count: 3
  name: Control Plane Rate Limits
  slug: cpln-io-rate-limits
rules:
- authorship: generated
  effective_rule_count: 93
  extends:
  - spectral:oas
  name: Control Plane API Rules
  rule_count: 52
  severity_counts:
    error: 43
    hint: 0
    info: 1
    warn: 8
  slug: cpln-io-rules
scopes:
- name: Control Plane Scopes
  scope_count: 2
  slug: cpln-io-scopes
  summary_line: 2 scopes
score:
  band: exemplar
  composite: 68.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 5.01
      facet: regulatory
      mean: 15.1
      score: 48.5
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 64.32
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 68.62
  coverage:
    artifact_dirs: 30
    catalog_earned: 89.8
    catalog_earned_first_party: 24.0
    catalog_gap: 25.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 74.5
    contract_governance: 35.6
    contract_quality: 50.5
    developer_ergonomics: 71.5
    discoverability: 80.0
    operational_transparency: 78.6
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 11
      marker_coverage: 91.3
      total: 23
    mcp: first-party
    skills: derived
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
    score: 48.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Control Plane Authentication
  slug: cpln-io-authentication
  summary_line: apiKey/http · 2 schemes
- kind: domain-security
  name: Control Plane Domain Security
  slug: cpln-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Control Plane Vulnerability Disclosure
  slug: cpln-io-vulnerability-disclosure
  summary_line: contact published
- kind: trust-center
  name: Control Plane Trust Center
  slug: cpln-io-trust-center
  summary_line: PCI DSS Level 1, SOC 2 Type II, HIPAA
skill_count: 3
skills:
- name: cpln-io-deploy-workload
  slug: cpln-io-deploy-workload
  url: https://artifacts.apis.io/cpln-io/skills/cpln-io-deploy-workload.md
- name: cpln-io-query-audit-trail
  slug: cpln-io-query-audit-trail
  url: https://artifacts.apis.io/cpln-io/skills/cpln-io-query-audit-trail.md
- name: cpln-io-run-sandbox-session
  slug: cpln-io-run-sandbox-session
  url: https://artifacts.apis.io/cpln-io/skills/cpln-io-run-sandbox-session.md
slug: cpln-io
tags:
- Company
- Cloud Infrastructure
- Kubernetes
- Multi-Cloud
- Containers
- Platform-as-a-Service
- MCP
- AI Agents
website: https://controlplane.com/
---
