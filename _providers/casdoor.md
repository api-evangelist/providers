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
    mcp_server: documented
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
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 24.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 13
  human_in_the_loop: 0
  name: Casdoor Agentic Access
  operation_count: 24
  slug: casdoor-agentic-access
  summary_line: 24 operations · 13 acting
api_count: 1
apis:
- description: The Casdoor REST API provides programmatic access to the IAM platform's core resources including users, organizations, applications, roles, groups, permissions, identity providers, tokens, sessions, c
  name: Casdoor REST API
  slug: casdoor-rest-api
- description: Casdoor implements an OAuth 2.0 authorization server and OpenID Connect identity provider, exposing the standard authorization, token, userinfo, revocation, introspection, JWKS, and OIDC discovery end
  name: Casdoor OAuth 2.0 / OIDC Provider
  slug: casdoor-oauth-oidc
- description: SAML 2.0 identity provider endpoints in Casdoor that issue SAML assertions to enterprise service providers, supporting SSO scenarios for legacy and enterprise SaaS applications via standard SAML metad
  name: Casdoor SAML 2.0 Identity Provider
  slug: casdoor-saml
- description: Casdoor exposes a CAS (Central Authentication Service) server compatible with CAS protocol versions 1.0, 2.0, and 3.0, providing single sign-on to applications that integrate via the CAS ticket-valida
  name: Casdoor CAS Server
  slug: casdoor-cas
- description: Casdoor provides an LDAP server interface so that legacy applications and infrastructure components requiring LDAP authentication can bind against Casdoor users and groups, and a sync engine that impo
  name: Casdoor LDAP Server
  slug: casdoor-ldap
- description: SCIM 2.0 (System for Cross-domain Identity Management) endpoints for automated user and group provisioning between Casdoor and downstream identity-aware systems.
  name: Casdoor SCIM 2.0 API
  slug: casdoor-scim
- description: Casdoor's MCP (Model Context Protocol) gateway and A2A (Agent-to-Agent) protocol surface, designed to broker authentication and authorization for AI agents and MCP-aware tooling using Casdoor as the i
  name: Casdoor MCP Gateway
  slug: casdoor-mcp-gateway
- description: Outbound webhook events that notify external systems of identity events such as user signup, login, logout, profile changes, password resets, and MFA enrollments.
  name: Casdoor Webhooks
  slug: casdoor-webhooks
- baseURL: https://door.casdoor.com
  baseurl_source: declared
  description: OAuth/OIDC client applications
  name: Casdoor Applications API
  slug: casdoor-applications-api
- baseURL: https://door.casdoor.com
  baseurl_source: declared
  description: Login, callback, and device authorization
  name: Casdoor Authentication API
  slug: casdoor-authentication-api
- baseURL: https://door.casdoor.com
  baseurl_source: declared
  conformant_ops: 0
  description: OpenID Connect discovery and JWKS endpoints
  name: Casdoor OIDC API
  slug: casdoor-oidc-api
- baseURL: https://door.casdoor.com
  baseurl_source: declared
  description: Multi-tenant organization management
  name: Casdoor Organizations API
  slug: casdoor-organizations-api
- baseURL: https://door.casdoor.com
  baseurl_source: declared
  description: Casbin policy enforcement
  name: Casdoor Permissions API
  slug: casdoor-permissions-api
- baseURL: https://door.casdoor.com
  baseurl_source: declared
  description: Role-based access control
  name: Casdoor Roles API
  slug: casdoor-roles-api
- baseURL: https://door.casdoor.com
  baseurl_source: declared
  conformant_ops: 0
  description: User CRUD and credential operations
  name: Casdoor Users API
  slug: casdoor-users-api
artifact_total: 75
collections:
- collection_type: open
  name: Casdoor REST Applications API
  slug: open-casdoor-applications-api
- collection_type: open
  name: Casdoor REST Applications Authentication API
  slug: open-casdoor-authentication-api
- collection_type: open
  name: Casdoor REST Applications OIDC API
  slug: open-casdoor-oidc-api
