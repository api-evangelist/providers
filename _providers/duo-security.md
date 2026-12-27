---
access_model:
  confidence: high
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
  - rate-limits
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
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: documented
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
  score: 29.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 19
  human_in_the_loop: 0
  name: Duo Security Agentic Access
  operation_count: 32
  slug: duo-security-agentic-access
  summary_line: 32 operations · 19 acting
api_count: 1
apis:
- baseURL: https://api-XXXXXXXX.duosecurity.com
  baseurl_source: declared
  description: Batched operations
  name: Duo Security Bulk API
  phrasing_intents:
  - id: bulkOperations
    intent: Run a batch of admin operations
    question: Can I run several admin actions in one request?
  phrasing_ops: 1
  slug: duo-security-bulk-api
- baseURL: https://api-XXXXXXXX.duosecurity.com
  baseurl_source: declared
  description: Bypass code generation and listing
  name: Duo Security Bypass Codes API
  phrasing_intents:
  - id: listUserBypassCodes
    intent: List a user's bypass codes
    question: Which one-time bypass codes have been issued to a user?
  - id: createUserBypassCodes
    intent: Generate bypass codes for a user
    question: How do I generate new one-time bypass codes for a user?
  phrasing_ops: 2
  slug: duo-security-bypass-codes-api
- baseURL: https://api-XXXXXXXX.duosecurity.com
  baseurl_source: declared
  description: Group management and membership
  name: Duo Security Groups API
  phrasing_intents:
  - id: listUserGroups
    intent: List groups a user belongs to
    question: Which Duo groups is a particular user a member of?
  - id: associateUserGroup
    intent: Add a user to a group
    question: How do I put a user into a group?
  - id: disassociateUserGroup
    intent: Remove a user from a group
    question: How do I take a user out of a group?
  - id: listGroups
    intent: List all user groups
    question: What user groups exist in my account?
  - id: createGroup
    intent: Create a user group
    question: How do I create a new user group?
  - id: updateGroup
    intent: Update a user group
    question: Can I rename or edit an existing user group?
  - id: getGroupV2
    intent: Get a user group (v2)
    question: What are the details of one user group?
  - id: listGroupUsersV2
    intent: List members of a group (v2)
    question: Who are the members of a particular group?
  phrasing_ops: 8
  slug: duo-security-groups-api
- baseURL: https://api-XXXXXXXX.duosecurity.com
  baseurl_source: declared
  description: Phone device management
  name: Duo Security Phones API
  phrasing_intents:
  - id: listUserPhones
    intent: List a user's phones
    question: Which phones are enrolled to a user?
  - id: associateUserPhone
    intent: Add a phone to a user
    question: How do I register a phone for a user?
  - id: disassociateUserPhone
    intent: Remove a phone from a user
    question: How do I remove a phone from a user?
  phrasing_ops: 3
  slug: duo-security-phones-api
- baseURL: https://api-XXXXXXXX.duosecurity.com
  baseurl_source: declared
  description: Hardware token management
  name: Duo Security Tokens API
  phrasing_intents:
  - id: listUserTokens
    intent: List a user's hardware tokens
    question: Which hardware tokens are enrolled on a user's account?
  - id: associateUserToken
    intent: Enroll a hardware token on a user
    question: How do I enroll a new hardware token on a user?
  - id: disassociateUserToken
    intent: Remove a hardware token from a user
    question: How do I remove a hardware token from a user?
  phrasing_ops: 3
  slug: duo-security-tokens-api
- baseURL: https://api-XXXXXXXX.duosecurity.com
  baseurl_source: declared
  description: User account management
  name: Duo Security Users API
  phrasing_intents:
  - id: listUsers
    intent: List Duo users
    question: Which users are in my Duo account?
  - id: createUser
    intent: Create a Duo user
    question: How do I add a new user to Duo?
  - id: bulkCreateUsers
    intent: Create many users at once
    question: Can I add a batch of users in one request?
  - id: bulkRestoreUsers
    intent: Restore users from the Trash
    question: How do I bring back users I deleted?
  - id: bulkSendUsersToTrash
    intent: Delete users and send them to the Trash
    question: How do I delete users and move them to the Trash?
  - id: getUser
    intent: Get a user
    question: How do I look up one user's details?
  - id: updateUser
    intent: Update a user's attributes
    question: How do I change a user's status or aliases?
  - id: deleteUser
    intent: Delete a user
    question: How do I permanently remove a user?
  phrasing_ops: 24
  slug: duo-security-users-api
