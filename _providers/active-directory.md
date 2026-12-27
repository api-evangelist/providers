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
    auth_clarity: negotiable
    cli: quarter
    consent_identity: false
    delegated_identity: documented
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: listed
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 37.4
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 11
  human_in_the_loop: 0
  name: Microsoft Active Directory Agentic Access
  operation_count: 25
  slug: active-directory-agentic-access
  summary_line: 25 operations · 11 acting
api_count: 3
apis:
- description: Manage devices registered or joined to Microsoft Entra ID, including Entra joined, Entra registered, and hybrid Azure AD joined devices. Retrieve BitLocker recovery keys and Local Admin Password Solut
  name: Microsoft Graph Devices API
  slug: microsoft-graph-devices-api
- description: Manage Microsoft Entra built-in and custom directory roles, role assignments, and role-scoped administrative units. Assign administrator roles to users, groups, or service principals, and create scope
  name: Microsoft Graph Directory Roles and Administrative Units API
  slug: microsoft-graph-directory-roles-and-administrative-units-api
- description: Create and manage Microsoft Entra Conditional Access policies that enforce access controls based on user, location, device, and risk signals. Configure named locations, authentication context class re
  name: Microsoft Graph Conditional Access API
  slug: microsoft-graph-conditional-access-api
- description: Manage Microsoft Entra ID Governance features including access reviews, entitlement management (access packages, catalogs, and policies), Privileged Identity Management (PIM) for just-in-time role act
  name: Microsoft Graph Identity Governance API
  slug: microsoft-graph-identity-governance-api
- description: Detect, investigate, and remediate identity-based risks using Microsoft Entra ID Protection. Access risk detections, risky users, risky service principals, and risk events, and feed data into SIEM too
  name: Microsoft Graph Identity Protection API
  slug: microsoft-graph-identity-protection-api
- description: Manage authentication methods registered for users in Microsoft Entra ID, including FIDO2 security keys, Microsoft Authenticator, phone (SMS/voice call), email OTP, Windows Hello for Business, and tem
  name: Microsoft Graph Authentication Methods API
  slug: microsoft-graph-authentication-methods-api
- description: 'Access audit logs, sign-in logs, provisioning logs, and identity-related reports for monitoring, compliance, and troubleshooting. Stream logs to Azure Monitor and Log Analytics or to third-party SIEM '
  name: Microsoft Graph Identity and Access Reports API
  slug: microsoft-graph-identity-and-access-reports-api
- baseURL: https://graph.microsoft.com/v1.0
  baseurl_source: declared
  description: The App Role Assignments API from Microsoft Active Directory — 1 operation(s) for app role assignments.
  name: Microsoft Active Directory App Role Assignments API
  phrasing_intents:
  - id: list-service-principal-app-role-assignments
    intent: List app role assignments on a service principal
    question: Which app roles have been assigned to a service principal?
  phrasing_ops: 1
  slug: active-directory-app-role-assignments-api
- baseURL: https://graph.microsoft.com/v1.0
  baseurl_source: declared
  description: The Applications API from Microsoft Active Directory — 2 operation(s) for applications.
  name: Microsoft Active Directory Applications API
  phrasing_intents:
  - id: list-applications
    intent: List registered applications
    question: Which applications are registered in my Entra tenant?
  - id: create-application
    intent: Register a new application
    question: How do I register a new app in Entra ID?
  - id: get-application
    intent: Get an application registration
    question: What are the properties of a registered application?
  - id: update-application
    intent: Update an application registration
    question: Can I change the sign-in audience of an existing application?
  - id: delete-application
    intent: Delete an application registration
    question: What happens to an app registration I delete?
  phrasing_ops: 5
  slug: active-directory-applications-api
- baseURL: https://graph.microsoft.com/v1.0
  baseurl_source: declared
  description: The Members API from Microsoft Active Directory — 2 operation(s) for members.
  name: Microsoft Active Directory Members API
  phrasing_intents:
  - id: list-group-members
    intent: List the members of a group
    question: Who are the direct members of a security group?
  - id: add-group-member
    intent: Add a member to a group
    question: How do I add a user to a security group?
  - id: remove-group-member
    intent: Remove a member from a group
    question: How do I take a user out of a group?
  phrasing_ops: 3
  slug: active-directory-members-api
