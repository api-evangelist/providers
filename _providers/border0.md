---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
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
    cli: three_quarters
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
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: mostly
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 25.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 53
  human_in_the_loop: 4
  name: Border0 Agentic Access
  operation_count: 89
  slug: border0-agentic-access
  summary_line: 89 operations · 53 acting · 4 human-in-the-loop
api_count: 1
apis:
- baseURL: https://api.border0.com/api/v1
  baseurl_source: declared
  description: The Audit Actions API from Border0 — 2 operation(s) for audit actions.
  name: Border0 Audit Actions API
  phrasing_intents:
  - id: get_audit-actions-actors
    intent: List actors in an organization
    question: Who are the actors recorded in my organization's audit actions?
  - id: get_audit-actions
    intent: Search audit actions
    question: Who logged in to a resource in my organization?
  phrasing_ops: 2
  slug: border0-audit-actions-api
- baseURL: https://api.border0.com/api/v1
  baseurl_source: declared
  description: The Client API from Border0 — 6 operation(s) for client.
  name: Border0 Client API
  phrasing_intents:
  - id: get_client-auth-org-slug
    intent: Authenticate a client against an organization
    question: How does a client authenticate against an organization email address?
  - id: get_client-cda-get-token
    intent: Exchange a device authorization code for a client token
    question: How do I get a client token from a device authorization code?
  - id: get_client-resources
    intent: List the sockets a client can access
    question: Which sockets can this client currently access?
  - id: post_client-ai-assistants-database
    intent: Generate SQL from a question and database schemas
    question: Can an AI assistant write a SQL query from a natural language question?
  - id: post_client-cda-authorize
    intent: Authorize a device authorization code
    question: How do I authorize a device that is waiting for a code?
  - id: post_client-device-authorizations
    intent: Start a device authorization flow
    question: How do I start a device authorization flow for a new device?
  phrasing_ops: 6
  slug: border0-client-api
- baseURL: https://api.border0.com/api/v1
  baseurl_source: declared
  description: The Connect API from Border0 — 1 operation(s) for connect.
  name: Border0 Connect API
  phrasing_intents:
  - id: get_connect
    intent: List connected sockets
    question: Which sockets are currently connected to my Border0 organization?
  - id: post_connect
    intent: Create a socket connection
    question: How do I add a new socket connection to my organization?
  phrasing_ops: 2
  slug: border0-connect-api
- baseURL: https://api.border0.com/api/v1
  baseurl_source: declared
  description: The Login API from Border0 — 2 operation(s) for login.
  name: Border0 Login API
  phrasing_intents:
  - id: post_login-refresh
    intent: Refresh a user's API token
    question: How do I get a new API token after mine expired?
  - id: post_login
    intent: Log in to Border0
    question: How do I sign in to Border0 with my email and password?
  phrasing_ops: 2
  slug: border0-login-api
- baseURL: https://api.border0.com/api/v1
  baseurl_source: declared
  description: The Mtls-Ca API from Border0 — 3 operation(s) for mtls-ca.
  name: Border0 Mtls-Ca API
  phrasing_intents:
  - id: get_mtls-ca-socket-socket-dnsname-auth
    intent: Get a CA JWT for a socket
    question: How do I get a certificate authority JWT to authenticate to a socket?
  - id: post_mtls-ca-socket-socket-dnsname-csr
    intent: Sign a certificate signing request for a socket
    question: How do I sign a CSR for a socket with the certificate authority?
  - id: post_mtls-ca-socket-socket-dnsname-ssh
    intent: Sign an SSH certificate for a socket
    question: How do I get an SSH certificate for a socket?
  phrasing_ops: 3
  slug: border0-mtls-ca-api
- baseURL: https://api.border0.com/api/v1
  baseurl_source: declared
  description: The Organization API from Border0 — 4 operation(s) for organization.
  name: Border0 Organization API
  phrasing_intents:
  - id: delete_organization-identity-provider-name
    intent: Remove a custom identity provider
    question: How do I remove a custom identity provider from my organization?
  - id: get_organization-identity-provider-name
    intent: Get a custom identity provider
    question: How do I look up one custom identity provider by name?
  - id: get_organization-identity-providers
    intent: List identity providers
    question: Which identity providers are configured in my organization?
  - id: patch_organization-identity-provider
    intent: Update a custom identity provider
    question: How do I rename an existing custom identity provider?
  - id: post_organization-identity-provider
    intent: Add a custom identity provider
    question: How do I add a custom SAML or OIDC identity provider to my organization?
  - id: put_organization-identity-provider-status
    intent: Enable or disable an identity provider
    question: How do I turn off an identity provider so users can no longer sign in through it?
  phrasing_ops: 6
  slug: border0-organization-api
