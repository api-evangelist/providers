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
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_server: false
    mcp_tool_quality: na
    onboarding_descriptor: false
    openapi_examples: documented
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    pagination_ratio: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 29.1
  scored_at: '2026-12-12'
agentic_access:
- acting_count: 18
  human_in_the_loop: 0
  name: Zitadel Agentic Access
  operation_count: 32
  slug: zitadel-agentic-access
  summary_line: 32 operations · 18 acting
api_count: 1
apis:
- description: The Zitadel Auth API provides endpoints for authenticated users to perform operations on their own accounts, including profile management, session handling, MFA setup, and personal data management. Ac
  name: Zitadel Auth API
  slug: auth-api
- description: The Zitadel Admin API provides instance-level configuration for Zitadel administrators. Used to configure instance-wide settings, default policies, SMTP, SMS providers, and manage identity providers a
  name: Zitadel Admin API
  slug: admin-api
- description: Zitadel implements the OpenID Connect and OAuth 2.0 standards for authentication and authorization flows. Provides authorization code flow, client credentials, device code, token introspection, and us
  name: Zitadel OIDC / OAuth 2.0
  slug: oidc-oauth
- description: Zitadel provides SAML 2.0 single sign-on support, enabling enterprises to integrate with Zitadel using SAML identity federation. Accessible at /saml/v2/.
  name: Zitadel SAML API
  slug: saml-api
- baseURL_template: https://{instance}.zitadel.cloud
  baseurl_source: spec_template
  description: Manage OIDC, SAML, and API applications
  name: Zitadel Applications API
  phrasing_intents:
  - id: createOidcApp
    intent: Create an OIDC application
    question: How do I register a web app that uses OpenID Connect?
  - id: createApiApp
    intent: Create an API application
    question: How do I create a machine-to-machine API app?
  - id: listApps
    intent: List applications in a project
    question: Which applications exist in my project?
  - id: getAppById
    intent: Get an application's configuration
    question: What redirect URIs and grant types does a given app have?
  - id: removeApp
    intent: Delete an application
    question: How do I remove an OIDC or API app from a project?
  phrasing_ops: 5
  slug: zitadel-applications-api
- baseURL_template: https://{instance}.zitadel.cloud
  baseurl_source: spec_template
  description: Manage external identity provider configurations
  name: Zitadel Identity Providers API
  phrasing_intents:
  - id: listIdps
    intent: List configured identity providers
    question: Which external identity providers are configured for my organization?
  phrasing_ops: 1
  slug: zitadel-identity-providers-api
- baseURL_template: https://{instance}.zitadel.cloud
  baseurl_source: spec_template
  description: Manage organizations and organizational domains
  name: Zitadel Organizations API
  phrasing_intents:
  - id: listOrganizations
    intent: Search organizations I can access
    question: Which organizations can I search for in Zitadel?
  - id: createOrganization
    intent: Create an organization
    question: How do I create a new organization?
  - id: getMyOrg
    intent: Get the organization I'm signed in to
    question: Which organization is my current context?
  - id: listOrgMembers
    intent: List members and roles in my organization
    question: Who are the members of my organization and what roles do they have?
  - id: addOrgMember
    intent: Add a user as an organization member
    question: How do I add a user to my organization?
  phrasing_ops: 5
  slug: zitadel-organizations-api
- baseURL_template: https://{instance}.zitadel.cloud
  baseurl_source: spec_template
  description: Manage login, password, and notification policies
  name: Zitadel Policies API
  phrasing_intents:
  - id: getLoginPolicy
    intent: Get the login policy
    question: What authentication methods are allowed for my organization?
  - id: updateLoginPolicy
    intent: Update the login policy
    question: How do I disable password registration?
  - id: getPasswordLockoutPolicy
    intent: Get the password lockout policy
    question: How many failed attempts lock out a password?
  phrasing_ops: 3
  slug: zitadel-policies-api