- baseURL: https://graph.microsoft.com/v1.0
  baseurl_source: declared
  description: The Owners API from Microsoft Active Directory — 1 operation(s) for owners.
  name: Microsoft Active Directory Owners API
  phrasing_intents:
  - id: list-group-owners
    intent: List the owners of a group
    question: Who are the owners of a Microsoft 365 group?
  phrasing_ops: 1
  slug: active-directory-owners-api
- baseURL: https://graph.microsoft.com/v1.0
  baseurl_source: declared
  description: The Service Principals API from Microsoft Active Directory — 3 operation(s) for service principals.
  name: Microsoft Active Directory Service Principals API
  phrasing_intents:
  - id: list-service-principals
    intent: List service principals in the tenant
    question: Which applications have service principals in my Entra tenant?
  - id: get-service-principal
    intent: Get a service principal
    question: What are the properties of one service principal?
  - id: list-service-principal-app-role-assignments
    intent: List app role assignments on a service principal
    question: Which app roles are assigned to a given service principal?
  phrasing_ops: 3
  slug: active-directory-service-principals-api
- baseURL: https://graph.microsoft.com/v1.0
  baseurl_source: declared
  description: The Users API from Microsoft Active Directory — 5 operation(s) for users.
  name: Microsoft Active Directory Users API
  phrasing_intents:
  - id: list-users
    intent: List users in Entra ID
    question: How do I find all the users in my Entra ID tenant?
  - id: create-user
    intent: Create a user in Entra ID
    question: How do I add a new user to Entra ID with a password?
  - id: get-user
    intent: Get a user's profile
    question: How do I look up a user's profile by object ID?
  - id: update-user
    intent: Update a user's profile
    question: How do I change a user's job title or department?
  - id: delete-user
    intent: Delete a user from Entra ID
    question: How do I remove a user from Entra ID?
  - id: list-user-member-of
    intent: List a user's group memberships
    question: Which groups is a given user a member of?
  - id: get-user-manager
    intent: Get a user's manager
    question: Who is a user's manager in the organization?
  - id: get-me
    intent: Get the signed-in user's profile
    question: How do I read the profile of the user I'm signed in as?
  phrasing_ops: 8
  slug: active-directory-users-api
- description: Lightweight Directory Access Protocol interface for querying and modifying Active Directory.
  name: LDAP Protocol Interface
  slug: ldap-protocol-interface
- description: PowerShell cmdlets for managing Active Directory Domain Services.
  name: PowerShell Active Directory Module
  slug: powershell-active-directory-module
- description: Legacy REST API for Azure Active Directory (being replaced by Microsoft Graph).
  name: Azure AD Graph API (Deprecated)
  slug: azure-ad-graph-api-deprecated
- baseURL: https://graph.microsoft.com
  baseurl_source: declared
  description: The Directory Roles API from Microsoft Active Directory — 2 operation(s) for directory roles.
  name: Microsoft Active Directory Roles API
  phrasing_intents:
  - id: getDirectoryRoles
    intent: List activated directory roles
    question: Which administrator roles are activated in my tenant?
  - id: getDirectoryRolesByIdMembers
    intent: List members of a directory role
    question: Who are the members of a specific admin role?
  phrasing_ops: 2
  slug: microsoft-active-directory-directory-roles-api
- description: Authentication library for Azure AD (being replaced by MSAL).
  name: Azure AD Authentication Library (ADAL)
  slug: azure-ad-authentication-library-adal
- description: Modern authentication library for Microsoft identity platform.
  name: Microsoft Authentication Library (MSAL)
  slug: microsoft-authentication-library-msal
- description: 'The Microsoft identity platform provides authentication and authorization services using standards-compliant implementations of OAuth 2.0 and OpenID Connect, enabling developers to build applications '
  name: Microsoft Identity Platform
  slug: microsoft-identity-platform
- description: Microsoft Entra Verified ID is a managed verifiable credentials service that enables organizations to issue, manage, and verify decentralized identity credentials based on W3C standards.
  name: Microsoft Entra Verified ID API
  slug: microsoft-entra-verified-id-api