- baseURL: https://api.border0.com/api/v1
  baseurl_source: declared
  description: The Organizations API from Border0 — 15 operation(s) for organizations.
  name: Border0 Organizations API
  phrasing_intents:
  - id: delete_organizations-customdomains
    intent: Remove a custom domain
    question: How do I remove a custom domain from the organization?
  - id: get_organizations-customdomains
    intent: List custom domains
    question: Which custom domains are configured for my organization?
  - id: post_organizations-customdomains
    intent: Add a custom domain
    question: How do I add a new custom domain for my organization?
  - id: put_organizations-customdomains
    intent: Set the default custom domain
    question: How do I make one custom domain the default for the organization?
  - id: delete_organizations-iam-service-accounts-name-tokens-token-id
    intent: Revoke a service account token
    question: How do I revoke a token issued to a service account?
  - id: delete_organizations-iam-service-accounts-name
    intent: Delete a service account
    question: How do I delete a service account?
  - id: get_organizations-iam-service-accounts-name
    intent: Get a service account
    question: What role and status does a particular service account have?
  - id: put_organizations-iam-service-accounts-name
    intent: Update a service account
    question: How do I deactivate a service account?
  phrasing_ops: 29
  slug: border0-organizations-api
- baseURL: https://api.border0.com/api/v1
  baseurl_source: declared
  description: The Policies API from Border0 — 2 operation(s) for policies.
  name: Border0 Policies API
  phrasing_intents:
  - id: get_policies-find
    intent: Find a policy by name
    question: How do I find a policy by its name?
  - id: get_policies
    intent: List policies
    question: Which policies are defined in my organization?
  - id: post_policies
    intent: Create a policy and attach sockets
    question: How do I create a new policy and attach sockets to it?
  phrasing_ops: 3
  slug: border0-policies-api
- baseURL: https://api.border0.com/api/v1
  baseurl_source: declared
  description: The Policy API from Border0 — 1 operation(s) for policy.
  name: Border0 Policy API
  phrasing_intents:
  - id: delete_policy-uuid
    intent: Delete a policy
    question: How do I delete a policy?
  - id: get_policy-uuid
    intent: Get a policy
    question: How do I read the rules of one policy?
  - id: put_policy-uuid
    intent: Update a policy's rules
    question: How do I change the rules of a policy?
  phrasing_ops: 3
  slug: border0-policy-api
- baseURL: https://api.border0.com/api/v1
  baseurl_source: declared
  description: The Session API from Border0 — 3 operation(s) for session.
  name: Border0 Session API
  phrasing_intents:
  - id: get_session-socket-id-session-id-session-log
    intent: Download a session recording
    question: How do I download the recorded terminal session for a socket?
  - id: get_session-socket-id-session-id
    intent: Show a session's info
    question: What are the details of a specific session on a socket?
  - id: put_session-socket-id-session-id
    intent: Kill a session on a socket
    question: How do I end a session on a socket remotely?
  - id: get_session-socket-id
    intent: List a socket's sessions
    question: Which sessions have run on a socket?
  phrasing_ops: 4
  slug: border0-session-api
- baseURL: https://api.border0.com/api/v1
  baseurl_source: declared
  description: The Sessions API from Border0 — 2 operation(s) for sessions.
  name: Border0 Sessions API
  phrasing_intents:
  - id: get_sessions-stats-stats-type
    intent: Get session statistics
    question: How many sessions have been established to each socket?
  - id: get_sessions
    intent: List active sessions
    question: Which users are currently connected to my sockets?
  phrasing_ops: 2
  slug: border0-sessions-api
- baseURL: https://api.border0.com/api/v1
  baseurl_source: declared
  description: The Socket API from Border0 — 10 operation(s) for socket.
  name: Border0 Socket API
  slug: border0-socket-api
- baseURL: https://api.border0.com/api/v1
  baseurl_source: declared
  description: The Stats API from Border0 — 2 operation(s) for stats.
  name: Border0 Stats API
  phrasing_intents:
  - id: get_stats-socket-id-bandwidth
    intent: Get a socket's bandwidth by status
    question: How many requests to a socket were blocked versus allowed?
  - id: get_stats-socket-id-requests
    intent: Count a socket's requests by status
    question: How many requests did a socket receive, broken down by status code?
  phrasing_ops: 2
  slug: border0-stats-api
- baseURL: https://api.border0.com/api/v1
  baseurl_source: declared
  description: The User API from Border0 — 4 operation(s) for user.
  name: Border0 User API
  phrasing_intents:
  - id: get_user-confirm-token
    intent: Confirm and activate a new user
    question: How does a new user activate their account with a temporary token?
  - id: get_user-user-id
    intent: Get a user's profile
    question: What name and email are on a user's account?
  - id: put_user-user-id
    intent: Update a user's profile
    question: How do I change a user's name or survey data?
  - id: post_user
    intent: Register a new user
    question: How do I sign up a new user with an invite?
  - id: put_user-password
    intent: Change an authenticated user's password
    question: How do I change my own password?
  phrasing_ops: 5
  slug: border0-user-api