- baseURL: https://api-XXXXXXXX.duosecurity.com
  baseurl_source: declared
  description: WebAuthn credential management
  name: Duo Security WebAuthn API
  phrasing_intents:
  - id: listUserWebAuthnCredentials
    intent: List a user's WebAuthn credentials
    question: Which WebAuthn security keys does a user have enrolled?
  phrasing_ops: 1
  slug: duo-security-webauthn-api
artifact_total: 30
collections:
- collection_type: open
  name: Duo Admin API
  slug: open-duo-admin-api
- collection_type: open
  name: Duo Admin Bulk API
  slug: open-duo-security-bulk-api
- collection_type: open
  name: Duo Admin Bulk Bypass Codes API
  slug: open-duo-security-bypass-codes-api
- collection_type: open
  name: Duo Admin Bulk Groups API
  slug: open-duo-security-groups-api
- collection_type: open
  name: Duo Admin Bulk Phones API
  slug: open-duo-security-phones-api
- collection_type: open
  name: Duo Admin Bulk Tokens API
  slug: open-duo-security-tokens-api
- collection_type: open
  name: Duo Admin Bulk Users API
  slug: open-duo-security-users-api
- collection_type: open
  name: Duo Admin Bulk WebAuthn API
  slug: open-duo-security-webauthn-api
common:
- group: design
  href: https://artifacts.apis.io/duo-security/rules/duo-security-rules.yml
  title: ''
  type: Spectral
  url: rules/duo-security-rules.yml
- group: design
  href: https://artifacts.apis.io/duo-security/json-ld/duo-security-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/duo-security-context.jsonld
- group: design
  href: https://artifacts.apis.io/duo-security/vocabulary/duo-security-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/duo-security-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/duo-security/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/duo-security/data-model/duo-security-data-model.yml
  title: ''
  type: DataModel
  url: data-model/duo-security-data-model.yml
- group: design
  href: https://artifacts.apis.io/duo-security/conventions/duo-security-conventions.yml
  title: ''
  type: Conventions
  url: conventions/duo-security-conventions.yml
- group: auth
  title: ''
  type: Compliance
  url: https://duo.com/support/security-and-reliability
- group: auth
  title: ''
  type: Security
  url: https://duo.com/about/security-and-reliability/security-response
- group: design
  href: https://artifacts.apis.io/duo-security/lifecycle/duo-security-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/duo-security-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/duo-security/errors/duo-security-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/duo-security-problem-types.yml
- group: design
  href: https://artifacts.apis.io/duo-security/conformance/duo-security-conformance.yml
  title: ''
  type: Conformance
  url: conformance/duo-security-conformance.yml
- group: other
  href: https://artifacts.apis.io/duo-security/overlays/duo-security-bulk-api-phrasing-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/duo-security-bulk-api-phrasing-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/duo-security/llms/duo-security-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/duo-security-llms.txt
- group: auth
  href: https://artifacts.apis.io/duo-security/well-known/duo-security-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/duo-security-security.txt
- group: agent
  href: https://artifacts.apis.io/duo-security/well-known/duo-security-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/duo-security-well-known.yml
- group: other
  href: https://artifacts.apis.io/duo-security/hosts/duo-security-hosts.yml
  title: ''
  type: Hosts
  url: hosts/duo-security-hosts.yml
- group: build
  href: https://artifacts.apis.io/duo-security/integrations/duo-security-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/duo-security-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/duo-security/vendors/duo-security-vendors.yml
  title: ''
  type: Vendors
  url: vendors/duo-security-vendors.yml
- group: build
  href: https://artifacts.apis.io/duo-security/packages/duo-security-packages.yml
  title: ''
  type: SDKs
  url: packages/duo-security-packages.yml
- group: build
  href: https://artifacts.apis.io/duo-security/packages/duo-security-packages.yml
  title: ''
  type: Packages
  url: packages/duo-security-packages.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.duo.com/
- group: commercial
  href: https://artifacts.apis.io/duo-security/plans/duo-security-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/duo-security-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/duo-security/rate-limits/duo-security-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/duo-security-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/duo-security/finops/duo-security-finops.yml
  title: ''
  type: FinOps
  url: finops/duo-security-finops.yml
- group: other
  href: https://artifacts.apis.io/duo-security/capabilities/duo-security-capability-edges.yml
  title: Duo Security Business Capability Map
  type: CapabilityMap
  url: capabilities/duo-security-capability-edges.yml
- group: other
  title: Cisco
  type: ParentCompany
  url: https://apis.io/providers/cisco/
- group: agent
  href: https://artifacts.apis.io/duo-security/agentic-access/duo-security-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/duo-security-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/duo-security/security/duo-security-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/duo-security-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/duo-security/security/duo-security-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/duo-security-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/duo-security/security/duo-security-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/duo-security-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/duo-security/authentication/duo-security-authentication.yml
  title: ''
  type: Authentication
  url: authentication/duo-security-authentication.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/duosec