- description: Microsoft Entra ID Governance APIs in Microsoft Graph enable automated access reviews, entitlement management, lifecycle workflows, and privileged identity management for identity governance scenarios
  name: Microsoft Entra ID Governance API
  slug: microsoft-entra-id-governance-api
- description: Microsoft Entra ID supports SCIM 2.0 protocol for automatic user and group provisioning to cloud applications, enabling automated identity lifecycle management through standardized REST APIs.
  name: Microsoft Entra SCIM Provisioning API
  slug: microsoft-entra-scim-provisioning-api
- description: The Microsoft Entra PowerShell module provides cmdlets for managing Microsoft Entra resources programmatically, built on the Microsoft Graph PowerShell SDK.
  name: Microsoft Entra PowerShell
  slug: microsoft-entra-powershell
- baseURL: https://graph.microsoft.com/v1.0
  baseurl_source: declared
  description: The Groups API from Microsoft Active Directory — 6 operation(s) for groups.
  name: Microsoft Active Directory Groups API
  phrasing_intents:
  - id: list-groups
    intent: List groups in Entra ID
    question: Which security groups, Microsoft 365 groups and distribution lists exist in my Entra ID tenant?
  - id: create-group
    intent: Create a group
    question: How do I create a new security group for a team?
  - id: get-group
    intent: Get a group's properties
    question: What are the display name and mail nickname of a specific group?
  - id: update-group
    intent: Update a group's properties
    question: How do I change a group's display name or description?
  - id: delete-group
    intent: Delete a group
    question: How do I permanently remove a security group from Entra ID?
  - id: list-group-members
    intent: List a group's direct members
    question: Who are the direct members of a group?
  - id: add-group-member
    intent: Add a member to a group
    question: How do I add a user to a security group?
  - id: remove-group-member
    intent: Remove a member from a group
    question: How do I take a user out of a group?
  phrasing_ops: 10
  slug: active-directory-groups-api
arazzos:
- description: Resolve a user by UPN, read their full profile, then list their group memberships and manager.
  name: Active Directory Audit User Group Memberships
  slug: active-directory-audit-user-group-memberships-workflow
- description: Create a security group, then add two existing users to it by their object IDs.
  name: Active Directory Create Group And Add Two Members
  slug: active-directory-create-group-and-add-members-workflow
- description: Create a user, create a Microsoft 365 group owned by that user, and add the user as a member.
  name: Active Directory Create Microsoft 365 Group With Owner
  slug: active-directory-create-m365-group-with-owner-workflow
- description: Resolve an application by name, read its details, and soft-delete the registration.
  name: Active Directory Decommission Application
  slug: active-directory-decommission-application-workflow
- description: Look up a user by principal name, then patch their job title and department.
  name: Active Directory Find User And Update Profile
  slug: active-directory-find-user-and-update-profile-workflow
- description: Resolve a user by UPN, remove them from a named group, then disable the account.
  name: Active Directory Offboard User From Group
  slug: active-directory-offboard-user-from-group-workflow
- description: Find an existing group by name, create a user, and add the user to that group.
  name: Active Directory Onboard User To Existing Group
  slug: active-directory-onboard-user-to-existing-group-workflow
- description: Register an application, then locate and read its service principal and app role assignments.
  name: Active Directory Provision Application With Service Principal
  slug: active-directory-provision-application-with-membership-workflow
- description: Create a user, create a security group, and add the user as a member of that group.
  name: Active Directory Provision User Into New Group
  slug: active-directory-provision-user-into-new-group-workflow
- description: Resolve a group by name, update its display name and description, then list its members and owners.
  name: Active Directory Rename Group And List Members
  slug: active-directory-rename-group-and-list-members-workflow
- description: Read the signed-in user's profile, then list their group memberships and look up their manager.
  name: Active Directory Self-Service Profile Review
  slug: active-directory-self-service-profile-review-workflow
- description: Resolve a user and two groups by name, remove the user from one group and add them to another.
  name: Active Directory Transfer User Between Groups
  slug: active-directory-transfer-user-between-groups-workflow
