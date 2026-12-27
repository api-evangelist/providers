---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Freemium (free trial) · Self-serve signup
  onboarding: self-serve
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - security
  trial: true
  try_now: true
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: verified
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: negotiable
    cli: na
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
    openapi_examples: verified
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
  score: 34.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 13
  human_in_the_loop: 0
  name: Bitwarden Agentic Access
  operation_count: 24
  slug: bitwarden-agentic-access
  summary_line: 24 operations · 13 acting
api_count: 1
apis:
- description: OAuth2 / OpenID Connect token endpoint that issues bearer tokens for the Public API and Vault Management API. Organization API keys use the client_credentials grant with scope api.organization; bearer
  name: Bitwarden Identity API
  slug: identity
- description: 'SCIM 2.0 endpoint for directory-driven provisioning of users and groups (used by Okta, Entra ID, OneLogin, JumpCloud, Google Workspace via SCIM). Supports automatic invite, update, and offboard flows '
  name: Bitwarden SCIM API
  slug: scim
- description: Local Bitwarden CLI HTTP API for managing personal vault items, folders, sends, collections, organizations, the generator, and miscellaneous operations. Exposed by the bw CLI in serve mode and intende
  name: Bitwarden Vault Management API
  slug: vault-management
- description: Secrets Manager API for storing and retrieving application secrets and managing projects, service accounts, secrets, and access tokens used by infrastructure and developer tooling.
  name: Bitwarden Secrets Manager API
  slug: secrets-manager
- baseURL: https://api.bitwarden.com/public
  baseurl_source: declared
  description: The Collections API from Bitwarden — 2 operation(s) for collections.
  name: Bitwarden Collections API
  phrasing_intents:
  - id: getPublicCollectionsById
    intent: Get a public collection
    question: How do I look up a public collection by its ID?
  - id: putPublicCollectionsById
    intent: Update a public collection
    question: How do I change the groups a public collection belongs to?
  - id: deletePublicCollectionsById
    intent: Delete a public collection
    question: How do I permanently delete a public collection?
  - id: getPublicCollections
    intent: List public collections
    question: Which public collections exist in my organization?
  phrasing_ops: 4
  slug: bitwarden-collections-api
- baseURL: https://api.bitwarden.com/public
  baseurl_source: declared
  description: The Events API from Bitwarden — 1 operation(s) for events.
  name: Bitwarden Events API
  phrasing_intents:
  - id: getPublicEvents
    intent: List organization event logs
    question: What events has my organization's vault had recently?
  phrasing_ops: 1
  slug: bitwarden-events-api
- baseURL: https://api.bitwarden.com/public
  baseurl_source: declared
  description: The Groups API from Bitwarden — 3 operation(s) for groups.
  name: Bitwarden Groups API
  phrasing_intents:
  - id: getPublicGroupsById
    intent: Get a public group
    question: What are the details of a public group?
  - id: putPublicGroupsById
    intent: Update a public group
    question: How do I rename a public group?
  - id: deletePublicGroupsById
    intent: Delete a public group
    question: How do I permanently delete a public group?
  - id: getPublicGroupsByIdMemberIds
    intent: List a public group's members
    question: Who are the members of a public group?
  - id: putPublicGroupsByIdMemberIds
    intent: Update a public group's members
    question: How do I add or remove members from a public group?
  - id: getPublicGroups
    intent: List public groups
    question: What public groups exist in my organization?
  - id: postPublicGroups
    intent: Create a public group
    question: How do I create a public group?
  phrasing_ops: 7
  slug: bitwarden-groups-api
- baseURL: https://api.bitwarden.com/public
  baseurl_source: declared
  description: The Members API from Bitwarden — 4 operation(s) for members.
  name: Bitwarden Members API
  phrasing_intents:
  - id: getPublicMembersById
    intent: Get a member's details
    question: What role and groups does a particular member have in my organization?
  - id: putPublicMembersById
    intent: Change a member's role or groups
    question: How do I promote a member to admin or make them a guest?
  - id: deletePublicMembersById
    intent: Remove a member from the organization
    question: How do I remove a member from my organization?
  - id: getPublicMembersByIdGroupIds
    intent: List a member's group IDs
    question: Which groups is a specific member part of?
  - id: putPublicMembersByIdGroupIds
    intent: Update a member's group associations
    question: How do I add a member to a group?
  - id: getPublicMembers
    intent: List all members
    question: Who are all the members of my organization?
  - id: postPublicMembers
    intent: Invite a new member
    question: How do I invite a new user to my organization?
  - id: postPublicMembersByIdReinvite
    intent: Re-send a member's invitation
    question: How do I resend the invitation email to a member?
  phrasing_ops: 8
  slug: bitwarden-members-api
- baseURL: https://api.bitwarden.com/public
  baseurl_source: declared
  description: The Organization API from Bitwarden — 1 operation(s) for organization.
  name: Bitwarden Organization API
  phrasing_intents:
  - id: postPublicOrganizationImport
    intent: Import members and groups into an organization
    question: How do I bulk import users and groups into my organization?
  phrasing_ops: 1
  slug: bitwarden-organization-api
- baseURL: https://api.bitwarden.com/public
  baseurl_source: declared
  description: The Policies API from Bitwarden — 3 operation(s) for policies.
  name: Bitwarden Policies API
  phrasing_intents:
  - id: getPublicPoliciesByType
    intent: Get one organization policy
    question: What does a specific organization policy contain?
  - id: getPublicPolicies
    intent: List organization policies
    question: Which policies are defined for my organization?
  - id: putPublicPoliciesById
    intent: Update an organization policy
    question: How do I turn a policy on or off?
  phrasing_ops: 3
  slug: bitwarden-policies-api