- group: start
  title: ''
  type: GettingStarted
  url: https://duo.com/docs/getting-started
- group: commercial
  title: ''
  type: Pricing
  url: https://duo.com/editions-and-pricing
- group: start
  title: ''
  type: SignUp
  url: https://signup.duo.com/
- group: operate
  title: ''
  type: Support
  url: https://help.duo.com/s/?language=en_US
- group: commercial
  title: ''
  type: TermsOfService
  url: https://duo.com/legal/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://duo.com/legal/privacy
- group: build
  title: ''
  type: Postman
  url: https://github.com/duosecurity/duo_postman_collection
- group: company
  title: ''
  type: Website
  url: https://duo.com
- group: docs
  title: ''
  type: Documentation
  url: https://duo.com/docs
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/duosecurity
- group: build
  title: ''
  type: Integrations
  url: https://duo.com/integrations
- group: company
  title: ''
  type: Blog
  url: https://duo.com/feed
- group: start
  title: ''
  type: DeveloperPortal
  url: https://ecosystem.duo.com/onboarding/developer
- group: docs
  title: ''
  type: APIReference
  url: https://duo.com/docs/authapi
- group: company
  title: ''
  type: Blog
  url: https://duo.com/blog
- group: other
  href: https://artifacts.apis.io/duo-security/compliance/duo-security-compliance.yml
  title: ''
  type: Attestations
  url: compliance/duo-security-compliance.yml
created: '2026-03-25'
description: Duo Security is a multi-factor authentication and zero trust security platform from Cisco for securing access to applications and APIs.
finops:
- has_sources: false
  method: generated
  name: Duo Security Finops
  primary_unit: request
  service_category: API
  slug: duo-security-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/duo-security.png
json_schemas:
- name: UserCreate
  property_count: 4
  slug: duo-security-user-create
- name: UserListResponse
  property_count: 2
  slug: duo-security-user-list-response
- name: UserResponse
  property_count: 2
  slug: duo-security-user-response
jsonld:
- class_count: 4
  name: Duo Security Context
  property_count: 9
  slug: duo-security-context
layout: provider
modified: '2026-08-19'
name: Duo Security
nav: Providers
network: true
overview: 'Duo Security publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 7 APIs, including Bulk API, Bypass Codes API, Groups API, and 4 more. Tagged areas include Authentication, MFA, Zero Trust, Identity, and Identity Federation.


  The Duo Security catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Duo Security''s developer surface includes authentication, getting-started guide, pricing, signup flow, support, documentation, engineering blog, and 41 more developer resources.'
plans:
- name: Duo Security Plans Pricing
  plan_count: 4
  slug: duo-security-plans-pricing
random_paper: 21
rate_limits:
- limit_count: 4
  name: Duo Security Rate Limits
  slug: duo-security-rate-limits
rules:
- authorship: generated
  effective_rule_count: 97
  extends:
  - spectral:oas
  name: Duo Security API Rules
  rule_count: 56
  severity_counts:
    error: 53
    hint: 0
    info: 1
    warn: 2
  slug: duo-security-rules
score:
  band: strong
  composite: 66.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.4
      facet: regulatory
      mean: 15.1
      score: 37.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 63.27
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 65.97
  coverage:
    artifact_dirs: 36
    catalog_earned: 75.8
    catalog_earned_first_party: 24.0
    catalog_gap: 39.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 78.7
    contract_governance: 22.0
    contract_quality: 64.5
    developer_ergonomics: 69.2
    discoverability: 75.0
    operational_transparency: 57.1
  previous_composite: 66.0
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 7
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 37.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/duo-security/duo-security-2026-06-20T180323.png
security:
- kind: authentication
  name: Duo Security Authentication
  slug: duo-security-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Duo Security Domain Security
  slug: duo-security-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Duo Security Vulnerability Disclosure
  slug: duo-security-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: Duo Security Trust Center
  slug: duo-security-trust-center
  summary_line: SOC 2, ISO 27001, PCI DSS
skill_count: 2
skills:
- name: duo-security-manage-user-devices
  slug: duo-security-manage-user-devices
  url: https://artifacts.apis.io/duo-security/skills/duo-security-manage-user-devices.md
- name: duo-security-manage-users
  slug: duo-security-manage-users
  url: https://artifacts.apis.io/duo-security/skills/duo-security-manage-users.md
slug: duo-security
tags:
- Authentication
- MFA
- Zero Trust
- Identity
- Identity Federation
- Security
- Multi-Factor Authentication
- Identity and Access Management
- Cloud Services
- Enterprise
website: https://duo.com
---