- description: Resolve an application by name, read it, then patch its web redirect URIs and description.
  name: Active Directory Update Application Redirect URIs
  slug: active-directory-update-application-redirect-uris-workflow
artifact_total: 101
collections:
- collection_type: postman
  name: Microsoft Graph Applications and Service Principals API
  slug: postman-active-directory-applications
- collection_type: postman
  name: Microsoft Graph Groups API
  slug: postman-active-directory-groups
- collection_type: postman
  name: Microsoft Graph Users API
  slug: postman-active-directory-users
- collection_type: open
  name: Microsoft Graph Applications and Service Principals App Role Assignments API
  slug: open-active-directory-app-role-assignments-api
- collection_type: open
  name: Microsoft Graph and Service Principals App Role Assignments Applications API
  slug: open-active-directory-applications-api
- collection_type: open
  name: Microsoft Graph Applications and Service Principals App Role Assignments Groups API
  slug: open-active-directory-groups-api
- collection_type: open
  name: Microsoft Graph Applications and Service Principals App Role Assignments Members API
  slug: open-active-directory-members-api
- collection_type: open
  name: Microsoft Graph Applications and Service Principals App Role Assignments Owners API
  slug: open-active-directory-owners-api
- collection_type: open
  name: Microsoft Graph Applications and App Role Assignments Service Principals API
  slug: open-active-directory-service-principals-api
- collection_type: open
  name: Microsoft Graph Applications and Service Principals App Role Assignments Users API
  slug: open-active-directory-users-api
common:
- group: agent
  href: https://artifacts.apis.io/active-directory/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: auth
  href: https://artifacts.apis.io/active-directory/well-known/active-directory-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/active-directory-security.txt
- group: agent
  href: https://artifacts.apis.io/active-directory/well-known/active-directory-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/active-directory-well-known.yml
- group: design
  href: https://artifacts.apis.io/active-directory/rules/active-directory-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/active-directory-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/active-directory/rules/active-directory-rules.yml
  title: ''
  type: Spectral
  url: rules/active-directory-rules.yml
- group: design
  href: https://artifacts.apis.io/active-directory/rules/active-directory-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/active-directory-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/active-directory/vocabulary/active-directory-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/active-directory-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/active-directory/data-model/active-directory-data-model.yml
  title: ''
  type: DataModel
  url: data-model/active-directory-data-model.yml
- group: operate
  href: https://artifacts.apis.io/active-directory/changelog/active-directory-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/active-directory-changelog.yml
- group: design
  href: https://artifacts.apis.io/active-directory/conventions/active-directory-conventions.yml
  title: ''
  type: Conventions
  url: conventions/active-directory-conventions.yml
- group: auth
  title: ''
  type: Compliance
  url: https://www.microsoft.com/en-us/trust-center
- group: operate
  title: ''
  type: Deprecation
  url: https://learn.microsoft.com/en-us/graph/versioning-and-support
- group: design
  href: https://artifacts.apis.io/active-directory/lifecycle/active-directory-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/active-directory-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/active-directory/errors/active-directory-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/active-directory-problem-types.yml
- group: design
  href: https://artifacts.apis.io/active-directory/conformance/active-directory-conformance.yml
  title: ''
  type: Conformance
  url: conformance/active-directory-conformance.yml
- group: agent
  href: https://artifacts.apis.io/active-directory/llms/active-directory-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/active-directory-llms.txt
- group: build
  href: https://artifacts.apis.io/active-directory/mcp/active-directory-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/active-directory-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/active-directory/mcp/active-directory-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/active-directory-mcp.yml
- group: other
  href: https://artifacts.apis.io/active-directory/hosts/active-directory-hosts.yml
  title: ''
  type: Hosts
  url: hosts/active-directory-hosts.yml
- group: build
  href: https://artifacts.apis.io/active-directory/integrations/active-directory-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/active-directory-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/active-directory/vendors/active-directory-vendors.yml
  title: ''
  type: Vendors
  url: vendors/active-directory-vendors.yml
