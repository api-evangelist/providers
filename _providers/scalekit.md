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
    agent_skills: verified
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 56.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 15
  human_in_the_loop: 0
  name: Scalekit Agentic Access
  operation_count: 26
  slug: scalekit-agentic-access
  summary_line: 26 operations · 15 acting
api_count: 1
apis:
- baseURL: https://{environment}.scalekit.com
  baseurl_source: declared
  description: Generate self-service admin portal links.
  name: Scalekit Admin Portal API
  slug: scalekit-admin-portal-api
- baseURL: https://{environment}.scalekit.com
  baseurl_source: declared
  description: OAuth 2.0 client credentials token issuance.
  name: Scalekit Authentication API
  slug: scalekit-authentication-api
- baseURL: https://{environment}.scalekit.com
  baseurl_source: declared
  description: Agent / MCP connected accounts and tool execution.
  name: Scalekit Connected Accounts API
  slug: scalekit-connected-accounts-api
- baseURL: https://{environment}.scalekit.com
  baseurl_source: declared
  description: Enterprise SSO connections (SAML / OIDC).
  name: Scalekit Connections API
  slug: scalekit-connections-api
- baseURL: https://{environment}.scalekit.com
  baseurl_source: declared
  description: SCIM directories and synced directory users and groups.
  name: Scalekit Directories API
  slug: scalekit-directories-api
- baseURL: https://{environment}.scalekit.com
  baseurl_source: declared
  description: Toggle feature settings on an organization.
  name: Scalekit Organization Settings API
  slug: scalekit-organization-settings-api
- baseURL: https://{environment}.scalekit.com
  baseurl_source: declared
  description: Create and manage tenant organizations.
  name: Scalekit Organizations API
  slug: scalekit-organizations-api
- baseURL: https://{environment}.scalekit.com
  baseurl_source: declared
  description: Organization roles and permissions.
  name: Scalekit Roles API
  slug: scalekit-roles-api
- baseURL: https://{environment}.scalekit.com
  baseurl_source: declared
  description: Organization user membership lifecycle and invitations.
  name: Scalekit Users & Memberships API
  slug: scalekit-users-memberships-api
artifact_total: 28
collections:
- collection_type: open
  name: Scalekit Admin Portal API
  slug: open-scalekit-admin-portal-api
- collection_type: open
  name: Scalekit Admin Portal Authentication API
  slug: open-scalekit-authentication-api
- collection_type: open
  name: Scalekit Admin Portal Connected Accounts API
  slug: open-scalekit-connected-accounts-api
- collection_type: open
  name: Scalekit Admin Portal Connections API
  slug: open-scalekit-connections-api
- collection_type: open
  name: Scalekit Admin Portal Directories API
  slug: open-scalekit-directories-api
- collection_type: open
  name: Scalekit Admin Portal Organization Settings API
  slug: open-scalekit-organization-settings-api
- collection_type: open
  name: Scalekit Admin Portal Organizations API
  slug: open-scalekit-organizations-api
- collection_type: open
  name: Scalekit Admin Portal Roles API
  slug: open-scalekit-roles-api
- collection_type: open
  name: Scalekit Admin Portal Users & Memberships API
  slug: open-scalekit-users-memberships-api
- collection_type: open
  name: Scalekit API
  slug: open-scalekit
common:
- group: other
  href: https://artifacts.apis.io/scalekit/capabilities/scalekit-capability-edges.yml
  title: Scalekit Business Capability Map
  type: CapabilityMap
  url: capabilities/scalekit-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/scalekit/agentic-access/scalekit-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/scalekit-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/scalekit/security/scalekit-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/scalekit-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/scalekit/authentication/scalekit-authentication.yml
  title: ''
  type: Authentication
  url: authentication/scalekit-authentication.yml
- group: auth
  href: https://artifacts.apis.io/scalekit/scopes/scalekit-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/scalekit-scopes.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/scalekit-inc
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/scalekit
- group: company
  title: ''
  type: Website
  url: https://www.scalekit.com
- group: docs
  title: ''
  type: Documentation
  url: https://docs.scalekit.com
- group: commercial
  href: https://artifacts.apis.io/scalekit/plans/scalekit-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/scalekit-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/scalekit/rate-limits/scalekit-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/scalekit-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/scalekit/finops/scalekit-finops.yml
  title: ''
  type: FinOps
  url: finops/scalekit-finops.yml
- group: company
  title: ''
  type: Blog
  url: https://www.scalekit.com/blog
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/scalekit-inc/authstack
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/scalekit-inc/openclaw-skill
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/scalekit-inc/claude-auth-skill
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/scalekit-inc/hermes-tools
created: '2026-06-20'
description: Scalekit is the authentication platform for B2B SaaS and AI agents. It provides drop-in enterprise Single Sign-On (SAML/OIDC), SCIM directory provisioning, social login, full-stack user management, machine-to-machine (M2M) auth, and agent / MCP authentication with connected accounts and tool execution - all exposed through a per-environment REST API secured with OAuth 2.0 client credentials.
finops:
- has_sources: true
  method: generated
  name: Scalekit Finops
  primary_unit: ''
  service_category: Identity and Access Management
  slug: scalekit-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/scalekit.png
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.scalekit.com over HTTP.
  name: Scalekit MCP Server
  slug: scalekit
modified: '2026-09-16'
name: Scalekit
nav: Providers
network: true
overview: 'Scalekit publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 9 APIs, including Admin Portal API, Authentication API, Connected Accounts API, and 6 more. Tagged areas include Authentication, SSO, SCIM, Identity, and B2B SaaS.


  The Scalekit catalog on APIs.io includes 1 Spectral governance ruleset.


  Scalekit''s developer surface includes authentication, documentation, engineering blog, and 14 more developer resources.'
plans:
- name: Scalekit Plans Pricing
  plan_count: 5
  slug: scalekit-plans-pricing
random_paper: 8
rate_limits:
- limit_count: 6
  name: Scalekit Rate Limits
  slug: scalekit-rate-limits
rules:
- authorship: generated
  effective_rule_count: 107
  extends:
  - spectral:oas
  name: Scalekit API Rules
  rule_count: 66
  severity_counts:
    error: 63
    hint: 0
    info: 1
    warn: 2
  slug: scalekit-rules
scopes:
- name: Scalekit Scopes
  scope_count: 0
  slug: scalekit-scopes
  summary_line: OAuth 2.0 · no documented scopes
score:
  band: thin
  composite: 33.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.79
      facet: regulatory
      mean: 15.1
      score: 20.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 32.92
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 33.01
  coverage:
    artifact_dirs: 19
    catalog_earned: 47.5
    catalog_earned_first_party: 0.0
    catalog_gap: 67.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 13.6
    contract_quality: 53.7
    developer_ergonomics: 37.7
    discoverability: 75.0
    operational_transparency: 11.9
  previous_composite: 33.0
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 9
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 20.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/scalekit/scalekit-2026-06-20T193503.png
security:
- kind: authentication
  name: Scalekit Authentication
  slug: scalekit-authentication
  summary_line: http/oauth2 · 2 schemes
- kind: domain-security
  name: Scalekit Domain Security
  slug: scalekit-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: scalekit
tags:
- Authentication
- SSO
- SCIM
- Identity
- B2B SaaS
- Agent Auth
- Identity Federation
website: https://www.scalekit.com
---