- collection_type: open
  name: Casdoor REST Applications Organizations API
  slug: open-casdoor-organizations-api
- collection_type: open
  name: Casdoor REST Applications Permissions API
  slug: open-casdoor-permissions-api
- collection_type: open
  name: Casdoor REST Applications Roles API
  slug: open-casdoor-roles-api
- collection_type: open
  name: Casdoor REST Applications Users API
  slug: open-casdoor-users-api
- collection_type: open
  name: Casdoor REST API
  slug: open-casdoor
common:
- group: commercial
  href: https://artifacts.apis.io/casdoor/plans/casdoor-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/casdoor-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/casdoor/rate-limits/casdoor-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/casdoor-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/casdoor/finops/casdoor-finops.yml
  title: ''
  type: FinOps
  url: finops/casdoor-finops.yml
- group: other
  href: https://artifacts.apis.io/casdoor/capabilities/casdoor-capability-edges.yml
  title: Casdoor Business Capability Map
  type: CapabilityMap
  url: capabilities/casdoor-capability-edges.yml
- group: operate
  title: ''
  type: Releases
  url: https://github.com/casdoor/casdoor/releases
- group: auth
  title: ''
  type: SecurityPolicy
  url: https://github.com/casdoor/casdoor/blob/master/SECURITY.md
- group: agent
  href: https://artifacts.apis.io/casdoor/agentic-access/casdoor-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/casdoor-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/casdoor/security/casdoor-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/casdoor-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/casdoor/authentication/casdoor-authentication.yml
  title: ''
  type: Authentication
  url: authentication/casdoor-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://casdoor.org
- group: docs
  title: ''
  type: Documentation
  url: https://casdoor.ai/docs/overview
- group: start
  title: ''
  type: GettingStarted
  url: https://casdoor.ai/docs/basic/server-installation
- group: auth
  title: ''
  type: Authentication
  url: https://casdoor.ai/docs/basic/core-concepts
- group: docs
  title: ''
  type: Swagger
  url: https://door.casdoor.com/swagger/
- group: build
  title: ''
  type: GitHub
  url: https://github.com/casdoor/casdoor
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/casdoor
- group: build
  title: ''
  type: SourceCode
  url: https://github.com/casdoor/casdoor
- group: operate
  title: ''
  type: IssueTracker
  url: https://github.com/casdoor/casdoor/issues
- group: company
  title: ''
  type: Blog
  url: https://casdoor.org/blog
- group: operate
  title: ''
  type: Community
  url: https://casdoor.ai/docs/community/forum
- group: operate
  title: ''
  type: Discord
  url: https://discord.gg/5rPsrAzK7S
- group: commercial
  title: ''
  type: License
  url: https://github.com/casdoor/casdoor/blob/master/LICENSE
- group: other
  title: ''
  type: DockerHub
  url: https://hub.docker.com/r/casbin/casdoor
- group: start
  title: ''
  type: Demo
  url: https://door.casdoor.com
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://casdoor.org/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://casdoor.com/pricing
- group: agent
  title: MCP Server
  type: MCPServer
  url: https://github.com/casdoor/public-mcp-server-registry
- group: commercial
  href: https://artifacts.apis.io/casdoor/terms/casdoor-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/casdoor-terms-of-service.yml
- group: commercial
  href: https://artifacts.apis.io/casdoor/data-license/casdoor-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/casdoor-data-license.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/casdoor/incubator-release-assistant