- group: build
  href: https://artifacts.apis.io/active-directory/packages/active-directory-packages.yml
  title: ''
  type: Packages
  url: packages/active-directory-packages.yml
- group: auth
  title: ''
  type: Security
  url: https://www.microsoft.com/security
- group: other
  title: ''
  type: Leadership
  url: https://news.microsoft.com/leadership
- group: auth
  href: https://artifacts.apis.io/active-directory/security/active-directory-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/active-directory-trust-center.yml
- group: commercial
  href: https://artifacts.apis.io/active-directory/finops/active-directory-finops.yml
  title: ''
  type: FinOps
  url: finops/active-directory-finops.yml
- group: operate
  href: https://artifacts.apis.io/active-directory/rate-limits/active-directory-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/active-directory-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/active-directory/plans/active-directory-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/active-directory-plans-pricing.yml
- group: operate
  title: ''
  type: Service Status
  url: https://status.azure.com/
- group: company
  title: ''
  type: Website
  url: https://www.microsoft.com/
- group: other
  href: https://artifacts.apis.io/active-directory/capabilities/active-directory-capability-edges.yml
  title: Microsoft Active Directory Business Capability Map
  type: CapabilityMap
  url: capabilities/active-directory-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/active-directory/agentic-access/active-directory-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/active-directory-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/active-directory/security/active-directory-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/active-directory-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/active-directory/security/active-directory-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/active-directory-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/active-directory/authentication/active-directory-authentication.yml
  title: ''
  type: Authentication
  url: authentication/active-directory-authentication.yml
- group: auth
  href: https://artifacts.apis.io/active-directory/scopes/active-directory-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/active-directory-scopes.yml
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/microsoft-active-directory/overview
- group: design
  href: https://artifacts.apis.io/active-directory/arazzo/active-directory-audit-user-group-memberships-workflow.yml
  title: Active Directory Audit User Group Memberships
  type: Arazzo
  url: arazzo/active-directory-audit-user-group-memberships-workflow.yml
- group: design
  href: https://artifacts.apis.io/active-directory/arazzo/active-directory-create-group-and-add-members-workflow.yml
  title: Active Directory Create Group And Add Two Members
  type: Arazzo
  url: arazzo/active-directory-create-group-and-add-members-workflow.yml
- group: design
  href: https://artifacts.apis.io/active-directory/arazzo/active-directory-create-m365-group-with-owner-workflow.yml
  title: Active Directory Create Microsoft 365 Group With Owner
  type: Arazzo
  url: arazzo/active-directory-create-m365-group-with-owner-workflow.yml
- group: design
  href: https://artifacts.apis.io/active-directory/arazzo/active-directory-decommission-application-workflow.yml
  title: Active Directory Decommission Application
  type: Arazzo
  url: arazzo/active-directory-decommission-application-workflow.yml
- group: design
  href: https://artifacts.apis.io/active-directory/arazzo/active-directory-find-user-and-update-profile-workflow.yml
  title: Active Directory Find User And Update Profile
  type: Arazzo
  url: arazzo/active-directory-find-user-and-update-profile-workflow.yml
- group: design
  href: https://artifacts.apis.io/active-directory/arazzo/active-directory-offboard-user-from-group-workflow.yml
  title: Active Directory Offboard User From Group
  type: Arazzo
  url: arazzo/active-directory-offboard-user-from-group-workflow.yml
- group: design
  href: https://artifacts.apis.io/active-directory/arazzo/active-directory-onboard-user-to-existing-group-workflow.yml
  title: Active Directory Onboard User To Existing Group
  type: Arazzo
  url: arazzo/active-directory-onboard-user-to-existing-group-workflow.yml
- group: design
  href: https://artifacts.apis.io/active-directory/arazzo/active-directory-provision-application-with-membership-workflow.yml
  title: Active Directory Provision Application With Service Principal
  type: Arazzo
  url: arazzo/active-directory-provision-application-with-membership-workflow.yml
- group: design
  href: https://artifacts.apis.io/active-directory/arazzo/active-directory-provision-user-into-new-group-workflow.yml
  title: Active Directory Provision User Into New Group
  type: Arazzo
  url: arazzo/active-directory-provision-user-into-new-group-workflow.yml
