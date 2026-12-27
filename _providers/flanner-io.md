---
access_model:
  confidence: medium
  label: Freemium
  onboarding: unknown
  pricing: freemium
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
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: half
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
    mcp_server: documented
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
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 31.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 29
  human_in_the_loop: 2
  name: Flanner Agentic Access
  operation_count: 44
  slug: flanner-io-agentic-access
  summary_line: 44 operations · 29 acting · 2 human-in-the-loop
api_count: 2
apis:
- description: A local stdio MCP server (flanner-mcp) installed with the flanner Python package and registered with Claude Code, Codex and Claude Desktop by flanner init. Its tools cover projects, versioned plan fil
  name: Flanner MCP Server
  slug: flanner-mcp-server
- baseURL: https://api.flanner.io
  baseurl_source: declared
  description: The Audit API from Flanner, for audit.
  name: Flanner Audit API
  slug: flanner-io-audit-api
- baseURL: https://api.flanner.io
  baseurl_source: declared
  description: The Auth API from Flanner, for auth.
  name: Flanner Auth API
  slug: flanner-io-auth-api
- baseURL: https://api.flanner.io
  baseurl_source: declared
  description: The Billing API from Flanner, for billing.
  name: Flanner Billing API
  slug: flanner-io-billing-api
- baseURL: https://api.flanner.io
  baseurl_source: declared
  description: The Devices API from Flanner, for devices.
  name: Flanner Devices API
  slug: flanner-io-devices-api
- baseURL: https://api.flanner.io
  baseurl_source: declared
  description: The Entitlements API from Flanner, for entitlements.
  name: Flanner Entitlements API
  slug: flanner-io-entitlements-api
- baseURL: https://api.flanner.io
  baseurl_source: declared
  description: The Flanner Control Plane API from Flanner, for flanner control plane.
  name: Flanner Flanner Control Plane API
  slug: flanner-io-flanner-control-plane-api
- baseURL: https://api.flanner.io
  baseurl_source: declared
  description: The Health API from Flanner, for health.
  name: Flanner Health API
  slug: flanner-io-health-api
- baseURL: https://api.flanner.io
  baseurl_source: declared
  description: The Invitations API from Flanner, for invitations.
  name: Flanner Invitations API
  slug: flanner-io-invitations-api
- baseURL: https://api.flanner.io
  baseurl_source: declared
  description: The Members API from Flanner, for members.
  name: Flanner Members API
  slug: flanner-io-members-api
- baseURL: https://api.flanner.io
  baseurl_source: declared
  description: The Privacy API from Flanner, for privacy.
  name: Flanner Privacy API
  slug: flanner-io-privacy-api
- baseURL: https://api.flanner.io
  baseurl_source: declared
  description: The Relay API from Flanner, for relay.
  name: Flanner Relay API
  slug: flanner-io-relay-api
- baseURL: https://api.flanner.io
  baseurl_source: declared
  description: The Sign In API from Flanner, for sign in.
  name: Flanner Sign In API
  slug: flanner-io-sign-in-api
- baseURL: https://api.flanner.io
  baseurl_source: declared
  description: The Sign Out API from Flanner, for sign out.
  name: Flanner Sign Out API
  slug: flanner-io-sign-out-api
- baseURL: https://api.flanner.io
  baseurl_source: declared
  description: The Workspaces API from Flanner, for workspaces.
  name: Flanner Workspaces API
  slug: flanner-io-workspaces-api
- baseURL: https://api.flanner.io
  baseurl_source: declared
  description: The Signup API from Flanner, for signup.
  name: Flanner Signup API
  slug: flanner-io-signup-api
artifact_total: 32
common:
- group: agent
  href: https://artifacts.apis.io/flanner-io/agentic-access/flanner-io-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/flanner-io-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/flanner-io/plans/flanner-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/flanner-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/flanner-io/rules/flanner-io-rules.yml
  title: ''
  type: Spectral
  url: rules/flanner-io-rules.yml
- group: design
  href: https://artifacts.apis.io/flanner-io/json-ld/flanner-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/flanner-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/flanner-io/vocabulary/flanner-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/flanner-io-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/flanner-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/flanner-io/data-model/flanner-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/flanner-io-data-model.yml
- group: build
  href: https://artifacts.apis.io/flanner-io/cli/flanner-io-cli.yml
  title: ''
  type: CLI
  url: cli/flanner-io-cli.yml
- group: operate
  href: https://artifacts.apis.io/flanner-io/changelog/flanner-io-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/flanner-io-changelog.yml
- group: design
  href: https://artifacts.apis.io/flanner-io/conventions/flanner-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/flanner-io-conventions.yml
- group: auth
  href: https://artifacts.apis.io/flanner-io/security/flanner-io-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/flanner-io-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/flanner-io/authentication/flanner-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/flanner-io-authentication.yml
- group: design
  href: https://artifacts.apis.io/flanner-io/lifecycle/flanner-io-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/flanner-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/flanner-io/errors/flanner-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/flanner-io-problem-types.yml
- group: design
  href: https://artifacts.apis.io/flanner-io/conformance/flanner-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/flanner-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/flanner-io/llms/flanner-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/flanner-io-llms.txt
- group: build
  href: https://artifacts.apis.io/flanner-io/mcp/flanner-io-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/flanner-io-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/flanner-io/mcp/flanner-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/flanner-io-mcp.yml