- baseURL_template: https://{instance}.zitadel.cloud
  baseurl_source: spec_template
  description: Manage projects and project grants
  name: Zitadel Projects API
  phrasing_intents:
  - id: createProject
    intent: Create a project
    question: How do I group applications and roles into a project?
  - id: listProjects
    intent: Search projects
    question: Which projects exist in my organization?
  - id: getProjectById
    intent: Get a project
    question: What are the settings of one project?
  - id: updateProject
    intent: Update a project
    question: How do I rename a project?
  - id: removeProject
    intent: Delete a project
    question: How do I permanently delete a project?
  phrasing_ops: 5
  slug: zitadel-projects-api
- baseURL_template: https://{instance}.zitadel.cloud
  baseurl_source: spec_template
  description: Manage project roles and role grants
  name: Zitadel Roles API
  phrasing_intents:
  - id: createProjectRole
    intent: Create a role in a project
    question: How do I create a new role for a project?
  - id: listProjectRoles
    intent: List roles in a project
    question: What roles are defined in my project?
  phrasing_ops: 2
  slug: zitadel-roles-api
- baseURL_template: https://{instance}.zitadel.cloud
  baseurl_source: spec_template
  description: Manage human and machine users
  name: Zitadel Users API
  phrasing_intents:
  - id: listUsers
    intent: Search users in the organization
    question: How do I find users in my Zitadel organization by email or name?
  - id: createHumanUser
    intent: Create a human user
    question: How do I add a real person as a user with an email and password?
  - id: createMachineUser
    intent: Create a machine user
    question: How do I create a service account for my application?
  - id: getUserById
    intent: Get a user's profile
    question: How do I look up a user's profile by ID?
  - id: removeUser
    intent: Delete a user permanently
    question: How do I permanently remove a user from my organization?
  - id: deactivateUser
    intent: Deactivate a user account
    question: How do I stop a user from logging in without deleting them?
  - id: reactivateUser
    intent: Reactivate a deactivated user
    question: How do I bring a deactivated user back online?
  - id: lockUser
    intent: Lock a user account
    question: How do I lock a user account after suspicious activity?
  phrasing_ops: 11
  slug: zitadel-users-api
artifact_total: 101
collections:
- collection_type: postman
  name: Zitadel Management Applications API
  slug: postman-zitadel-applications-api
- collection_type: postman
  name: Zitadel Management Applications Identity Providers API
  slug: postman-zitadel-identity-providers-api
- collection_type: postman
  name: Zitadel Management Applications Organizations API
  slug: postman-zitadel-organizations-api
- collection_type: postman
  name: Zitadel Management Applications Policies API
  slug: postman-zitadel-policies-api
- collection_type: postman
  name: Zitadel Management Applications Projects API
  slug: postman-zitadel-projects-api
- collection_type: postman
  name: Zitadel Management Applications Roles API
  slug: postman-zitadel-roles-api
- collection_type: postman
  name: Zitadel Management Applications Users API
  slug: postman-zitadel-users-api
- collection_type: open
  name: Zitadel Management Applications API
  slug: open-zitadel-applications-api
- collection_type: open
  name: Zitadel Management Applications Identity Providers API
  slug: open-zitadel-identity-providers-api
- collection_type: open
  name: Zitadel Management API
  slug: open-zitadel-management
- collection_type: open
  name: Zitadel Management Applications Organizations API
  slug: open-zitadel-organizations-api
- collection_type: open
  name: Zitadel Management Applications Policies API
  slug: open-zitadel-policies-api
- collection_type: open
  name: Zitadel Management Applications Projects API
  slug: open-zitadel-projects-api
- collection_type: open
  name: Zitadel Management Applications Roles API
  slug: open-zitadel-roles-api
- collection_type: open
  name: Zitadel Management Applications Users API
  slug: open-zitadel-users-api
common:
- group: commercial
  href: https://artifacts.apis.io/zitadel/plans/zitadel-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/zitadel-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/zitadel/rate-limits/zitadel-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/zitadel-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/zitadel/finops/zitadel-finops.yml
  title: ''
  type: FinOps
  url: finops/zitadel-finops.yml