- group: design
  href: https://artifacts.apis.io/active-directory/arazzo/active-directory-rename-group-and-list-members-workflow.yml
  title: Active Directory Rename Group And List Members
  type: Arazzo
  url: arazzo/active-directory-rename-group-and-list-members-workflow.yml
- group: design
  href: https://artifacts.apis.io/active-directory/arazzo/active-directory-self-service-profile-review-workflow.yml
  title: Active Directory Self-Service Profile Review
  type: Arazzo
  url: arazzo/active-directory-self-service-profile-review-workflow.yml
- group: design
  href: https://artifacts.apis.io/active-directory/arazzo/active-directory-transfer-user-between-groups-workflow.yml
  title: Active Directory Transfer User Between Groups
  type: Arazzo
  url: arazzo/active-directory-transfer-user-between-groups-workflow.yml
- group: design
  href: https://artifacts.apis.io/active-directory/arazzo/active-directory-update-application-redirect-uris-workflow.yml
  title: Active Directory Update Application Redirect URIs
  type: Arazzo
  url: arazzo/active-directory-update-application-redirect-uris-workflow.yml
- group: start
  title: ''
  type: Portal
  url: https://developer.microsoft.com/en-us/graph
- group: start
  title: ''
  type: GettingStarted
  url: https://learn.microsoft.com/en-us/graph/use-the-api
- group: docs
  title: ''
  type: Documentation
  url: https://learn.microsoft.com/en-us/graph/overview
- group: auth
  title: ''
  type: Authentication
  url: https://learn.microsoft.com/en-us/graph/auth/auth-concepts
- group: docs
  title: ''
  type: APIReference
  url: https://learn.microsoft.com/en-us/graph/api/overview
- group: operate
  title: ''
  type: RateLimits
  url: https://learn.microsoft.com/en-us/graph/throttling
- group: build
  title: ''
  type: SDKs
  url: https://learn.microsoft.com/en-us/graph/sdks/sdks-overview
- group: build
  title: ''
  type: CLI
  url: https://learn.microsoft.com/en-us/cli/azure/ad
- group: company
  title: ''
  type: Blog
  url: https://devblogs.microsoft.com/microsoft365dev/
- group: operate
  title: ''
  type: StatusPage
  url: https://azure.status.microsoft.com/
- group: operate
  title: ''
  type: Support
  url: https://developer.microsoft.com/en-us/graph/support
- group: commercial
  title: ''
  type: TermsOfService
  url: https://learn.microsoft.com/en-us/legal/microsoft-apis/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://privacy.microsoft.com/privacystatement
- group: commercial
  title: ''
  type: Pricing
  url: https://www.microsoft.com/en-us/security/business/microsoft-entra-pricing
- group: operate
  title: ''
  type: ChangeLog
  url: https://developer.microsoft.com/en-us/graph/changelog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/microsoftgraph
- group: operate
  title: ''
  type: StackOverflow
  url: https://stackoverflow.com/questions/tagged/microsoft-graph
- group: learn
  title: ''
  type: Training
  url: https://learn.microsoft.com/en-us/training/paths/m365-msgraph-associate/
- group: design
  href: https://artifacts.apis.io/active-directory/rules/active-directory-spectral-rules.yml
  title: ''
  type: SpectralRules
  url: rules/active-directory-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/active-directory/vocabulary/active-directory-vocabulary.yaml
  title: ''
  type: Vocabulary
  url: vocabulary/active-directory-vocabulary.yaml
- group: design
  href: https://artifacts.apis.io/active-directory/json-ld/active-directory-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/active-directory-context.jsonld
- group: commercial
  href: https://artifacts.apis.io/active-directory/terms/active-directory-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/active-directory-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/active-directory/privacy/active-directory-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/active-directory-privacy-policy.yml
- group: operate
  href: https://artifacts.apis.io/active-directory/deprecation/active-directory-deprecation-policy.yml
  title: ''
  type: DeprecationSchedule
  url: deprecation/active-directory-deprecation-policy.yml