- group: other
  href: https://artifacts.apis.io/flanner-io/hosts/flanner-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/flanner-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/flanner-io/integrations/flanner-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/flanner-io-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/flanner-io/vendors/flanner-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/flanner-io-vendors.yml
- group: build
  href: https://artifacts.apis.io/flanner-io/packages/flanner-io-packages.yml
  title: ''
  type: SDKs
  url: packages/flanner-io-packages.yml
- group: build
  href: https://artifacts.apis.io/flanner-io/packages/flanner-io-packages.yml
  title: ''
  type: Packages
  url: packages/flanner-io-packages.yml
- group: auth
  title: ''
  type: Security
  url: https://flanner.io/security
- group: auth
  href: https://artifacts.apis.io/flanner-io/security/flanner-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/flanner-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://flanner.io/
- group: docs
  title: ''
  type: Documentation
  url: https://flanner.io/docs
- group: start
  title: ''
  type: GettingStarted
  url: https://flanner.io/docs
- group: company
  title: ''
  type: Blog
  url: https://flanner.io/blog
- group: operate
  title: ''
  type: ChangeLog
  url: https://github.com/elandlabs/flanner/releases
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/elandlabs
- group: build
  title: ''
  type: SourceCode
  url: https://github.com/elandlabs/flanner
- group: start
  title: ''
  type: Login
  url: https://app.flanner.io/sign-in
- group: start
  title: ''
  type: SignUp
  url: https://app.flanner.io/sign-up?plan=team
- group: commercial
  title: ''
  type: Pricing
  url: https://flanner.io/pricing
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://flanner.io/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://flanner.io/terms
- group: operate
  title: ''
  type: Support
  url: https://flanner.io/support
- group: operate
  title: ''
  type: FAQ
  url: https://flanner.io/faq
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://flanner.io/privacy
- group: other
  title: ''
  type: Subprocessors
  url: https://flanner.io/privacy
created: '2026-12-25'
description: Flanner (flanner.io, built by Eland Labs) is a free, MIT-licensed open-source CLI and local MCP server that versions the plan files Claude Code and Codex write, checks each plan's freshness against git history, and adds project memory, skill diagnostics and Flanner Curb, a local audit of what coding agents can reach. Flanner Mesh is the paid hosted tier that syncs plans, shared memory, skills and teammate messages directly between a team's devices; its control plane manages accounts, devices, workspace membership and billing and never holds plan content.
image: https://flanner.io/opengraph-image?e3f2fdec9949cb25
json_schemas:
- name: AcceptInvitation
  property_count: 5
  slug: flanner-io-accept-invitation
- name: Body_grant_workspaces_grant_post
  property_count: 4
  slug: flanner-io-body-grant-workspaces-grant-post
- name: Body_sign_up_complete_sign_up_team_post
  property_count: 2
  slug: flanner-io-body-sign-up-complete-sign-up-team-post
- name: CompleteSignUp
  property_count: 2
  slug: flanner-io-complete-sign-up
- name: EnrollDevice
  property_count: 4
  slug: flanner-io-enroll-device
- name: RequestSignInLink
  property_count: 2
  slug: flanner-io-request-sign-in-link
jsonld:
- class_count: 20
  name: Flanner Io Context
  property_count: 21
  slug: flanner-io-context
layout: provider
mcp_servers:
- description: MCP server; 45 tools listed.
  name: Flanner MCP server
  slug: flanner
modified: '2026-12-25'
name: Flanner
nav: Providers
network: true
overview: 'Flanner publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 16 APIs, including Audit API, Auth API, Billing API, and 13 more. Tagged areas include Company, AI Agents, MCP, Developer Tools, and Command Line Interface.


  The Flanner catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Flanner''s developer surface includes CLI, changelog, authentication, documentation, getting-started guide, engineering blog, signup flow, and 34 more developer resources.'
plans:
- name: Flanner Plans Pricing
  plan_count: 5
  slug: flanner-io-plans-pricing
random_paper: 3
rate_limits:
- limit_count: 0
  name: Flanner Rate Limits
  slug: flanner-io-rate-limits
rules:
- authorship: generated
  effective_rule_count: 79
  extends:
  - spectral:oas
  name: Flanner API Rules
  rule_count: 38
  severity_counts:
    error: 33
    hint: 0
    info: 1
    warn: 4
  slug: flanner-io-rules
score:
  band: strong
  composite: 57.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.64
      facet: regulatory
      mean: 15.1
      score: 39.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 54.59
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 57.53
  coverage:
    artifact_dirs: 27
    catalog_earned: 69.8
    catalog_earned_first_party: 12.0
    catalog_gap: 45.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 68.0
    developer_ergonomics: 62.8
    discoverability: 63.3
    operational_transparency: 28.6
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 15
    mcp: first-party
    skills: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 39.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Flanner Authentication
  slug: flanner-io-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Flanner Domain Security
  slug: flanner-io-domain-security
  summary_line: TLSv1.3 · HSTS
- kind: vulnerability-disclosure
  name: Flanner Vulnerability Disclosure
  slug: flanner-io-vulnerability-disclosure
  summary_line: contact published
skill_count: 1
skills:
- name: flanner-plan
  slug: flanner-io-flanner-plan
  url: https://artifacts.apis.io/flanner-io/skills/flanner-io-flanner-plan.md
slug: flanner-io
tags:
- Company
- AI Agents
- MCP
- Developer Tools
- Command Line Interface
- Open Source
- Claude Code
- Codex
- Plan Management
website: https://flanner.io/
---