- group: other
  href: https://artifacts.apis.io/zitadel/capabilities/zitadel-capability-edges.yml
  title: ''
  type: CapabilityMap
  url: capabilities/zitadel-capability-edges.yml
- group: operate
  title: ''
  type: IssueTracker
  url: https://github.com/zitadel/zitadel/issues
- group: operate
  title: ''
  type: Releases
  url: https://github.com/zitadel/zitadel/releases
- group: auth
  title: ''
  type: SecurityPolicy
  url: https://github.com/zitadel/zitadel/blob/main/SECURITY.md
- group: build
  title: ''
  type: CodeOfConduct
  url: https://github.com/zitadel/zitadel/blob/main/CODE_OF_CONDUCT.md
- group: docs
  title: ''
  type: ContributionGuide
  url: https://github.com/zitadel/zitadel/blob/main/CONTRIBUTING.md
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/zitadel/overview
- group: agent
  href: https://artifacts.apis.io/zitadel/agentic-access/zitadel-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/zitadel-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/zitadel/security/zitadel-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/zitadel-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/zitadel/security/zitadel-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/zitadel-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/zitadel/authentication/zitadel-authentication.yml
  title: ''
  type: Authentication
  url: authentication/zitadel-authentication.yml
- group: company
  title: ''
  type: Blog
  url: https://zitadel.com/blog
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/zitadel
- group: company
  title: ''
  type: Website
  url: https://zitadel.com
- group: docs
  title: ''
  type: Documentation
  url: https://zitadel.com/docs
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/zitadel
- group: build
  title: ''
  type: SDKs
  url: https://github.com/zitadel/zitadel-go
- group: build
  title: ''
  type: SDKs
  url: https://github.com/zitadel/zitadel-java
- group: build
  title: ''
  type: Tools
  url: https://github.com/zitadel/terraform-provider-zitadel
- group: build
  title: ''
  type: Tools
  url: https://github.com/zitadel/zitadel-charts
- group: start
  title: ''
  type: Signup
  url: https://zitadel.cloud/ui/register
- group: commercial
  title: ''
  type: Pricing
  url: https://zitadel.com/pricing
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://zitadel.com/legal/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://zitadel.com/legal/terms-of-service
- group: commercial
  title: ''
  type: License
  url: https://github.com/zitadel/zitadel/blob/main/LICENSE
- group: design
  href: https://artifacts.apis.io/zitadel/json-ld/zitadel-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/zitadel-context.jsonld
- group: design
  href: https://artifacts.apis.io/zitadel/rules/zitadel-spectral.yaml
  title: ''
  type: SpectralRules
  url: rules/zitadel-spectral.yaml
- group: design
  href: https://artifacts.apis.io/zitadel/vocabulary/zitadel-vocabulary.yaml
  title: ''
  type: Vocabulary
  url: vocabulary/zitadel-vocabulary.yaml
- group: commercial
  href: https://artifacts.apis.io/zitadel/terms/zitadel-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/zitadel-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/zitadel/privacy/zitadel-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/zitadel-privacy-policy.yml
- group: commercial
  href: https://artifacts.apis.io/zitadel/data-license/zitadel-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/zitadel-data-license.yml
- group: agent
  title: ''
  type: AgentSkills
  url: https://github.com/zitadel/nextgen
created: '2026-03-25'
description: Zitadel is an open source identity infrastructure platform providing secure authentication and user management with built-in support for OAuth 2.0, OpenID Connect, SAML 2.0, SCIM, FIDO2, and passkeys. It offers multi-tenancy, fine-grained authorization, and a comprehensive management API for building and operating identity-first applications. Available as cloud-hosted and self-hosted deployments.
examples:
- key_count: 5
  name: Zitadel Management Create Human User Example
  slug: zitadel-management-create-human-user-example
- key_count: 2
  name: Zitadel Management Create Organization Example
  slug: zitadel-management-create-organization-example