artifact_total: 26
collections:
- collection_type: open
  name: Bitwarden Public Collections API
  slug: open-bitwarden-collections-api
- collection_type: open
  name: Bitwarden Public Collections Events API
  slug: open-bitwarden-events-api
- collection_type: open
  name: Bitwarden Public Collections Groups API
  slug: open-bitwarden-groups-api
- collection_type: open
  name: Bitwarden Public Collections Members API
  slug: open-bitwarden-members-api
- collection_type: open
  name: Bitwarden Public Collections Organization API
  slug: open-bitwarden-organization-api
- collection_type: open
  name: Bitwarden Public Collections Policies API
  slug: open-bitwarden-policies-api
- collection_type: open
  name: Bitwarden Public API
  slug: open-bitwarden-public-swagger
common:
- group: other
  href: https://artifacts.apis.io/bitwarden/capabilities/bitwarden-capability-edges.yml
  title: Bitwarden Business Capability Map
  type: CapabilityMap
  url: capabilities/bitwarden-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/bitwarden/agentic-access/bitwarden-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/bitwarden-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/bitwarden/security/bitwarden-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/bitwarden-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/bitwarden/security/bitwarden-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/bitwarden-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/bitwarden/authentication/bitwarden-authentication.yml
  title: ''
  type: Authentication
  url: authentication/bitwarden-authentication.yml
- group: auth
  href: https://artifacts.apis.io/bitwarden/scopes/bitwarden-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/bitwarden-scopes.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/bitwarden
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/bitwarden1
- group: company
  title: ''
  type: Website
  url: https://bitwarden.com/
- group: docs
  title: ''
  type: Documentation
  url: https://bitwarden.com/help/public-api/
- group: docs
  title: ''
  type: APIReference
  url: https://bitwarden.com/help/api/
- group: commercial
  href: https://artifacts.apis.io/bitwarden/plans/bitwarden-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/bitwarden-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/bitwarden/rate-limits/bitwarden-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/bitwarden-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/bitwarden/finops/bitwarden-finops.yml
  title: ''
  type: FinOps
  url: finops/bitwarden-finops.yml
- group: build
  title: ''
  type: Integrations
  url: https://bitwarden.com/integrations/
- group: company
  title: ''
  type: Blog
  url: https://bitwarden.com/blog/feed.xml
- group: other
  href: https://artifacts.apis.io/bitwarden/compliance/bitwarden-compliance.yml
  title: ''
  type: Attestations
  url: compliance/bitwarden-compliance.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/bitwarden/agent-access
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/bitwarden/ai-plugins
created: '2026-05-08'
description: Bitwarden is an open-source password and secret management platform. The Bitwarden Public API exposes organization-level resources - members, groups, collections, policies, and event logs - plus a separate Vault Management API for personal vault items, an Identity (OAuth2) endpoint for token issuance, a SCIM endpoint for directory-based provisioning, and the Secrets Manager API for application secrets.
finops:
- has_sources: true
  method: generated
  name: Bitwarden Finops
  primary_unit: ''
  service_category: Identity and Access Management
  slug: bitwarden-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/bitwarden.png
layout: provider
modified: '2026-05-19'
name: Bitwarden
nav: Providers
network: true
overview: 'Bitwarden publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 10 APIs, including Collections API, Events API, Groups API, and 7 more. Tagged areas include Security, Password Manager, Open Source, Vault, and Identity.


  The Bitwarden catalog on APIs.io includes 1 Spectral governance ruleset.


  Bitwarden''s developer surface includes authentication, documentation, API reference, engineering blog, and 15 more developer resources.'
plans:
- name: Bitwarden Plans Pricing
  plan_count: 6
  slug: bitwarden-plans-pricing
random_paper: 0
rate_limits:
- limit_count: 3
  name: Bitwarden Rate Limits
  slug: bitwarden-rate-limits
rules:
- authorship: generated
  effective_rule_count: 107
  extends:
  - spectral:oas
  name: Bitwarden API Rules
  rule_count: 66
  severity_counts:
    error: 60
    hint: 0
    info: 2
    warn: 4
  slug: bitwarden-rules
scopes:
- name: Bitwarden Scopes
  scope_count: 1
  slug: bitwarden-scopes
  summary_line: 1 scope · clientCredentials
score:
  band: thin
  composite: 35.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.32
      facet: regulatory
      mean: 15.1
      score: 23.9
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 35.11
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 35.72
  coverage:
    artifact_dirs: 20
    catalog_earned: 42.5
    catalog_earned_first_party: 0.0
    catalog_gap: 72.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 13.6
    contract_quality: 59.2
    developer_ergonomics: 36.5
    discoverability: 64.3
    operational_transparency: 11.9
  previous_composite: 35.7
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 6
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 23.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/bitwarden/bitwarden-2026-06-20T173325.png
security:
- kind: authentication
  name: Bitwarden Authentication
  slug: bitwarden-authentication
  summary_line: oauth2 · 1 scheme
- kind: domain-security
  name: Bitwarden Domain Security
  slug: bitwarden-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: trust-center
  name: Bitwarden Trust Center
  slug: bitwarden-trust-center
  summary_line: SOC 2, GDPR
slug: bitwarden
tags:
- Security
- Password Manager
- Open Source
- Vault
- Identity
- SCIM
website: https://bitwarden.com/
---