- baseURL: https://api.border0.com/api/v1
  baseurl_source: declared
  description: The Users API from Border0 — 5 operation(s) for users.
  name: Border0 Users API
  phrasing_intents:
  - id: get_users-mfa-setup
    intent: Check my MFA setup status
    question: Is multi-factor authentication set up for my account?
  - id: post_users-mfa-challenge
    intent: Submit an MFA challenge code
    question: How do I confirm a one-time code from my MFA challenge?
  - id: post_users-mfa-confirm
    intent: Confirm MFA setup
    question: How do I finish setting up multi-factor authentication?
  - id: post_users-organizations-switch
    intent: Switch to another organization
    question: How do I switch my account to a different organization?
  - id: put_users-mfa-disabled
    intent: Disable multi-factor authentication
    question: How do I turn off MFA for my account?
  phrasing_ops: 5
  slug: border0-users-api
artifact_total: 38
collections:
- collection_type: open
  name: Border0 Audit Actions API
  slug: open-border0-audit-actions-api
- collection_type: open
  name: Border0 Audit Actions Client API
  slug: open-border0-client-api
- collection_type: open
  name: Border0 Audit Actions Connect API
  slug: open-border0-connect-api
- collection_type: open
  name: Border0 Audit Actions Login API
  slug: open-border0-login-api
- collection_type: open
  name: Border0 Audit Actions Mtls-Ca API
  slug: open-border0-mtls-ca-api
- collection_type: open
  name: Border0 Audit Actions Organization API
  slug: open-border0-organization-api
- collection_type: open
  name: Border0 Audit Actions Organizations API
  slug: open-border0-organizations-api
- collection_type: open
  name: Border0 Audit Actions Policies API
  slug: open-border0-policies-api
- collection_type: open
  name: Border0 Audit Actions Policy API
  slug: open-border0-policy-api
- collection_type: open
  name: Border0 Audit Actions Session API
  slug: open-border0-session-api
- collection_type: open
  name: Border0 Audit Actions Sessions API
  slug: open-border0-sessions-api
- collection_type: open
  name: Border0 Audit Actions Socket API
  slug: open-border0-socket-api
- collection_type: open
  name: Border0 Audit Actions Stats API
  slug: open-border0-stats-api
- collection_type: open
  name: Border0 Audit Actions User API
  slug: open-border0-user-api
- collection_type: open
  name: Border0 Audit Actions Users API
  slug: open-border0-users-api
common:
- group: other
  href: https://artifacts.apis.io/border0/capabilities/border0-capability-edges.yml
  title: Border0 Business Capability Map
  type: CapabilityMap
  url: capabilities/border0-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/border0/overlays/border0-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/border0-openapi-overlay.yaml
- group: company
  title: ''
  type: Website
  url: https://www.border0.com
- group: start
  title: ''
  type: DeveloperPortal
  url: https://portal.border0.com
- group: docs
  title: ''
  type: Documentation
  url: https://docs.border0.com
- group: docs
  title: ''
  type: APIReference
  url: https://docs.border0.com/reference
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.border0.com/docs/quick-start-copy
- group: operate
  title: ''
  type: Support
  url: https://docs.border0.com/docs/getting-help
- group: company
  title: ''
  type: Blog
  url: https://www.border0.com/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/borderzero
- group: start
  title: ''
  type: SignUp
  url: https://portal.border0.com/register
- group: start
  title: ''
  type: Login
  url: https://portal.border0.com/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.border0.com/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.border0.com/privacy-policy
- group: operate
  title: ''
  type: StatusPage
  url: https://status.border0.com
- group: operate
  href: https://artifacts.apis.io/border0/changelog/border0-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/border0-changelog.yml
- group: auth
  title: ''
  type: Security
  url: https://docs.border0.com/docs/security-policy
- group: auth
  href: https://artifacts.apis.io/border0/security/border0-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/border0-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/border0/security/border0-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/border0-vulnerability-disclosure.yml
- group: agent
  href: https://artifacts.apis.io/border0/agentic-access/border0-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/border0-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/border0/authentication/border0-authentication.yml
  title: ''
  type: Authentication
  url: authentication/border0-authentication.yml
- group: design
  href: https://artifacts.apis.io/border0/conventions/border0-conventions.yml
  title: ''
  type: Conventions
  url: conventions/border0-conventions.yml