- key_count: 4
  name: Zitadel Management Create Project Example
  slug: zitadel-management-create-project-example
- key_count: 2
  name: Zitadel Management List Users Example
  slug: zitadel-management-list-users-example
features:
- description: Native multi-tenant architecture with organizations and projects.
  name: Multi-Tenancy
- description: Standards-compliant OAuth 2.0 and OpenID Connect support.
  name: OAuth 2.0 / OIDC
- description: Enterprise SAML 2.0 single sign-on for identity federation.
  name: SAML 2.0
- description: SCIM-based user provisioning from upstream identity providers.
  name: SCIM
- description: Passwordless authentication with FIDO2 and passkeys.
  name: FIDO2 / Passkeys
- description: Multi-factor authentication including TOTP, U2F, and FIDO2.
  name: MFA
- description: Deploy as a managed cloud service or self-hosted on Kubernetes.
  name: Self-Hosted or Cloud
finops:
- has_sources: true
  method: derived
  name: Zitadel Finops
  primary_unit: subscription
  service_category: ''
  slug: zitadel-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/zitadel.png
integrations:
- description: Terraform provider for declarative Zitadel resource management.
  name: Terraform
- description: Helm charts for Zitadel deployment on Kubernetes.
  name: Kubernetes
- description: External identity provider integration with Google.
  name: Google Login
- description: External identity provider integration with GitHub.
  name: GitHub Login
- description: Federation with SAML identity providers.
  name: SAML IdPs
json_schemas:
- name: Application
  property_count: 4
  slug: zitadel-application
- name: AppResponse
  property_count: 4
  slug: zitadel-appresponse
- name: CreateApiAppRequest
  property_count: 2
  slug: zitadel-createapiapprequest
- name: CreateHumanUserRequest
  property_count: 6
  slug: zitadel-createhumanuserrequest
- name: CreateMachineUserRequest
  property_count: 4
  slug: zitadel-createmachineuserrequest
- name: CreateOidcAppRequest
  property_count: 11
  slug: zitadel-createoidcapprequest
- name: CreateProjectRequest
  property_count: 4
  slug: zitadel-createprojectrequest
- name: CreateUserResponse
  property_count: 2
  slug: zitadel-createuserresponse
- name: Error
  property_count: 3
  slug: zitadel-error
- name: HumanEmail
  property_count: 2
  slug: zitadel-humanemail
- name: HumanPhone
  property_count: 2
  slug: zitadel-humanphone
- name: HumanProfile
  property_count: 7
  slug: zitadel-humanprofile
- name: HumanUser
  property_count: 5
  slug: zitadel-humanuser
- name: ListDetails
  property_count: 3
  slug: zitadel-listdetails
- name: ListOrgsRequest
  property_count: 2
  slug: zitadel-listorgsrequest
- name: ListOrgsResponse
  property_count: 2
  slug: zitadel-listorgsresponse
- name: ListProjectsResponse
  property_count: 2
  slug: zitadel-listprojectsresponse
- name: ListQuery
  property_count: 3
  slug: zitadel-listquery
- name: ListUsersRequest
  property_count: 2
  slug: zitadel-listusersrequest
- name: ListUsersResponse
  property_count: 2
  slug: zitadel-listusersresponse
- name: LoginPolicy
  property_count: 13
  slug: zitadel-loginpolicy
- name: MachineUser
  property_count: 3
  slug: zitadel-machineuser
- name: Application
  property_count: 5
  slug: zitadel-management-application
- name: HumanUser
  property_count: 3
  slug: zitadel-management-human-user
- name: MachineUser
  property_count: 3
  slug: zitadel-management-machine-user
- name: ObjectDetails
  property_count: 4
  slug: zitadel-management-object-details
- name: Organization
  property_count: 5
  slug: zitadel-management-organization
- name: Project
  property_count: 7
  slug: zitadel-management-project
- name: User
  property_count: 8
  slug: zitadel-management-user
- name: Membership
  property_count: 4
  slug: zitadel-membership