- group: other
  href: https://artifacts.apis.io/active-directory/eligibility/active-directory-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/active-directory-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/active-directory/ai-preferences/active-directory-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/active-directory-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/active-directory/data-license/active-directory-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/active-directory-data-license.yml
created: '2024-01-01'
description: Microsoft Active Directory and Microsoft Entra ID provide identity and access management for organizations of all sizes. Microsoft Graph API is the unified REST API gateway for accessing and managing Microsoft Entra ID (formerly Azure Active Directory), including users, groups, applications, devices, conditional access policies, identity governance, and directory administration. Legacy on-premises Active Directory is managed through LDAP, Kerberos, and PowerShell protocols; cloud identity is managed through Microsoft Graph.
examples:
- key_count: 12
  name: Applications Application Example
  slug: applications-application-example
- key_count: 17
  name: Groups Group Example
  slug: groups-group-example
- key_count: 22
  name: Users User Example
  slug: users-user-example
features:
- description: Single REST endpoint (graph.microsoft.com) for all Microsoft Entra identity and directory operations.
  name: Unified Identity API
- description: Full CRUD operations for user accounts including bulk operations, license assignment, and guest management.
  name: User Lifecycle Management
- description: Create and manage security groups, Microsoft 365 groups, and dynamic membership groups.
  name: Group Management
- description: Programmatic app registration, permission configuration, and service principal management.
  name: Application Registration
- description: Create, update, and evaluate Conditional Access policies via API for Zero Trust enforcement.
  name: Conditional Access Automation
- description: Just-in-time role activation, time-bound access, and PIM policy management via API.
  name: Privileged Identity Management
- description: Access risk signals, risky users, and risk detections for automated threat response.
  name: Identity Protection
- description: Manage MFA and passwordless authentication methods registered for users.
  name: Authentication Method Management
- description: Programmatic access to audit logs, sign-in logs, and provisioning logs for SIEM integration.
  name: Audit and Sign-in Logs
- description: Access reviews, entitlement management, and lifecycle workflows for automated IAM.
  name: Identity Governance
finops:
- has_sources: true
  method: derived
  name: Microsoft Active Directory Finops
  primary_unit: user
  service_category: ''
  slug: active-directory-finops
  template: false
image: https://learn.microsoft.com/en-us/entra/media/index/active-directory.svg
integrations:
- description: Microsoft Entra ID (formerly Azure AD) is the cloud identity backbone accessed via Microsoft Graph.
  name: Azure Active Directory
- description: Microsoft Graph provides unified access to Microsoft 365 user data alongside identity operations.
  name: Microsoft 365
- description: Stream Microsoft Entra sign-in and audit logs to Azure Monitor Log Analytics for analysis.
  name: Azure Monitor
- description: Feed identity risk signals and audit logs into Microsoft Sentinel SIEM for threat hunting.
  name: Microsoft Sentinel
- description: Microsoft Graph Intune APIs integrate device management with identity policies.
  name: Intune
- description: Automate user provisioning to SaaS applications using Microsoft Entra SCIM provisioning.
  name: SCIM Providers
- description: Register and manage federated applications using SAML 2.0 and OpenID Connect via Microsoft Graph.
  name: SAML and OIDC Applications
json_schemas:
- name: AppRoleAssignment
  property_count: 8
  slug: active-directory-app-role-assignment
- name: Application
  property_count: 12
  slug: applications-application
- name: ServicePrincipal
  property_count: 12
  slug: applications-service-principal
- name: Group
  property_count: 18
  slug: groups-group
- name: PasswordProfile
  property_count: 3
  slug: users-password-profile
- name: User
  property_count: 22
  slug: users-user
json_structures:
- name: Applications Application Structure
  property_count: 0
  slug: applications-application-structure
- name: Groups Group Structure
  property_count: 0
  slug: groups-group-structure
- name: Users User Structure
  property_count: 0
  slug: users-user-structure
jsonld:
- class_count: 1
  name: Active Directory Context
  property_count: 69
  slug: active-directory-context
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.svc.cloud.microsoft requiring OAuth; 3 tools listed.
  name: Microsoft MCP Server for Enterprise
  slug: microsoft-mcp-server-for-enterprise