- group: design
  href: https://artifacts.apis.io/border0/conformance/border0-conformance.yml
  title: ''
  type: Conformance
  url: conformance/border0-conformance.yml
- group: design
  href: https://artifacts.apis.io/border0/errors/border0-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/border0-problem-types.yml
- group: design
  href: https://artifacts.apis.io/border0/lifecycle/border0-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/border0-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/border0/data-model/border0-data-model.yml
  title: ''
  type: DataModel
  url: data-model/border0-data-model.yml
- group: build
  href: https://artifacts.apis.io/border0/packages/border0-packages.yml
  title: ''
  type: Packages
  url: packages/border0-packages.yml
- group: build
  href: https://artifacts.apis.io/border0/packages/border0-packages.yml
  title: ''
  type: SDKs
  url: packages/border0-packages.yml
- group: build
  href: https://artifacts.apis.io/border0/cli/border0-cli.yml
  title: ''
  type: CLI
  url: cli/border0-cli.yml
- group: agent
  href: https://artifacts.apis.io/border0/mcp/border0-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/border0-mcp.yml
- group: agent
  href: https://artifacts.apis.io/border0/llms/border0-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/border0-llms.txt
- group: agent
  href: https://artifacts.apis.io/border0/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: commercial
  href: https://artifacts.apis.io/border0/terms/border0-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/border0-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/border0/privacy/border0-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/border0-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/border0/eligibility/border0-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/border0-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/border0/data-license/border0-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/border0-data-license.yml
created: '2026-07-17'
description: Border0 is an identity-aware Zero Trust network access platform for securing access to infrastructure — SSH and RDP servers, PostgreSQL/MySQL/MSSQL/MongoDB/Elasticsearch databases, Kubernetes clusters, AWS consoles and S3 buckets, and any internal HTTP or TCP service. Instead of VPNs and shared credentials, Border0 publishes each resource as a policy-gated "socket," authenticates users through their existing SSO/identity provider, and records every session for audit. Its REST admin API (api.border0.com/api/v1) manages sockets, access policies, connectors, organizations, identity providers, service accounts, tokens, sessions, and audit logs, and is complemented by an official Go SDK, a Terraform provider, a CLI, and GitHub Actions. Border0 was acquired by Tailscale in March 2026.
image: https://cdn.prod.website-files.com/6329655518c5f56d63ac0eb8/673ac517dcc68218bae5a42d_img-border0-opengraph.png
layout: provider
modified: '2026-07-18'
name: Border0
nav: Providers
network: true
overview: 'Border0 publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 15 APIs, including Audit Actions API, Client API, Connect API, and 12 more. Tagged areas include Zero Trust, Network Access, Security, Identity and Access Management, and Infrastructure.


  The Border0 catalog on APIs.io includes 1 Spectral governance ruleset.


  Border0''s developer surface includes documentation, API reference, getting-started guide, support, engineering blog, signup flow, changelog, and 29 more developer resources.'
random_paper: 6
rules:
- authorship: generated
  effective_rule_count: 101
  extends:
  - spectral:oas
  name: Border0 API Rules
  rule_count: 60
  severity_counts:
    error: 46
    hint: 0
    info: 4
    warn: 10
  slug: border0-rules
score:
  band: developing
  composite: 50.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.37
      facet: regulatory
      mean: 15.1
      score: 30.9
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 49.2
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 50.87
  coverage:
    artifact_dirs: 35
    catalog_earned: 41.5
    catalog_earned_first_party: 0.0
    catalog_gap: 73.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 40.4
    contract_governance: 18.2
    contract_quality: 53.8
    developer_ergonomics: 59.9
    discoverability: 73.2
    operational_transparency: 47.6
  previous_composite: 50.9
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 15
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 30.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/border0/border0-2026-07-25T203633.png
security:
- kind: authentication
  name: Border0 Authentication
  slug: border0-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Border0 Domain Security
  slug: border0-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Border0 Vulnerability Disclosure
  slug: border0-vulnerability-disclosure
  summary_line: Hackerone · contact published
skill_count: 3
skills:
- name: Audit Border0 sessions and access activity
  slug: border0-audit-sessions
  url: https://artifacts.apis.io/border0/skills/border0-audit-sessions.md
- name: Create a Border0 socket and attach an access policy
  slug: border0-create-socket-and-policy
  url: https://artifacts.apis.io/border0/skills/border0-create-socket-and-policy.md
- name: Provision a Border0 service account for automation
  slug: border0-provision-service-account
  url: https://artifacts.apis.io/border0/skills/border0-provision-service-account.md
slug: border0
tags:
- Zero Trust
- Network Access
- Security
- Identity and Access Management
- Infrastructure
- VPN
- SSH
- Database
- Kubernetes
- Company
website: https://www.border0.com
---