- name: ObjectDetails
  property_count: 4
  slug: zitadel-objectdetails
- name: Organization
  property_count: 5
  slug: zitadel-organization
- name: OrgResponse
  property_count: 1
  slug: zitadel-orgresponse
- name: Project
  property_count: 8
  slug: zitadel-project
- name: ProjectResponse
  property_count: 1
  slug: zitadel-projectresponse
- name: User
  property_count: 7
  slug: zitadel-user
- name: UserResponse
  property_count: 1
  slug: zitadel-userresponse
json_structures:
- name: Zitadel Management Application Structure
  property_count: 4
  slug: zitadel-management-application-structure
- name: Zitadel Management Human User Structure
  property_count: 3
  slug: zitadel-management-human-user-structure
- name: Zitadel Management Machine User Structure
  property_count: 3
  slug: zitadel-management-machine-user-structure
- name: Zitadel Management Organization Structure
  property_count: 4
  slug: zitadel-management-organization-structure
- name: Zitadel Management Project Structure
  property_count: 6
  slug: zitadel-management-project-structure
- name: Zitadel Management User Structure
  property_count: 7
  slug: zitadel-management-user-structure
- name: Zitadel Structure
  property_count: 0
  slug: zitadel-structure
jsonld:
- class_count: 6
  name: Zitadel Context
  property_count: 15
  slug: zitadel-context
layout: provider
modified: '2026-09-16'
name: Zitadel
nav: Providers
network: true
overview: 'Zitadel publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 11 APIs, including Applications API, Identity Providers API, Organizations API, and 8 more. Tagged areas include Authentication, Authorization, Identity and Access Management, Open Source, and OAuth.


  The Zitadel catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  Zitadel''s developer surface includes authentication, engineering blog, documentation, tooling, signup flow, pricing, and 29 more developer resources.'
plans:
- name: Zitadel Plans Pricing
  plan_count: 3
  slug: zitadel-plans-pricing
- name: Zitadel Price Estimates
  plan_count: 0
  slug: zitadel-price-estimates
random_paper: 21
rate_limits:
- limit_count: 2
  name: Zitadel Rate Limits
  slug: zitadel-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Zitadel — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: zitadel-jsonschema-spectral-rules
- authorship: unmarked
  effective_rule_count: 48
  extends:
  - spectral:oas
  name: Zitadel — spectral rules
  rule_count: 7
  severity_counts:
    error: 3
    hint: 0
    info: 0
    warn: 4
  slug: zitadel-spectral
score:
  band: strong
  composite: 57.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.3
      facet: regulatory
      mean: 15.1
      score: 30.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 55.62
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 57.21
  coverage:
    artifact_dirs: 30
    catalog_earned: 78.0
    catalog_earned_first_party: 12.0
    catalog_gap: 37.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 1.1
  facets:
    access_clarity: 78.7
    contract_governance: 27.3
    contract_quality: 76.1
    developer_ergonomics: 37.7
    discoverability: 57.1
    operational_transparency: 33.3
  previous_composite: 56.1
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
    score: 30.4
  schema_version: 0.35.0
  scored_at: '2026-12-12'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/zitadel/zitadel-2026-06-20T201924.png
security:
- kind: authentication
  name: Zitadel Authentication
  slug: zitadel-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Zitadel Domain Security
  slug: zitadel-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Zitadel Vulnerability Disclosure
  slug: zitadel-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: zitadel
tags:
- Authentication
- Authorization
- Identity and Access Management
- Open Source
- OAuth
- OpenID Connect
- Identity Federation
use_cases:
- description: B2C identity for customer-facing applications and portals.
  name: Customer Identity
- description: B2B/B2E identity for employees, contractors, and partners.
  name: Workforce Identity
- description: Service account identity and OAuth client credentials flow.
  name: Machine Identity
- description: Tenant-isolated identity for multi-tenant SaaS applications.
  name: SaaS Multi-Tenancy
website: https://zitadel.com
---