created: '2026-03-25'
description: Casdoor is an open-source, AI-first identity and access management (IAM) and MCP gateway authentication server with a web UI. Built in Go (Beego) with a React frontend, Casdoor supports OAuth 2.0, OIDC, SAML 2.0, CAS, LDAP, Kerberos/SPNEGO, WebAuthn / Passkeys, TOTP / MFA, SCIM 2.0 provisioning, social login, multi-tenant organizations, role-based access control, and an MCP Gateway plus A2A Protocol for agent-to-agent communication. The platform exposes a RESTful API documented via Swagger and ships SDKs for Go, Java, Python, Node.js, C#, C++, PHP, Ruby, JavaScript, Lua, and Haskell. Released under the Apache License 2.0.
features:
- name: OAuth 2.0 Server
- name: OIDC Provider
- name: SAML 2.0 IdP
- name: CAS Server
- name: LDAP Server
- name: SCIM 2.0 Provisioning
- name: WebAuthn / Passkeys
- name: TOTP MFA
- name: Face ID Biometrics
- name: Social Login
- name: RBAC
- name: ABAC
- name: ACL
- name: Multi-Tenancy
- name: Organizations
- name: Audit Logs
- name: Webhooks
- name: Identity Provider Federation
- name: MCP Gateway
- name: A2A Protocol
- name: Self-Hosted
- name: Apache 2.0 License
finops:
- has_sources: false
  method: generated
  name: Casdoor Finops
  primary_unit: request
  service_category: API
  slug: casdoor-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/casdoor.png
integrations:
- name: GitHub
- name: Google
- name: Azure AD
- name: WeChat
- name: QQ
- name: MySQL
- name: PostgreSQL
- name: SQL Server
- name: Redis
- name: Beego
- name: React
- name: Casbin
layout: provider
mcp_servers:
- description: ''
  name: MCP Server
  slug: mcp-server
modified: '2026-09-16'
name: Casdoor
nav: Providers
network: true
overview: 'Casdoor publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 15 APIs, including REST API, Applications API, Authentication API, and 12 more. Tagged areas include Authentication, Authorization, Identity and Access Management, Identity, and LDAP.


  The Casdoor catalog on APIs.io includes 1 Spectral governance ruleset.


  Casdoor''s developer surface includes authentication, documentation, getting-started guide, GitHub presence, engineering blog, pricing, and 24 more developer resources.'
plans:
- name: Casdoor Plans Pricing
  plan_count: 3
  slug: casdoor-plans-pricing
random_paper: 27
rate_limits:
- limit_count: 5
  name: Casdoor Rate Limits
  slug: casdoor-rate-limits
rules:
- authorship: generated
  effective_rule_count: 103
  extends:
  - spectral:oas
  name: Casdoor API Rules
  rule_count: 62
  severity_counts:
    error: 57
    hint: 0
    info: 2
    warn: 3
  slug: casdoor-rules
score:
  band: thin
  composite: 28.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.44
      facet: regulatory
      mean: 15.1
      score: 12.2
      weight: 0.15
    - against: base
      contribution: 3.4
      facet: open_source
      score: 60.0
      weight: 0.1
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 26.02
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 28.28
  coverage:
    artifact_dirs: 19
    catalog_earned: 42.5
    catalog_earned_first_party: 0.0
    catalog_gap: 72.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 21.3
    contract_governance: 13.6
    contract_quality: 0.0
    developer_ergonomics: 45.8
    discoverability: 63.3
    operational_transparency: 35.7
  open_source:
    applies: true
    score: 60.0
  previous_composite: 28.3
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 7
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 12.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/casdoor/casdoor-2026-06-20T174037.png
security:
- kind: authentication
  name: Casdoor Authentication
  slug: casdoor-authentication
  summary_line: http · 2 schemes
- kind: domain-security
  name: Casdoor Domain Security
  slug: casdoor-domain-security
  summary_line: TLSv1.3 · HSTS
slug: casdoor
tags:
- Authentication
- Authorization
- Identity and Access Management
- Identity
- LDAP
- MCP
- MFA
- OAuth
- OpenID Connect
- Open Source
- Passkeys
- SAML
- SCIM
- SSO
- WebAuthn
- Identity Federation
use_cases:
- name: Single Sign-On
- name: Customer Identity (CIAM)
- name: Workforce Identity
- name: Passwordless Login
- name: Multi-Factor Authentication
- name: Enterprise SSO via SAML
- name: API Authorization
- name: Identity Provider for AI Agents
- name: User Provisioning Automation
- name: Self-Hosted Auth Server
website: https://casdoor.org
---