modified: '2026-09-16'
name: Microsoft Active Directory
nav: Providers
network: true
overview: 'Microsoft Active Directory publishes 3 API contracts, indexed on the [APIs.io](https://apis.io/) network as 25 APIs, including App Role Assignments API, Applications API, Members API, and 22 more. Tagged areas include Active Directory, Authentication, Authorization, Directory Services, and Identity and Access Management.


  The Microsoft Active Directory catalog on APIs.io includes 1 JSON-LD context and 3 Spectral governance rulesets.


  Microsoft Active Directory''s developer surface includes changelog, authentication, developer portal, getting-started guide, documentation, API reference, CLI, and 70 more developer resources.'
plans:
- name: Microsoft Active Directory Plans Pricing
  plan_count: 11
  slug: active-directory-plans-pricing
- name: Microsoft Active Directory Price Estimates
  plan_count: 0
  slug: active-directory-price-estimates
random_paper: 22
rate_limits:
- limit_count: 0
  name: Microsoft Active Directory Rate Limits
  slug: active-directory-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Microsoft Active Directory — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: active-directory-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 108
  extends:
  - spectral:oas
  name: Microsoft Active Directory API Rules
  rule_count: 67
  severity_counts:
    error: 54
    hint: 0
    info: 4
    warn: 9
  slug: active-directory-rules
- authorship: generated
  effective_rule_count: 80
  extends:
  - spectral:oas
  name: Microsoft Active Directory API Rules
  rule_count: 39
  severity_counts:
    error: 14
    hint: 0
    info: 5
    warn: 20
  slug: active-directory-spectral-rules
scopes:
- name: Microsoft Active Directory Scopes
  scope_count: 11
  slug: active-directory-scopes
  summary_line: 11 scopes · authorizationCode/clientCredentials
score:
  band: exemplar
  composite: 73.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 4.62
      facet: regulatory
      mean: 15.1
      score: 45.9
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 69.58
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 73.49
  coverage:
    artifact_dirs: 48
    catalog_earned: 76.0
    catalog_earned_first_party: 12.0
    catalog_gap: 39.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 85.1
    contract_governance: 31.8
    contract_quality: 76.9
    developer_ergonomics: 75.0
    discoverability: 83.3
    operational_transparency: 47.6
  previous_composite: 73.5
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 8
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 45.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/active-directory/active-directory-2026-07-25T181526.png
security:
- kind: authentication
  name: Microsoft Active Directory Authentication
  slug: active-directory-authentication
  summary_line: oauth2 · 1 scheme
- kind: domain-security
  name: Microsoft Active Directory Domain Security
  slug: active-directory-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Microsoft Active Directory Vulnerability Disclosure
  slug: active-directory-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: Microsoft Active Directory Trust Center
  slug: active-directory-trust-center
  summary_line: GDPR
skill_count: 2
skills:
- name: offboard-user
  slug: active-directory-offboard-user
  url: https://artifacts.apis.io/active-directory/skills/active-directory-offboard-user.md
- name: onboard-user
  slug: active-directory-onboard-user
  url: https://artifacts.apis.io/active-directory/skills/active-directory-onboard-user.md
slug: active-directory
tags:
- Active Directory
- Authentication
- Authorization
- Directory Services
- Identity and Access Management
- Microsoft Entra
- Zero Trust
use_cases:
- description: Automate user account creation, attribute updates, and deprovisioning for HR-driven identity lifecycle.
  name: User Provisioning Automation
- description: Programmatically deploy and manage Conditional Access policies across the organization.
  name: Zero Trust Policy Enforcement
- description: Stream audit logs and sign-in events to security information and event management systems.
  name: SIEM Integration
- description: Automate app registration, permission grants, and app role assignments for developer self-service.
  name: Application Access Management
- description: Detect and respond to risky sign-ins and compromised accounts via Identity Protection APIs.
  name: Identity Risk Remediation
- description: Generate access reviews, entitlement reports, and audit logs for regulatory compliance.
  name: Compliance Reporting
- description: Enforce just-in-time privileged access and audit role assignments via PIM APIs.
  name: Privileged Access Governance
website: https://www.microsoft.com/
---
