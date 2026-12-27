---
access_model:
  confidence: medium
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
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
    cli: half
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: false
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 43.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 404
  human_in_the_loop: 7
  name: Mend Agentic Access
  operation_count: 796
  slug: mend-agentic-access
  summary_line: 796 operations · 404 acting · 7 human-in-the-loop
api_count: 1
apis:
- baseURL: https://api-saas.mend.io
  baseurl_source: declared
  description: The Access Management API from Mend — 5 operation(s) for access management.
  name: Mend Access Management API
  phrasing_intents:
  - id: logout
    intent: Log out and revoke the refresh token
    question: How do I log out a user and invalidate their refresh token?
  - id: loginAuth0
    intent: Log in with an Auth0 code (v3.0)
    question: How do I log in to Mend using an Auth0 authorization code?
  - id: refreshAccessToken
    intent: Refresh the access token from a v3.0 refresh token
    question: How do I get a new access token using a refresh token on v3.0?
  - id: login
    intent: Log in with email and user key (v3.0)
    question: How do I sign in a user with their email and user key on v3.0?
  - id: loginByAuth0Token
    intent: Log in with an Auth0 code (v2.0)
    question: How do I log in to Mend using an Auth0 authorization code on v2.0?
  - id: loginAuth0_1
    intent: Log in with an Auth0 code
    question: How do I exchange an Auth0 authorization code for a Mend access token?
  - id: refreshAccessToken_1
    intent: Refresh a JWT access token
    question: How do I get a new access token when the old one expires?
  - id: login_1
    intent: Sign in with email and user key
    question: How do I authenticate a user using their email and personal user key?
  phrasing_ops: 9
  slug: mend-access-management-api
- baseURL: https://api-saas.mend.io
  baseurl_source: declared
  description: The Access Management - Organizations API from Mend — 2 operation(s) for access management - organizations.
  name: Mend Access Management - Organizations API
  phrasing_intents:
  - id: getUserDomains
    intent: List organizations I belong to
    question: Which Mend organizations is my user a member of?
  - id: changeDomain
    intent: Switch to a different organization
    question: How do I get a JWT token for a different organization?
  phrasing_ops: 2
  slug: mend-access-management-organizations-api
- baseURL: https://api-saas.mend.io
  baseurl_source: declared
  description: The Administration - Groups API from Mend — 6 operation(s) for administration - groups.
  name: Mend Administration - Groups API
  phrasing_intents:
  - id: getGroupRoles
    intent: List the roles assigned to a group
    question: Which roles are assigned to a particular group in my organization?
  - id: removeGroupRoles
    intent: Remove a role from a group
    question: How do I take a role away from a group?
  - id: addGroupRoles
    intent: Assign a role to a group
    question: How do I give a group a role over a specific scope?
  - id: getGroup
    intent: Get a group's details
    question: What are the name and description of a group?
  - id: updateGroup
    intent: Update a group's name or description
    question: How do I rename a group?
  - id: deleteGroup
    intent: Delete a group
    question: How do I delete a group?
  - id: getGroupUsers
    intent: List the users in a group
    question: Who are the members of a particular group?
  - id: addUsersToGroup
    intent: Add users to a group
    question: How do I add several users to a group at once?
  phrasing_ops: 16
  slug: mend-administration-groups-api
- baseURL: https://api-saas.mend.io
  baseurl_source: declared
  description: The Administration - Labels API from Mend — 2 operation(s) for administration - labels.
  name: Mend Administration - Labels API
  phrasing_intents:
  - id: renameLabel
    intent: Rename an existing label
    question: How do I change the name of a label that already exists?
  - id: deleteLabel
    intent: Remove a label definition
    question: How do I delete a label definition I no longer use?
  - id: getLabels
    intent: List all labels in an organization
    question: What labels are defined in my organization?
  - id: createLabel
    intent: Add a new label definition
    question: How do I add a new label to my organization?
  phrasing_ops: 4
  slug: mend-administration-labels-api
- baseURL: https://api-saas.mend.io
  baseurl_source: declared
  description: The Administration - Users API from Mend — 5 operation(s) for administration - users.
  name: Mend Administration - Users API
  phrasing_intents:
  - id: unblockUser
    intent: Unblock a user in the organization
    question: How do I unblock a user who was locked out of the organization?
  - id: blockUser
    intent: Block a user in the organization
    question: How do I lock out a user from our organization?
  - id: inviteUser
    intent: Invite a user to join the organization
    question: How do I invite a colleague to join our organization?
  - id: checkIfSsoLoginEnforced
    intent: Check whether SSO login is enforced for a user
    question: Is single sign-on required for a particular user?
  - id: getUsersPaginated
    intent: List users in an organization
    question: Who are the users in our organization?
  - id: removeUser
    intent: Remove a user from the organization
    question: How do I delete a user from our organization?
  phrasing_ops: 6
  slug: mend-administration-users-api
- baseURL: https://api-saas.mend.io
  baseurl_source: declared
  description: The Alerts - Product API from Mend — 3 operation(s) for alerts - product.
  name: Mend Alerts - Product API
  phrasing_intents:
  - id: updateSecurityAlert_3
    intent: Update security alerts by project/library CVE
    question: How do I mark security alerts as resolved for a product's projects and libraries?
  - id: updateMultipleRootLibrarySecurityAlerts_1
    intent: Update security alerts for root libraries
    question: How do I update security alerts for several root libraries at once?
  - id: updateMultipleLibrarySecurityAlerts
    intent: Update security alerts for libraries
    question: Can I mark security alerts as not violating for several libraries at once?
  - id: getSecurityVulnerabilityAlerts_1
    intent: List all security alerts for a product
    question: What security vulnerabilities are open across my product?
  - id: updateSecurityAlert_4
    intent: Update several security alerts by UUID
    question: How do I resolve a batch of security alerts by their UUIDs?
  - id: getRootLibrarySecurityVulnerabilityAlerts_1
    intent: List security alerts grouped by root library
    question: Which root libraries have security vulnerabilities in my product?
  - id: getLibrarySecurityVulnerabilityAlerts_2
    intent: List security alerts grouped by library
    question: Which individual libraries in my product have security alerts?
  - id: getLegalAndComplianceAlerts_2
    intent: List legal and compliance alerts
    question: What legal and compliance alerts does my product have?
  phrasing_ops: 8
  slug: mend-alerts-product-api
- baseURL: https://api-saas.mend.io
  baseurl_source: declared
  description: The Alerts - Project API from Mend — 6 operation(s) for alerts - project.
  name: Mend Alerts - Project API
  phrasing_intents:
  - id: updateSecurityAlert
    intent: Update a security alert by library and CVE
    question: How do I change the status of a security alert for one library and CVE?
  - id: updateSecurityAlert_1
    intent: Update a project security alert by alert UUID
    question: How do I close a specific security alert in a project?
  - id: updateRootLibrarySecurityAlert
    intent: Update a root library's security alert
    question: How do I change the status of a security alert on a root library?
  - id: updateMultipleRootLibrarySecurityAlerts
    intent: Update security alerts for several root libraries
    question: How do I change the status of security alerts across several root libraries at once?
  - id: updateLibrarySecurityAlert
    intent: Update status of a library's security alerts
    question: How do I mark all security alerts on one library in a project as ignored or resolved?
  - id: getSecurityVulnerabilityAlerts
    intent: List a project's security vulnerability alerts
    question: What security vulnerabilities does my project have?
  - id: updateSecurityAlert_2
    intent: Update several security alerts in a project
    question: How do I close multiple security alerts in one request?
  - id: updateLegalAndComplianceAlert
    intent: Update a legal and compliance alert
    question: How do I close a licensing issue alert?
  phrasing_ops: 14
  slug: mend-alerts-project-api
- baseURL: https://api-saas.mend.io
  baseurl_source: declared
  description: The Applications API from Mend — 8 operation(s) for applications.
  name: Mend Applications API
  phrasing_intents:
  - id: updateMultipleProjectViolationSla_2
    intent: Set SLA dates for several application findings
    question: Can I set SLA dates for many findings in one request?
  - id: getProductLabels
    intent: List labels on an application
    question: What labels are attached to an application?
  - id: addApplicationLabel
    intent: Add a label to an application
    question: How do I tag an application with a new label?
  - id: assignProductLabel
    intent: Assign an existing label to an application
    question: Can I attach a label I already created to an application?
  - id: removeProductLabel
    intent: Remove a label from an application
    question: How do I take a label off an application?
  - id: getApplicationSummaries
    intent: Get statistics for applications
    question: What are the statistics for a set of applications?
  - id: getOrganizationApplications
    intent: List an organization's applications
    question: Which applications does my organization have?
  - id: createApplication
    intent: Create an application
    question: How do I create a new application?
  phrasing_ops: 15
  slug: mend-applications-api
- baseURL: https://api-saas.mend.io
  baseurl_source: declared
  description: The Asynchronous Process Control API from Mend — 1 operation(s) for asynchronous process control.
  name: Mend Asynchronous Process Control API
  phrasing_intents:
  - id: getReportStatus_2
    intent: Check an asynchronous process status
    question: Has my background policy apply finished?
  phrasing_ops: 1
  slug: mend-asynchronous-process-control-api
- baseURL: https://api-saas.mend.io
  baseurl_source: declared
  description: The CustomAttribute - Organization API from Mend — 2 operation(s) for customattribute - organization.
  name: Mend CustomAttribute - Organization API
  phrasing_intents:
  - id: setCustomAttributeValue_2
    intent: Set a custom attribute value on a library
    question: How do I change the value of a custom attribute on a library?
  - id: getCustomAttributes
    intent: List custom attributes in an organization
    question: What custom attributes exist in my organization?
  phrasing_ops: 2
  slug: mend-customattribute-organization-api
- baseURL: https://api-saas.mend.io
  baseurl_source: declared
  description: The CustomAttribute - Product API from Mend — 1 operation(s) for customattribute - product.
  name: Mend CustomAttribute - Product API
  phrasing_intents:
  - id: setCustomAttributeValue_1
    intent: Set a custom attribute value on a library
    question: How do I set a custom attribute value for a library?
  phrasing_ops: 1
  slug: mend-customattribute-product-api
- baseURL: https://api-saas.mend.io
  baseurl_source: declared
  description: The CustomAttribute - Project API from Mend — 1 operation(s) for customattribute - project.
  name: Mend CustomAttribute - Project API
  phrasing_intents:
  - id: setCustomAttributeValue
    intent: Set a library custom attribute value
    question: How do I change a custom attribute on a library?
  phrasing_ops: 1
  slug: mend-customattribute-project-api
- baseURL: https://api-saas.mend.io
  baseurl_source: declared
  description: The domain-controller API from Mend — 1 operation(s) for domain-controller.
  name: Mend Domain Controller API
  phrasing_intents:
  - id: getProjectScanSummaryReceiverUsers
    intent: List users who get scan summaries
    question: Who receives the project's security scan summary emails?
  - id: getProjectScanSummaryEmailRecipients
    intent: List non-admins who get scan summary emails
    question: Which regular users are allowed to view a project's scan summary?
  - id: getProjectAdmins
    intent: List project admins
    question: Who are the admins of a project?
  - id: getUserManagedDomains
    intent: List organizations I administer
    question: Which organizations am I an admin of?
  phrasing_ops: 4
  slug: mend-domain-controller-api
- baseURL: https://api-saas.mend.io
  baseurl_source: declared
  description: The Entities - Organization API from Mend — 7 operation(s) for entities - organization.
  name: Mend Entities - Organization API
  phrasing_intents:
  - id: getEntity_2
    intent: Get an organization
    question: What details are stored for one organization?
  - id: updateDomain
    intent: Rename an organization
    question: How do I rename an organization?
  - id: removeEntity_2
    intent: Delete an organization
    question: How do I delete an organization?
  - id: getProjects_1
    intent: List an organization's projects
    question: Which projects does my organization have?
  - id: createProject_2
    intent: Create a project with a new product
    question: How do I create a project that also gets a new product?
  - id: getProducts
    intent: List an organization's products
    question: What products exist in my organization?
  - id: createProduct
    intent: Create a product
    question: How do I create a new product?
  - id: getUserDomains
    intent: List organizations I belong to
    question: Which organizations is my user a member of?
  phrasing_ops: 17
  slug: mend-entities-organization-api
- baseURL: https://api-saas.mend.io
  baseurl_source: declared
  description: The Entities - Product API from Mend — 2 operation(s) for entities - product.
  name: Mend Entities - Product API
  phrasing_intents:
  - id: getEntity_1
    intent: Get a product by its token
    question: How do I look up a product's details using its product token?
  - id: updateProduct
    intent: Rename a product
    question: Can I rename a product after it's created?
  - id: removeEntity_1
    intent: Delete a product
    question: How do I delete a product I no longer use?
  - id: getProjects
    intent: List a product's projects
    question: Which projects belong to a given product?
  - id: createProject_1
    intent: Create a project in a product
    question: How do I create a new project inside a product?
  phrasing_ops: 5
  slug: mend-entities-product-api
- baseURL: https://api-saas.mend.io
  baseurl_source: declared
  description: The Entities - Project API from Mend — 3 operation(s) for entities - project.
  name: Mend Entities - Project API
  phrasing_intents:
  - id: changeAssignment
    intent: Reassign a project to a product
    question: How do I move a project from one product to another?
  - id: getEntity
    intent: Get a project
    question: What are the details of a project?
  - id: updateProject
    intent: Rename a project
    question: How do I rename a project?
  - id: removeEntity
    intent: Delete a project
    question: How do I delete a project?
  - id: getVitals
    intent: Get basic information about a project
    question: What basic information is available for a project?
  phrasing_ops: 5
  slug: mend-entities-project-api
- baseURL: https://api-saas.mend.io
  baseurl_source: declared
  description: The General Info - Licenses API from Mend — 2 operation(s) for general info - licenses.
  name: Mend General Info - Licenses API
  phrasing_intents:
  - id: getLicenseDetails
    intent: Get details of one license
    question: What details are stored for a specific license?
  - id: getLicenseDetailsUuid
    intent: Get a license by UUID
    question: Can I fetch a license using its UUID instead of its name?
  - id: getAllLicenses
    intent: List all licenses
    question: Which licenses are known in the system?
  phrasing_ops: 3
  slug: mend-general-info-licenses-api
- baseURL: https://api-saas.mend.io
  baseurl_source: declared
  description: The General Info - Permissions API from Mend — 1 operation(s) for general info - permissions.
  name: Mend General Info - Permissions API
  phrasing_intents:
  - id: getAvailableRolePermissions
    intent: List my permissions grouped by role
    question: Which permissions do I have, grouped by role?
  - id: getAvailablePermissions
    intent: List every permission available
    question: What permissions exist in Mend?
  phrasing_ops: 2
  slug: mend-general-info-permissions-api
- baseURL: https://api-saas.mend.io
  baseurl_source: declared
  description: The General Info - Vulnerabilities API from Mend — 2 operation(s) for general info - vulnerabilities.
  name: Mend General Info - Vulnerabilities API
  phrasing_intents:
  - id: getVulnerabilityRemediationProposals
    intent: Get remediation proposals for one vulnerability
    question: What remediation steps are recommended for a specific CVE?
  - id: getVulnerabilityProfile
    intent: Get a vulnerability's profile
    question: What is the full profile of a given CVE?
  - id: getVulnerabilitiesRemediationProposals
    intent: Get remediation proposals for many vulnerabilities
    question: Can I get remediation proposals for several vulnerabilities at once?
  phrasing_ops: 3
  slug: mend-general-info-vulnerabilities-api
- baseURL: https://api-saas.mend.io
  baseurl_source: declared
  description: The Integrations API from Mend — 1 operation(s) for integrations.
  name: Mend Integrations API
  phrasing_intents:
  - id: getWizIntegration
    intent: Get the Wiz integration credentials
    question: What encrypted credentials does my organization use for Wiz?
  - id: createWizIntegration
    intent: Create a Wiz integration
    question: How do I connect Mend to Wiz for vulnerability management?
  - id: createServicenowIntegration
    intent: Generate a ServiceNow integration token
    question: How do I get a token to integrate Mend with ServiceNow?
  - id: createPortIntegration
    intent: Generate a Port.io integration token
    question: Can I generate a Port.io integration token for Mend?
  - id: createAdviseForPersonalIDEIntegrationToken
    intent: Generate a personal Advise for IDE token
    question: How do I generate a token for the personal Advise for IDE integration?
  - id: createMDCIntegration
    intent: Generate an MDC integration token
    question: Can I generate an MDC integration token for Mend?
  - id: createIssueTrackerIntegrationToken
    intent: Generate an issue tracker integration token
    question: How do I get a token for the issue tracker integration?
  - id: createInvictiIntegration
    intent: Generate an Invicti integration token
    question: Can I generate an Invicti integration token for Mend?
  phrasing_ops: 27
  slug: mend-integrations-api
- baseURL: https://api-saas.mend.io
  baseurl_source: declared
  description: The Library - Organization API from Mend — 10 operation(s) for library - organization.
  name: Mend Library - Organization API
  phrasing_intents:
  - id: revertLicenseReferencesBFF
    intent: Revert a library's license to its original state
    question: How do I undo a license change on a library?
  - id: revertLicenseReferences_2
    intent: Revert a library's license via DELETE
    question: Is there a DELETE call to restore a library's license?
  - id: getLibraryNotices_2
    intent: Get a library's notice text
    question: What notice text is set on a library?
  - id: setLibraryNotice_2
    intent: Set or edit a library's notice
    question: How do I add a custom notice to a library?
  - id: addLicenseReference_2
    intent: Assign a license to a library
    question: How do I assign a license to a library?
  - id: setLibraryCopyright_2
    intent: Set or edit a library's copyright
    question: How do I set a copyright statement on a library?
  - id: revertLibraryCopyright_2
    intent: Revert a library's copyright to its original
    question: How do I restore a library's copyright to its original text?
  - id: getDueDiligenceInfoByMultipleContexts
    intent: Get due diligence info across projects
    question: How do I get license due diligence info for several projects at once?
  phrasing_ops: 17
  slug: mend-library-organization-api
- baseURL: https://api-saas.mend.io
  baseurl_source: declared
  description: The Library - Product API from Mend — 6 operation(s) for library - product.
  name: Mend Library - Product API
  phrasing_intents:
  - id: revertLicenseReferences_1
    intent: Revert a library's license reference
    question: How do I undo a license reference I added to a library?
  - id: getLibraryNotices_1
    intent: Get notices set on a library
    question: What notices are set on a library?
  - id: setLibraryNotice_1
    intent: Set a notice on a library
    question: How do I add a notice to a library?
  - id: addLicenseReference_1
    intent: Assign a license to a library
    question: How do I assign a license reference to a library?
  - id: setLibraryCopyright_1
    intent: Override a library's copyright
    question: How do I override the copyright on a library?
  - id: revertLibraryCopyright_1
    intent: Revert a library's copyright to its original
    question: How do I remove a custom copyright and restore the original?
  - id: addCommercialLicenseReference_1
    intent: Mark libraries as commercial
    question: How do I mark a library as commercial?
  - id: getLibrariesByProjectIds
    intent: Get libraries used by project IDs
    question: Which libraries are used by a list of projects?
  phrasing_ops: 17
  slug: mend-library-product-api
- baseURL: https://api-saas.mend.io
  baseurl_source: declared
  description: The Library - Project API from Mend — 5 operation(s) for library - project.
  name: Mend Library - Project API
  phrasing_intents:
  - id: revertLicenseReferences
    intent: Revert a library's license reference
    question: How do I undo a license reference I added to a library?
  - id: getLibraryNotices
    intent: Get a library's notices
    question: What notices are set on a library?
  - id: setLibraryNotice
    intent: Set a library's notice text
    question: How do I add a note to a library?
  - id: addLicenseReference
    intent: Assign a license to a library
    question: How do I assign a license to a library?
  - id: setLibraryCopyright
    intent: Override a library's copyright
    question: How do I override the copyright on a library?
  - id: revertLibraryCopyright
    intent: Revert a library's copyright
    question: How do I restore a library's original copyright?
  - id: addCommercialLicenseReference
    intent: Mark libraries as commercial
    question: How do I mark a library as commercial?
  - id: getProjectLibraryVulnerabilityTraces
    intent: Trace a vulnerability through a library
    question: How do I see how a vulnerability flows through a library in my project?
  phrasing_ops: 19
  slug: mend-library-project-api
- baseURL: https://api-saas.mend.io
  baseurl_source: declared
  description: The Library - Source Files API from Mend — 2 operation(s) for library - source files.
  name: Mend Library - Source Files API
  phrasing_intents:
  - id: sendRequestResolution
    intent: Request support for library origin selection
    question: How do I ask Mend support to pick the right open source library for a source file?
  - id: getMendSuggestions
    intent: Get Mend library suggestions for files
    question: What Mend library suggestions exist for a set of source files?
  - id: getSourceFiles
    intent: Get source files inventory for projects or products
    question: Which open source libraries are used in my projects and products?
  - id: changeSourceFilesOrigin
    intent: Change the origin of source files
    question: How do I change which library a source file is attributed to?
  - id: getSourceFiles_1
    intent: Get a project's source files inventory
    question: Which libraries and source files are in a specific project?
  - id: getSourceFiles_2
    intent: Get a product's source files inventory
    question: Where are the source files of the libraries in a product located?
  - id: searchForMatch
    intent: Search for library matches across the organization
    question: Which open source library matches a given source file?
  phrasing_ops: 7
  slug: mend-library-source-files-api
- baseURL: https://api-saas.mend.io
  baseurl_source: declared
  description: The Policies - Organization API from Mend — 4 operation(s) for policies - organization.
  name: Mend Policies - Organization API
  phrasing_intents:
  - id: getContextPolicy_2
    intent: Get one organization policy
    question: How do I read a single policy on my organization?
  - id: updatePolicy_2
    intent: Update an organization policy
    question: How do I change the filter or action of an existing policy?
  - id: deletePolicy_2
    intent: Delete an organization policy
    question: How do I remove a policy from my organization?
  - id: updatePriorities_2
    intent: Reorder organization policies
    question: How do I change which policies are evaluated first?
  - id: autoPrioritize_2
    intent: Auto-prioritize organization policies
    question: How do I have policies auto-prioritized by reject, conditional approval, reassign and approve?
  - id: applyOnInventory_2
    intent: Apply organization policies to inventory
    question: How do I apply my organization's policies to the inventory?
  - id: getContextPolicies_2
    intent: List organization policies
    question: What policies exist in my organization?
  - id: createPolicy_2
    intent: Create an organization policy
    question: How do I create a new policy that blocks or approves inventory?
  phrasing_ops: 8
  slug: mend-policies-organization-api
- baseURL: https://api-saas.mend.io
  baseurl_source: declared
  description: The Policies - Product API from Mend — 4 operation(s) for policies - product.
  name: Mend Policies - Product API
  phrasing_intents:
  - id: getContextPolicy_1
    intent: Get one policy on a product
    question: How do I read a single policy on a product?
  - id: updatePolicy_1
    intent: Update a product policy
    question: How do I change the filter or action of a policy on a product?
  - id: deletePolicy_1
    intent: Delete a product policy
    question: How do I remove a policy from a product?
  - id: updatePriorities_1
    intent: Set the priority order of product policies
    question: How do I change the order policies are evaluated in a product?
  - id: autoPrioritize_1
    intent: Auto-prioritize a product's policies
    question: How do I have product policies ranked reject > conditional approval > reassign > approve automatically?
  - id: applyOnInventory_1
    intent: Apply product policies to inventory
    question: How do I apply a product's policies to its inventory?
  - id: getContextPolicies_1
    intent: List a product's policies
    question: What policies are configured on a product?
  - id: createPolicy_1
    intent: Create a policy on a product
    question: How do I create a new policy on a product?
  phrasing_ops: 8
  slug: mend-policies-product-api
- baseURL: https://api-saas.mend.io
  baseurl_source: declared
  description: The Policies - Project API from Mend — 4 operation(s) for policies - project.
  name: Mend Policies - Project API
  phrasing_intents:
  - id: getContextPolicy
    intent: Get one policy in a project
    question: How do I see the filter and action of one policy in a project?
  - id: updatePolicy
    intent: Update a project policy
    question: How do I change the filter or action of a policy in a project?
  - id: deletePolicy
    intent: Delete a project policy
    question: How do I remove a policy from a project?
  - id: updatePriorities
    intent: Reorder project policies
    question: How do I change the order in which project policies are evaluated?
  - id: autoPrioritize
    intent: Auto-prioritize project policies
    question: How do I set project policies to auto-prioritize in reject-conditional-approve-reassign-approve order?
  - id: createPolicyIssue
    intent: Create an issue for a project policy
    question: How do I open a new issue against a policy in a project?
  - id: applyOnInventory
    intent: Apply project policies to inventory
    question: How do I apply a project's policies to its inventory?
  - id: getContextPolicies
    intent: List a project's policies
    question: What policies are configured in a project?
  phrasing_ops: 9
  slug: mend-policies-project-api
- baseURL: https://api-saas.mend.io
  baseurl_source: declared
  description: The product-attribution-report-controller API from Mend — 1 operation(s) for product-attribution-report-controller.
  name: Mend Product Attribution Report Controller API
  phrasing_intents:
  - id: deleteAttributionReportLibrarySettings
    intent: Delete attribution report settings
    question: How do I stop the attribution report from using certain library settings?
  phrasing_ops: 1
  slug: mend-product-attribution-report-controller-api
- baseURL: https://api-saas.mend.io
  baseurl_source: declared
  description: The project-attribution-report-controller API from Mend — 1 operation(s) for project-attribution-report-controller.
  name: Mend Project Attribution Report Controller API
  phrasing_intents:
  - id: updateAttributionReportLibrarySettings
    intent: Exclude libraries from the attribution report
    question: How do I stop a library from showing up in the attribution report?
  phrasing_ops: 1
  slug: mend-project-attribution-report-controller-api
- baseURL: https://api-saas.mend.io
  baseurl_source: declared
  description: The Projects API from Mend — 11 operation(s) for projects.
  name: Mend Projects API
  phrasing_intents:
  - id: updateMultipleProjectViolationSla_1
    intent: Update SLA for several project findings
    question: Can I change the SLA on multiple findings in one project at once?
  - id: getProjectLabels
    intent: List labels on a project
    question: What labels are attached to a project?
  - id: addProjectLabel
    intent: Add a label to a project
    question: How do I tag a project with a namespace and value?
  - id: importContainerSbom
    intent: Import a container SBOM into a project
    question: How do I upload a CycloneDX or SPDX SBOM for a container image?
  - id: createViolationsForScan
    intent: Create findings for a scan
    question: How do I turn the findings from a scan into project violations?
  - id: getProjectSummaries
    intent: Get statistics for several projects
    question: What are the statistics for a list of projects?
  - id: getOrganizationProjects
    intent: List projects in an organization
    question: Which projects does my organization have?
  - id: createProject
    intent: Create a project in an organization
    question: How do I create a new project in an organization?
  phrasing_ops: 17
  slug: mend-projects-api
- baseURL: https://api-saas.mend.io
  baseurl_source: declared
  description: The Reports API from Mend — 43 operation(s) for reports.
  name: Mend Reports API
  phrasing_intents:
  - id: exportUnifiedFindingsReport
    intent: Export a unified findings report for a project
    question: How do I export all findings across a project's engines in one report?
  - id: exportImgFindingsReport
    intent: Export an image due diligence report
    question: How do I generate a due diligence report for a container image project?
  - id: exportImgAttributionReport
    intent: Export an image attribution report
    question: How do I get a license attribution report for a container image project?
  - id: exportImgSbomReport
    intent: Export an image SBOM report
    question: How do I export the SBOM for a container image project?
  - id: exportCodeSuppressionsReport
    intent: Export a code suppression report
    question: How do I export the suppression list for a code project?
  - id: exportCodeResolvedReport
    intent: Export resolved code findings
    question: How do I export findings that were resolved in a code project?
  - id: exportCodeFindingsReport
    intent: Export code findings
    question: How do I export all findings from a code project?
  - id: exportCodeComplianceReport
    intent: Export a code compliance report
    question: How do I export a code compliance report against a standard?
  phrasing_ops: 63
  slug: mend-reports-api
- baseURL: https://api-saas.mend.io
  baseurl_source: declared
  description: The Scans API from Mend — 6 operation(s) for scans.
  name: Mend Scans API
  phrasing_intents:
  - id: getTags
    intent: List tags on a scan
    question: What tags are set on a specific scan?
  - id: addTagOverride
    intent: Replace a scan tag
    question: How do I overwrite an existing tag on a scan?
  - id: addTag
    intent: Add a new tag to a scan
    question: Can I add a brand-new tag to a scan?
  - id: removeTag
    intent: Remove a scan tag
    question: How do I remove a tag from a scan?
  - id: getScan
    intent: Get a scan's status and details
    question: What is the current status of a scan?
  - id: updateScan
    intent: Update a scan's status or visibility
    question: Can I change a scan's status or progress?
  - id: getScanSummaries
    intent: Get statistics for application scans
    question: What does each of my application scans contain?
  - id: getScanSummaries_2
    intent: List scans in a project
    question: Which scans have been run in a project?
  phrasing_ops: 16
  slug: mend-scans-api
- baseURL: https://api-saas.mend.io
  baseurl_source: declared
  description: The Settings - In-House API from Mend — 4 operation(s) for settings - in-house.
  name: Mend Settings - In-House API
  phrasing_intents:
  - id: updateInHouseRule
    intent: Update one in-house library rule
    question: How do I change the regex of one in-house rule?
  - id: deleteInHouseRule
    intent: Delete one in-house library rule
    question: How do I remove a single in-house rule?
  - id: updateAllowListRulesSettings
    intent: Update many in-house rules at once
    question: How do I bulk update the pattern-matching rules of several in-house rules?
  - id: addInHouseRules
    intent: Create several in-house library rules
    question: How do I add many in-house rules in one request?
  - id: deleteInHouseRules
    intent: Delete several in-house library rules
    question: How do I remove multiple in-house rules at once?
  - id: applyWhiteListRules_1
    intent: Apply in-house rules to an organization
    question: How do I apply my in-house rules to an organization after creating them?
  - id: getOrgProprietaryRules
    intent: List in-house library rules
    question: Which libraries are on my in-house list?
  - id: addProprietaryRule
    intent: Create one in-house library rule
    question: How do I add a single library to my in-house list?
  phrasing_ops: 8
  slug: mend-settings-in-house-api
- baseURL: https://api-saas.mend.io
  baseurl_source: declared
  description: The Settings - Whitelist API from Mend — 4 operation(s) for settings - whitelist.
  name: Mend Settings - Whitelist API
  phrasing_intents:
  - id: updateOrgWhiteListSettings
    intent: Update one whitelist rule
    question: How do I change the regex or description of a single whitelist rule?
  - id: deleteOrgWhiteListSettings
    intent: Delete one whitelist rule
    question: How do I remove a single whitelist rule?
  - id: updateWhiteListRulesSettings
    intent: Update an organization's whitelist rule settings
    question: How do I change the vulnerability score thresholds and actions applied to whitelisted libraries in Mend?
  - id: addWhiteListRulesSettings
    intent: Add several whitelist rules
    question: How do I add a batch of new whitelist rules for libraries?
  - id: deleteWhiteListRulesSettings
    intent: Clear all whitelist rules
    question: How do I remove every whitelist rule from an organization?
  - id: applyWhiteListRules
    intent: Apply whitelist rules to inventory
    question: How do I apply the current whitelist rules to my existing inventory?
  - id: getOrgWhiteListSettings
    intent: List all whitelist rules
    question: Which libraries are currently on the whitelist?
  - id: addOrgWhiteListSettings
    intent: Add one whitelist rule
    question: How do I add a single library to the whitelist?
  phrasing_ops: 8
  slug: mend-settings-whitelist-api
- baseURL: https://api-saas.mend.io
  baseurl_source: declared
  description: The Summary - Organization API from Mend — 12 operation(s) for summary - organization.
  name: Mend Summary - Organization API
  phrasing_intents:
  - id: getOrganizationSummary
    intent: Get organization statistics
    question: How many vulnerabilities and alerts does my organization have?
  - id: getScanCountPerAgent
    intent: Count scans per agent
    question: How many scans has each agent run in the last 30 days?
  - id: getVulnerableLibsCountByProjects
    intent: Count vulnerable libraries per project
    question: How many vulnerable libraries are in each of my projects?
  - id: getLibsCountByProjects
    intent: Count an organization's libraries per project
    question: How many open source libraries does each project in my organization use?
  - id: getInHouseLibrariesByProjects
    intent: Count in-house libraries per project
    question: How many in-house libraries does each project in my organization contain?
  - id: getVulnerableLibsCountByProducts
    intent: Count vulnerable libraries per product
    question: How many vulnerable libraries are in each of my products?
  - id: getOrganizationAffectedProductsPerVulnerability
    intent: List products affected by a CVE
    question: Which of my products are affected by a given CVE?
  - id: getLibsCountByProducts
    intent: Count an organization's libraries per product
    question: How many open source libraries does each product in my organization use?
  phrasing_ops: 15
  slug: mend-summary-organization-api
- baseURL: https://api-saas.mend.io
  baseurl_source: declared
  description: The Update Request API from Mend — 1 operation(s) for update request.
  name: Mend Update Request API
  phrasing_intents:
  - id: uploadUpdateRequest
    intent: Upload a project for update request scanning
    question: How do I send a project's files and packages to Mend for an update request?
  - id: getRequestState
    intent: Check an update request's processing status
    question: Has Mend finished processing my update request?
  phrasing_ops: 2
  slug: mend-update-request-api
- baseURL: https://api-saas.mend.io
  baseurl_source: declared
  description: The User Management - Groups API from Mend — 5 operation(s) for user management - groups.
  name: Mend User Management - Groups API
  phrasing_intents:
  - id: getGroup_1
    intent: Get an organization group
    question: What are the details of a group in my organization?
  - id: updateGroup_1
    intent: Update an organization group
    question: How do I rename or redescribe a group?
  - id: deleteGroup_1
    intent: Delete an organization group
    question: How do I remove a group from my organization?
  - id: getGroupUsers_1
    intent: List users in a group
    question: Who belongs to a particular group?
  - id: addUsersToGroup_1
    intent: Add users to a group
    question: How do I add several users to a group at once?
  - id: getGroupRoles_1
    intent: List the roles on a group
    question: Which roles are assigned to a particular group?
  - id: addGroupRoles_1
    intent: Create a role for a group
    question: How do I create a new role for a group?
  - id: removeGroupRoles_1
    intent: Remove roles from a group
    question: How do I take a role away from a Mend group?
  phrasing_ops: 11
  slug: mend-user-management-groups-api
- baseURL: https://api-saas.mend.io
  baseurl_source: declared
  description: The User Management - Roles And Permissions API from Mend — 3 operation(s) for user management - roles and permissions.
  name: Mend User Management - Roles And Permissions API
  phrasing_intents:
  - id: getUserPermissions_2
    intent: List my permissions in a project
    question: Which actions am I allowed to do in a Mend product project?
  - id: getSessionUserRoles
    intent: List users and roles in a product
    question: Who has which roles in a product?
  - id: getUserPermissions_3
    intent: List my permissions in a product
    question: Which actions am I allowed to do across a product?
  - id: getSessionUserRoles_1
    intent: List users and roles in an organization
    question: Who has which roles in an organization?
  - id: getUserPermissions_4
    intent: List my permissions in an organization
    question: Which actions am I allowed to do across an organization?
  phrasing_ops: 5
  slug: mend-user-management-roles-and-permissions-api
- baseURL: https://api-saas.mend.io
  baseurl_source: declared
  description: The User Management - Users API from Mend — 9 operation(s) for user management - users.
  name: Mend User Management - Users API
  phrasing_intents:
  - id: regenerateServiceUserKey
    intent: Rotate a service user's API key
    question: How do I rotate a service user's API key after it leaked?
  - id: createServiceUser
    intent: Create a service user
    question: How do I create a service user for my CI/CD pipeline?
  - id: createScanSummaryReceiverUser
    intent: Create a scan summary receiver user
    question: How do I create a user who receives scan summary emails?
  - id: inviteUser_1
    intent: Invite a user to the organization
    question: How do I invite a colleague to join our organization?
  - id: getEnrichedUserInfo
    intent: Look up users by email
    question: How do I get detailed information about several users at once?
  - id: getUsersPaginated_1
    intent: List users in an organization
    question: Who are the users in my organization?
  - id: createUser
    intent: Create a regular user
    question: How do I add a new person to my organization?
  - id: getServiceUsersKey
    intent: Get a service user's API key
    question: Where can I see the API key of a service user?
  phrasing_ops: 10
  slug: mend-user-management-users-api
- baseURL: https://api-saas.mend.io
  baseurl_source: declared
  description: The User Profile API from Mend — 2 operation(s) for user profile.
  name: Mend User Profile API
  phrasing_intents:
  - id: changePassword
    intent: Change my user password
    question: How do I change the password on my Mend account?
  - id: changeName
    intent: Change my user name
    question: How do I update the name on my Mend profile?
  - id: getUserPreferences
    intent: Get my user preferences
    question: What preferences are set on my Mend profile?
  - id: upsertUserPreferences
    intent: Set or update user preferences
    question: How do I change a preference on my Mend profile?
  - id: getUserEmailPreferences
    intent: Get my email preference for a key
    question: How do I read the email preference for a specific key?
  - id: upsertUserEmailPreferences
    intent: Set or update an email preference
    question: How do I turn email notifications on or off for a key?
  - id: getUserKeys
    intent: List my user keys
    question: What user keys exist on my account?
  - id: generateUserKey
    intent: Generate a new user key
    question: How do I generate a new user key for API requests?
  phrasing_ops: 12
  slug: mend-user-profile-api
- baseURL: https://api-saas.mend.io
  baseurl_source: declared
  description: The Vulnerable Libraries API from Mend — 1 operation(s) for vulnerable libraries.
  name: Mend Vulnerable Libraries API
  phrasing_intents:
  - id: getVulnerableLibrariesByCVE
    intent: List libraries vulnerable to a CVE
    question: Which libraries in my organization are vulnerable to a given CVE?
  phrasing_ops: 1
  slug: mend-vulnerable-libraries-api
- baseURL: https://api-saas.mend.io
  baseurl_source: declared
  description: The Administration - Activity Log API from Mend — 2 operation(s) for administration - activity log.
  name: Mend Administration - Activity Log API
  phrasing_intents:
  - id: getOrganizationActivityLogOptions
    intent: List values available for activity log filters
    question: Which categories and events can I filter the organization activity log by?
  - id: getOrganizationActivityLogs
    intent: List organization activity log events
    question: Who changed what in our organization over the last 30 days?
  phrasing_ops: 2
  slug: mend-administration-activity-log-api
- baseURL: https://api-saas.mend.io
  baseurl_source: declared
  description: The Adoption Wizard API from Mend — 7 operation(s) for adoption wizard.
  name: Mend Adoption Wizard API
  phrasing_intents:
  - id: startManualOnboarding
    intent: Start the Adoption Wizard for manual setup
    question: How do I kick off the Adoption Wizard for a user who will scan their own repos?
  - id: onboardRepository
    intent: Onboard a repository to the Adoption Wizard
    question: How do I onboard a single repository to the Adoption Wizard?
  - id: invite
    intent: Delegate Adoption Wizard onboarding to another user
    question: How do I delegate the Adoption Wizard to a teammate?
  - id: cancelInvite
    intent: Cancel a pending Adoption Wizard delegation
    question: How do I revoke an Adoption Wizard invite I sent by mistake?
  - id: getAdoptionWizardStatus
    intent: Get the Adoption Wizard status
    question: Has the Adoption Wizard been completed for my org?
  - id: resetAdoptionWizardStatus
    intent: Reset the Adoption Wizard status
    question: How do I reset the Adoption Wizard status so eligibility is re-evaluated?
  - id: getOnboardableRepositories
    intent: List repos eligible for Adoption Wizard onboarding
    question: Which repositories in my org can be onboarded to the Adoption Wizard?
  - id: checkInvitedUser
    intent: Check if I can complete a pending Adoption Wizard invite
    question: Am I allowed to complete the Adoption Wizard onboarding that was delegated to me?
  phrasing_ops: 9
  slug: mend-adoption-wizard-api
- baseURL: https://api-saas.mend.io
  baseurl_source: declared
  description: The Alerts - Organization API from Mend — 5 operation(s) for alerts - organization.
  name: Mend Alerts - Organization API
  phrasing_intents:
  - id: updateSecurityAlert_5
    intent: Update a single security alert
    question: How do I mark a single security alert as resolved?
  - id: getMultiContextSecurityAlerts_1
    intent: List security alerts across projects and products
    question: Which security alerts exist across my projects and products?
  - id: updateSecurityAlert_6
    intent: Update several security alerts at once
    question: How do I resolve many security alerts in one call?
  - id: getMultiContextSecurityAlerts
    intent: Search security alerts by project or product
    question: How do I find security alerts for specific projects?
  - id: updateLegalAndComplianceAlert_1
    intent: Update a single legal alert
    question: How do I close a legal or compliance alert?
  - id: getLibrarySecurityVulnerabilityAlerts
    intent: Group security alerts by library
    question: Which libraries have security vulnerabilities across my projects?
  - id: getLegalAndComplianceAlerts
    intent: List legal and compliance alerts
    question: What legal and compliance alerts do I have?
  phrasing_ops: 7
  slug: mend-alerts-organization-api
- baseURL: https://api-saas.mend.io
  baseurl_source: declared
  description: The Allowlist IP API from Mend — 8 operation(s) for allowlist ip.
  name: Mend Allowlist IP API
  phrasing_intents:
  - id: updateWhitelistIpStatus
    intent: Activate or deactivate an allowlisted IP
    question: How do I turn on or off IP allowlisting for my organization?
  - id: updateWhitelistIp
    intent: Edit an allowlisted IP
    question: How do I change the IP address on an existing allowlist entry?
  - id: removeWhitelistIp
    intent: Remove an allowlisted IP
    question: How do I remove an IP from the allowlist?
  - id: toggleWhitelistIp
    intent: Turn IP allowlisting on or off
    question: How do I turn on IP allowlisting for my organization?
  - id: checkWhitelistIp
    intent: Check whether an IP is allowlisted
    question: Is a given IP address on my organization's allowlist?
  - id: getWhitelistIp
    intent: List allowlisted IPs
    question: Which IP addresses are on my organization's allowlist?
  - id: createWhitelistIp
    intent: Add an IP to the allowlist
    question: How do I allowlist a new IP address?
  - id: toggleWhitelistIp_1
    intent: Internal toggle of IP allowlisting
    question: Is there an internal endpoint to turn IP allowlisting on or off?
  phrasing_ops: 10
  slug: mend-allowlist-ip-api
- baseURL: https://api-saas.mend.io
  baseurl_source: declared
  description: The application-approval-requests-controller API from Mend — 1 operation(s) for application-approval-requests-controller.
  name: Mend Application Approval Requests Controller API
  phrasing_intents:
  - id: getApplicationApprovalRequests_1
    intent: List application suppression requests
    question: Which application suppression requests are waiting for review?
  - id: updateMultipleApplicationApprovalRequests_1
    intent: Approve or reject several suppression requests
    question: How do I approve several application suppression requests at once?
  phrasing_ops: 2
  slug: mend-application-approval-requests-controller-api
- baseURL: https://api-saas.mend.io
  baseurl_source: declared
  description: The application-violations-controller API from Mend — 2 operation(s) for application-violations-controller.
  name: Mend Application Violations Controller API
  phrasing_intents:
  - id: updateMultipleProjectViolationSla_4
    intent: Update SLA on several application violations
    question: How do I set a new SLA on multiple application findings at once?
  - id: getApplicationViolations_1
    intent: List application violations
    question: What application vulnerabilities are found in my product?
  phrasing_ops: 2
  slug: mend-application-violations-controller-api
- baseURL: https://api-saas.mend.io
  baseurl_source: declared
  description: The ASPM API from Mend — 30 operation(s) for aspm.
  name: Mend ASPM API
  phrasing_intents:
  - id: getProjectDastFinding
    intent: Get one DAST finding in a project
    question: How do I see the details of one specific DAST finding in a project?
  - id: updateProjectDastFinding
    intent: Update a DAST finding in a project
    question: How do I change the status or notes on a DAST finding in a project?
  - id: projectQueryPostureGraph
    intent: Query a project's posture graph
    question: How do I get the posture graph for one project?
  - id: queryPostureGraph
    intent: Query an organization's posture graph
    question: How do I get the posture graph for my whole organization?
  - id: syncIntegration
    intent: Sync a scan engine integration
    question: How do I trigger a resync of a scan engine integration?
  - id: syncConfiguration
    intent: Sync a scan engine configuration
    question: How do I sync one configuration of a scan engine integration?
  - id: createConfigurationScanById
    intent: Create a scan from a configuration scan ID
    question: How do I create a scan using a configuration scan ID?
  - id: getConfiguration
    intent: Get a scan engine configuration
    question: How do I view one configuration of a scan engine integration?
  phrasing_ops: 35
  slug: mend-aspm-api
- baseURL: https://api-saas.mend.io
  baseurl_source: declared
  description: The Audit API from Mend — 1 operation(s) for audit.
  name: Mend Audit API
  phrasing_intents:
  - id: getAuditLog
    intent: Get the organization's audit log
    question: Who changed what in our organization recently?
  phrasing_ops: 1
  slug: mend-audit-api
- baseURL: https://api-saas.mend.io
  baseurl_source: declared
  description: The automation-engine-controller API from Mend — 8 operation(s) for automation-engine-controller.
  name: Mend Automation Engine Controller API
  phrasing_intents:
  - id: getAutomationWorkflows
    intent: List automation workflows
    question: Which automation workflows are set up in my organization?
  - id: updateAutomationWorkflow
    intent: Update an automation workflow
    question: How do I change the trigger or actions of an existing workflow?
  - id: createAutomationWorkflow_1
    intent: Create an automation workflow
    question: How do I create a new workflow from a template?
  - id: deleteAutomationWorkflow_1
    intent: Delete an automation workflow
    question: How do I delete an automation workflow for an organization?
  - id: deactivateAutomationWorkflow_1
    intent: Deactivate an automation workflow
    question: How do I pause a workflow without deleting it?
  - id: activateAutomationWorkflow_1
    intent: Activate an automation workflow
    question: How do I turn a deactivated workflow back on?
  - id: getAutomationWorkflow_1
    intent: Get an automation workflow
    question: What trigger and actions does a specific workflow have?
  - id: getTemplate
    intent: Get an automation template
    question: What conditions and actions does a workflow template define?
  phrasing_ops: 11
  slug: mend-automation-engine-controller-api
- baseURL: https://api-saas.mend.io
  baseurl_source: declared
  description: The Backfill - Projects API from Mend — 1 operation(s) for backfill - projects.
  name: Mend Backfill - Projects API
  phrasing_intents:
  - id: backfillLastScanTime
    intent: Backfill last activity times for projects
    question: How do I refresh the last activity time for all projects in an org?
  phrasing_ops: 1
  slug: mend-backfill-projects-api
- baseURL: https://api-saas.mend.io
  baseurl_source: declared
  description: The CVSS Settings API from Mend — 2 operation(s) for cvss settings.
  name: Mend CVSS Settings API
  phrasing_intents:
  - id: setCvssSettingByDomain
    intent: Set an organization's CVSS settings
    question: How do I change the CVSS settings for one organization?
  - id: getCvssSettingByDomain
    intent: Get an organization's CVSS settings
    question: What CVSS settings are configured for my organization?
  phrasing_ops: 2
  slug: mend-cvss-settings-api
- baseURL: https://api-saas.mend.io
  baseurl_source: declared
  description: The Dashboard API from Mend — 3 operation(s) for dashboard.
  name: Mend Dashboard API
  phrasing_intents:
  - id: getDashboard
    intent: Get an organization's dashboard
    question: Can I fetch a single Mend Dashboard by its UUID for an organization?
  - id: updateDashboard
    intent: Update a dashboard
    question: Can I rename or reorder the widgets on a dashboard?
  - id: removeDashboard
    intent: Delete a dashboard
    question: How do I delete a dashboard I no longer use?
  - id: getAllDashboards
    intent: List an organization's dashboards
    question: Which dashboards exist in my organization?
  - id: createDashboard
    intent: Create a dashboard
    question: How do I create a new dashboard with widgets?
  - id: getWidgets
    intent: List available dashboard widgets
    question: What widget types can I add to dashboards?
  phrasing_ops: 6
  slug: mend-dashboard-api
- baseURL: https://api-saas.mend.io
  baseurl_source: declared
  description: The domain-approval-requests-controller API from Mend — 1 operation(s) for domain-approval-requests-controller.
  name: Mend Domain Approval Requests Controller API
  phrasing_intents:
  - id: getDomainApprovalRequests
    intent: List domain suppression requests
    question: Which domains are waiting for suppression approval in my organization?
  - id: updateMultipleDomainApprovalRequests
    intent: Approve or reject several domain suppression requests
    question: How do I approve several domains at once?
  phrasing_ops: 2
  slug: mend-domain-approval-requests-controller-api
- baseURL: https://api-saas.mend.io
  baseurl_source: declared
  description: The DomainReports API from Mend — 8 operation(s) for domainreports.
  name: Mend Domain Reports API
  phrasing_intents:
  - id: exportSastResolvedReport_2
    intent: Export an SAST report of resolved findings
    question: Can I get a report of SAST findings that have been resolved?
  - id: exportSastLabelsReport
    intent: Export an SAST report of findings by label
    question: Can I export SAST findings grouped by label?
  - id: exportSastAnalyticsReport_1
    intent: Export an organization's SAST findings report
    question: How do I generate a vulnerability findings report for my whole organization?
  - id: exportImgFindingsReport_5
    intent: Export an IMG due diligence report
    question: Can I generate an IMG due diligence report?
  - id: exportImgAttributionReport_5
    intent: Export an IMG attribution report
    question: Can I get an attribution report for open-source components in my images?
  - id: exportSbomReport_2
    intent: Export an SBOM report for images
    question: Can I export a Software Bill of Materials for my container images?
  - id: exportAiInventoryReport_6
    intent: Export an AI inventory report
    question: Can I get an inventory of AI models in my organization?
  - id: exportAiFindingsReport_6
    intent: Export an AI domain findings report
    question: How do I export AI-detectable findings across a domain?
  phrasing_ops: 8
  slug: mend-domainreports-api
- baseURL: https://api-saas.mend.io
  baseurl_source: declared
  description: The Downloads - CLI API from Mend — 2 operation(s) for downloads - cli.
  name: Mend Downloads - CLI API
  phrasing_intents:
  - id: downloadCli
    intent: Download a CLI runtime
    question: How do I download the SCA CLI for my operating system?
  - id: getCliDownloads
    intent: List all CLI download links
    question: Where are the public and gated CLI download links?
  phrasing_ops: 2
  slug: mend-downloads-cli-api
- baseURL: https://api-saas.mend.io
  baseurl_source: declared
  description: The Entities - Application Configurations API from Mend — 1 operation(s) for entities - application configurations.
  name: Mend Entities - Application Configurations API
  phrasing_intents:
  - id: getApplicationConfiguration
    intent: Get an application's configuration
    question: How do I read the configuration of an application in a given namespace?
  - id: unassignApplicationConfiguration
    intent: Remove an application's configuration
    question: How do I remove the configuration from an application?
  phrasing_ops: 2
  slug: mend-entities-application-configurations-api
- baseURL: https://api-saas.mend.io
  baseurl_source: declared
  description: The Entities - Code Configurations API from Mend — 10 operation(s) for entities - code configurations.
  name: Mend Entities - Code Configurations API
  phrasing_intents:
  - id: renameConfiguration_1
    intent: Rename a configuration by namespace (legacy path)
    question: How do I rename a configuration through the legacy path that takes a namespace?
  - id: deleteConfiguration_2
    intent: Delete a configuration by namespace (legacy path)
    question: How do I remove a configuration definition with the legacy endpoint?
  - id: renameConfiguration_2
    intent: Rename a configuration in the code namespace
    question: How do I rename a code configuration object?
  - id: deleteConfiguration_3
    intent: Delete a configuration in the code namespace
    question: How do I delete a code configuration object?
  - id: assignProjectConfigurations_1
    intent: Assign a configuration to projects (legacy endpoint)
    question: How do I assign a configuration to several projects through the legacy endpoint?
  - id: assignProductConfigurations
    intent: Assign a configuration to products (legacy endpoint)
    question: How do I assign a configuration to several products through the legacy endpoint?
  - id: changeDefaultConfiguration_1
    intent: Change the default configuration
    question: How do I make a different configuration the default for my organization?
  - id: assignProjectConfigurations_2
    intent: Assign a configuration to projects in the code namespace
    question: How do I assign a configuration to projects using the code namespace endpoint?
  phrasing_ops: 14
  slug: mend-entities-code-configurations-api
- baseURL: https://api-saas.mend.io
  baseurl_source: declared
  description: The Entities - General Tech Tags API from Mend — 2 operation(s) for entities - general tech tags.
  name: Mend Entities - General Tech Tags API
  phrasing_intents:
  - id: invalidateTechTagDefinitions
    intent: Invalidate cached tech tag definitions
    question: How do I force Mend to reload its cached tech tag definitions?
  - id: getTechTagDefinitions
    intent: Get current tech tag definitions
    question: What tech tag definitions are currently loaded?
  phrasing_ops: 2
  slug: mend-entities-general-tech-tags-api
- baseURL: https://api-saas.mend.io
  baseurl_source: declared
  description: The Entities - Labels API from Mend — 2 operation(s) for entities - labels.
  name: Mend Entities - Labels API
  phrasing_intents:
  - id: getLabelNamespaces
    intent: List label namespaces
    question: What label namespaces exist in my organization?
  - id: getLabels_2
    intent: List labels in an organization
    question: Which labels are defined in my organization?
  phrasing_ops: 2
  slug: mend-entities-labels-api
- baseURL: https://api-saas.mend.io
  baseurl_source: declared
  description: The Entities - Organization Configurations API from Mend — 6 operation(s) for entities - organization configurations.
  name: Mend Entities - Organization Configurations API
  phrasing_intents:
  - id: renameConfiguration
    intent: Rename a configuration
    question: How do I rename a configuration definition in Mend?
  - id: deleteConfiguration
    intent: Delete a configuration definition
    question: How do I remove a configuration I no longer use?
  - id: assignProjectConfigurations
    intent: Assign a configuration to projects
    question: How do I apply a configuration to several projects at once?
  - id: assignApplicationConfigurations
    intent: Assign a configuration to applications
    question: How do I push a configuration out to many applications?
  - id: getDefaultConfiguration
    intent: Get the organization default configuration
    question: What configuration is set as the default in my organization?
  - id: changeDefaultConfiguration
    intent: Set a configuration as the default
    question: How do I change which configuration is the organization default?
  - id: getConfigurations
    intent: List an organization's configurations
    question: Which configuration definitions exist in my organization?
  - id: createConfiguration
    intent: Create a configuration definition
    question: How do I add a new configuration definition to an organization?
  phrasing_ops: 9
  slug: mend-entities-organization-configurations-api
- baseURL: https://api-saas.mend.io
  baseurl_source: declared
  description: The Entities - Product Configurations API from Mend — 3 operation(s) for entities - product configurations.
  name: Mend Entities - Product Configurations API
  phrasing_intents:
  - id: assignProductConfiguration
    intent: Assign a configuration to a product
    question: How do I attach a configuration to a product?
  - id: getProductConfiguration
    intent: Get a product's configuration
    question: What configuration is attached to a product?
  - id: unassignProductConfiguration
    intent: Remove a product's configuration
    question: How do I detach a configuration from a product?
  - id: getProductConfiguration_1
    intent: Get a product's configuration
    question: How do I read the stored configuration for an entity code product?
  - id: unassignProductConfiguration_1
    intent: Remove a product's configuration
    question: Can I remove the code configuration from an entity code product?
  phrasing_ops: 5
  slug: mend-entities-product-configurations-api
- baseURL: https://api-saas.mend.io
  baseurl_source: declared
  description: The Entities - Product Labels API from Mend — 4 operation(s) for entities - product labels.
  name: Mend Entities - Product Labels API
  phrasing_intents:
  - id: addProductLabels
    intent: Add several labels to a product
    question: How do I tag a product with multiple labels in one call?
  - id: getProductLabels_1
    intent: List a product's labels
    question: What labels are assigned to a given product?
  - id: addProductLabel
    intent: Add one label to a product
    question: How do I add a single label to a product?
  - id: removeProductLabel_1
    intent: Remove a label from a product
    question: How do I remove a label from a product?
  - id: assignProductLabel_1
    intent: Assign an existing label to a product
    question: How do I attach a label I already created to a product?
  - id: getProjectLabelOccurrencesByProduct
    intent: List labels used on a product's projects
    question: Which labels are used across the projects of a product?
  phrasing_ops: 6
  slug: mend-entities-product-labels-api
- baseURL: https://api-saas.mend.io
  baseurl_source: declared
  description: The Entities - Product Tags API from Mend — 1 operation(s) for entities - product tags.
  name: Mend Entities - Product Tags API
  phrasing_intents:
  - id: getProductTags
    intent: List a product's tags
    question: What tags are set on a product?
  - id: addProductTagOverride
    intent: Set a product tag, overwriting any existing value
    question: How do I overwrite an existing tag value on a product?
  - id: addProductTag
    intent: Add a tag to a product
    question: Can I add a new key-value tag to a product?
  - id: removeProductTag
    intent: Remove a tag from a product
    question: How do I remove a tag from a product?
  phrasing_ops: 4
  slug: mend-entities-product-tags-api
- baseURL: https://api-saas.mend.io
  baseurl_source: declared
  description: The Entities - Product Tech Tags API from Mend — 2 operation(s) for entities - product tech tags.
  name: Mend Entities - Product Tech Tags API
  phrasing_intents:
  - id: recalculateTechTagsByProduct
    intent: Recalculate tech tags for a product's libraries
    question: How do I refresh the tech tags on all libraries of a product?
  - id: getTechTagsByProduct
    intent: Get tech tags for a product's libraries
    question: Which tech tags are assigned to the libraries of a product?
  phrasing_ops: 2
  slug: mend-entities-product-tech-tags-api
- baseURL: https://api-saas.mend.io
  baseurl_source: declared
  description: The Entities - Project Configurations API from Mend — 4 operation(s) for entities - project configurations.
  name: Mend Entities - Project Configurations API
  phrasing_intents:
  - id: assignProjectConfiguration
    intent: Assign a configuration to a project
    question: How do I attach a code configuration to a project?
  - id: getProjectConfiguration
    intent: Get a project's configuration by namespace
    question: What configuration is applied to a project in a given namespace?
  - id: unassignProjectConfiguration
    intent: Remove a configuration from a project
    question: How do I detach a configuration from a project?
  - id: getProjectConfiguration_1
    intent: Get a project's code configuration (v2.0)
    question: Can I fetch a project's code configuration using the v2.0 endpoint?
  - id: unassignProjectConfiguration_1
    intent: Remove a project's code configuration (v2.0)
    question: How do I remove a project's code configuration with the v2.0 endpoint?
  - id: getProjectConfiguration_2
    intent: Look up a project's settings by namespace
    question: Which settings does an SCA project have under a particular namespace?
  - id: unassignProjectConfiguration_2
    intent: Clear a namespace's configuration from a project
    question: How can I stop a project from using a configuration namespace?
  phrasing_ops: 7
  slug: mend-entities-project-configurations-api
- baseURL: https://api-saas.mend.io
  baseurl_source: declared
  description: The Entities - Project Labels API from Mend — 3 operation(s) for entities - project labels.
  name: Mend Entities - Project Labels API
  phrasing_intents:
  - id: addProjectLabels
    intent: Add several labels to a project in one request
    question: How do I tag a whole batch of labels onto a project at once?
  - id: getProjectLabels_1
    intent: List the labels on a project
    question: What labels are currently assigned to a project?
  - id: addProjectLabel_1
    intent: Add one label to a project
    question: How do I add a single namespace:value label to a project?
  - id: removeProjectLabel_1
    intent: Remove a label from a project
    question: How do I untag a label from a project?
  - id: assignProjectLabel
    intent: Assign an existing label to a project
    question: How do I attach a label I already created to a project?
  phrasing_ops: 5
  slug: mend-entities-project-labels-api
- baseURL: https://api-saas.mend.io
  baseurl_source: declared
  description: The Entities - Project Tags API from Mend — 1 operation(s) for entities - project tags.
  name: Mend Entities - Project Tags API
  phrasing_intents:
  - id: getProjectTags
    intent: List a project's tags
    question: What tags are set on a project?
  - id: addProjectTagOverride
    intent: Set a project tag (overwriting existing)
    question: How do I overwrite an existing tag on a project?
  - id: addProjectTag
    intent: Add a tag to a project
    question: Can I add a new tag to a project without overwriting?
  - id: removeProjectTag
    intent: Remove a tag from a project
    question: How do I remove a tag from a project?
  phrasing_ops: 4
  slug: mend-entities-project-tags-api
- baseURL: https://api-saas.mend.io
  baseurl_source: declared
  description: The Entities - Project Tech Tags API from Mend — 2 operation(s) for entities - project tech tags.
  name: Mend Entities - Project Tech Tags API
  phrasing_intents:
  - id: recalculateTechTagsByProject
    intent: Recalculate a project's tech tags
    question: How do I refresh the technology tags on a project's libraries?
  - id: getTechTagsByProject
    intent: Get a project's tech tags
    question: Which technology tags are assigned to a project's libraries?
  phrasing_ops: 2
  slug: mend-entities-project-tech-tags-api
- baseURL: https://api-saas.mend.io
  baseurl_source: declared
  description: The Findings API from Mend — 5 operation(s) for findings.
  name: Mend Findings API
  phrasing_intents:
  - id: fillProjectFindingsEvents
    intent: Migrate unified findings from scan events (per project)
    question: How do I migrate unified findings data from original scan events for a single project?
  - id: fillFindingsEvents
    intent: Migrate unified findings from scan events (per org)
    question: How do I migrate unified findings data from original scan events across an organization?
  - id: getProjectViolations
    intent: Get migrated violations for a project
    question: What violations were saved in the cloud for a migrated project?
  - id: getDailySnapshotFindings
    intent: Get daily snapshot findings for an org
    question: What are the daily snapshot findings for my organization?
  - id: getProjectViolations_2
    intent: Get migrated violations for an org
    question: What violations were saved in the cloud for an organization?
  phrasing_ops: 5
  slug: mend-findings-api
- baseURL: https://api-saas.mend.io
  baseurl_source: declared
  description: The Findings - Comments API from Mend — 2 operation(s) for findings - comments.
  name: Mend Findings - Comments API
  phrasing_intents:
  - id: getFindingComments
    intent: List comments on a finding
    question: What comments have been left on a specific finding?
  - id: createFindingComment
    intent: Comment on a finding
    question: How do I add a comment to a security finding?
  - id: deleteFindingComment
    intent: Delete a comment on a finding
    question: How do I remove a comment from a finding?
  - id: updateFindingComment
    intent: Edit a comment on a finding
    question: How do I edit the text of a comment on a finding?
  phrasing_ops: 4
  slug: mend-findings-comments-api
- baseURL: https://api-saas.mend.io
  baseurl_source: declared
  description: The General Info - Library Types API from Mend — 1 operation(s) for general info - library types.
  name: Mend General Info - Library Types API
  phrasing_intents:
  - id: getAllLibraryTypes
    intent: List library types
    question: What library types are available for scanning?
  phrasing_ops: 1
  slug: mend-general-info-library-types-api
- baseURL: https://api-saas.mend.io
  baseurl_source: declared
  conformant_ops: 1
  description: The General Info - Versions API from Mend — 1 operation(s) for general info - versions.
  name: Mend General Info - Versions API
  phrasing_intents:
  - id: getVersionDetails
    intent: Get the current Mend SCA API version
    question: Which version of the Mend SCA API is the server running?
  phrasing_ops: 1
  slug: mend-general-info-versions-api
- baseURL: https://api-saas.mend.io
  baseurl_source: declared
  description: The Integrations - Domain API from Mend — 1 operation(s) for integrations - domain.
  name: Mend Integrations - Domain API
  phrasing_intents:
  - id: getDomainIntegrationRecords
    intent: List an organization's integrations
    question: Which integrations are configured for my organization?
  - id: createUpdateIntegrationRecord
    intent: Create or update an organization integration
    question: How do I add a new integration to my organization?
  phrasing_ops: 2
  slug: mend-integrations-domain-api
- baseURL: https://api-saas.mend.io
  baseurl_source: declared
  description: The Internal - Notifications API from Mend — 1 operation(s) for internal - notifications.
  name: Mend Internal - Notifications API
  phrasing_intents:
  - id: createNotification
    intent: Send an in-app notification
    question: How do I send a notification to a specific user in the app?
  - id: deleteNotification
    intent: Delete an in-app notification
    question: How do I remove an in-app notification for a user?
  phrasing_ops: 2
  slug: mend-internal-notifications-api
- baseURL: https://api-saas.mend.io
  baseurl_source: declared
  description: The Internal Organizations API from Mend — 11 operation(s) for internal organizations.
  name: Mend Internal Organizations API
  phrasing_intents:
  - id: getDomainSettings
    intent: Get an organization's settings (v3.0)
    question: What settings are configured for my organization in the v3.0 API?
  - id: updateDomainSetting
    intent: Update an organization's settings (v3.0)
    question: How do I turn on Mend for Developers for my organization in v3.0?
  - id: calculateDomainStatistics
    intent: Calculate organization statistics (v2.0)
    question: Can I calculate an organization's statistics through the v2.0 API?
  - id: getDomainSettings_2
    intent: Get an organization's settings (v2.0)
    question: What settings does my organization have in the v2.0 API?
  - id: updateDomainSetting_1
    intent: Update an organization's settings (v2.0)
    question: How do I enable AI remediation for my organization in v2.0?
  - id: updateRiskReductionTimeframeFilterValue
    intent: Set the risk reduction timeframe filter (v2.0)
    question: How do I change how long risk reduction is measured for my organization?
  - id: addQueueMessage
    intent: Add a message to an org's internal queue (v2.0)
    question: Can I send a message into an organization's internal persistent queue?
  - id: expandTestOrganization
    intent: Create or expand a test organization
    question: How do I create a test organization with products, projects and libraries for testing?
  phrasing_ops: 13
  slug: mend-internal-organizations-api
- baseURL: https://api-saas.mend.io
  baseurl_source: declared
  description: The Internal Projects API from Mend — 6 operation(s) for internal projects.
  name: Mend Internal Projects API
  phrasing_intents:
  - id: updateScan_2
    intent: Update a project's scan
    question: Can I update the details of a scan in a project?
  - id: updateProjectSastStatistics
    intent: Update a project's SAST statistics
    question: Can I record the number of critical, high and medium vulnerabilities found in a project?
  - id: updateProjectSastScan
    intent: Update a project's SAST scan
    question: Can I update the SAST scan results for a project?
  - id: updateProjectContextCategories
    intent: Update a project's context risk categories
    question: Can I change the context risk classification categories for a project?
  - id: updateApprovalRequests
    intent: Update a project's suppression approval requests
    question: Can I approve or reject suppression requests for a project?
  - id: classificationEvidence
    intent: Save a project's classification evidence
    question: Can I store the evidence used to classify a project?
  phrasing_ops: 6
  slug: mend-internal-projects-api
- baseURL: https://api-saas.mend.io
  baseurl_source: declared
  description: The internal-service-controller API from Mend — 1 operation(s) for internal-service-controller.
  name: Mend Internal Service Controller API
  phrasing_intents:
  - id: getDomainEntities
    intent: List service entities in a domain
    question: Which service entities are registered in a domain?
  phrasing_ops: 1
  slug: mend-internal-service-controller-api
- baseURL: https://api-saas.mend.io
  baseurl_source: declared
  description: The Issues - Project API from Mend — 5 operation(s) for issues - project.
  name: Mend Issues - Project API
  phrasing_intents:
  - id: generateSCAIssueData
    intent: Generate JIRA issue data for SCA
    question: Can I generate JIRA issue data for a specific library node in a project?
  - id: validateIssueExistence
    intent: Validate JIRA issue data
    question: Can I check whether JIRA issue data is valid before creating an issue?
  - id: createIssue
    intent: Create a JIRA DC issue asynchronously
    question: Can I create a JIRA DC issue for a project without waiting for it to finish?
  - id: generateIssueData
    intent: Generate data for a JIRA issue
    question: How do I generate JIRA issue data for a Mend project?
  - id: getPolicyIssue
    intent: List policy issues in a project
    question: What policy issues exist in a project between two dates?
  phrasing_ops: 5
  slug: mend-issues-project-api
- baseURL: https://api-saas.mend.io
  baseurl_source: declared
  description: The Label Management API from Mend — 2 operation(s) for label management.
  name: Mend Label Management API
  phrasing_intents:
  - id: renameLabel_1
    intent: Rename a label definition
    question: How do I change the name of an existing label definition?
  - id: deleteLabel_1
    intent: Remove a label definition
    question: How do I delete a label definition I no longer use?
  - id: getLabels_1
    intent: List label definitions
    question: What label definitions exist in my organization?
  - id: createLabel_1
    intent: Add a label definition
    question: How do I add a new label definition to an organization?
  phrasing_ops: 4
  slug: mend-label-management-api
- baseURL: https://api-saas.mend.io
  baseurl_source: declared
  description: The NewSCAProjectReports API from Mend — 12 operation(s) for newscaprojectreports.
  name: Mend New SCA Project Reports API
  phrasing_intents:
  - id: exportProjectVulnerabilitiesReport
    intent: Export a project's SCA vulnerabilities report
    question: How do I get a CSV of all open vulnerabilities in one project?
  - id: exportProjectRiskReport
    intent: Export a project's SCA risk report
    question: How do I generate a PDF risk report for a single project?
  - id: exportProjectInventoryReport
    intent: Export a project's SCA inventory report
    question: How do I export the component inventory for one project?
  - id: exportProjectDueDiligenceReport
    intent: Export a project's Due Diligence report
    question: Can I get the Due Diligence report for a project as a file?
  - id: exportProjectAttributionReport
    intent: Export a project's SCA attribution report
    question: How do I export a project's license attribution report?
  - id: exportSbomReport_3
    intent: Export a project's SBOM report
    question: How do I generate an SPDX or CycloneDX SBOM for one project?
  - id: exportProductVulnerabilitiesReport
    intent: Export a product's SCA vulnerabilities report
    question: How do I get a CSV of all open vulnerabilities across a product's projects?
  - id: exportProductRiskReport
    intent: Export a product's SCA risk report
    question: How do I generate a PDF risk report for a product?
  phrasing_ops: 12
  slug: mend-newscaprojectreports-api
- baseURL: https://api-saas.mend.io
  baseurl_source: declared
  description: The NLP API from Mend — 1 operation(s) for nlp.
  name: Mend NLP API
  phrasing_intents:
  - id: processNlpFilters
    intent: Turn natural language into vulnerability filters
    question: How do I turn a plain-language query into filters for finding vulnerabilities?
  phrasing_ops: 1
  slug: mend-nlp-api
- baseURL: https://api-saas.mend.io
  baseurl_source: declared
  description: The Organizations API from Mend — 7 operation(s) for organizations.
  name: Mend Organizations API
  phrasing_intents:
  - id: updateMultipleProjectViolationSla
    intent: Update SLA for multiple findings
    question: How do I change the SLA on several findings at once?
  - id: scanDiff
    intent: Compare two scans (deprecated)
    question: How do I compare two scans to see what changed?
  - id: getOrganizationViolations
    intent: List an organization's findings
    question: Which findings are open in my organization?
  - id: getOrganizationFindingsSummary
    intent: Summarize security findings
    question: What is the overall security finding summary for my organization?
  - id: getOrganizationTopProjectsStats
    intent: Get top projects by findings
    question: Which projects have the most findings?
  - id: getOrganizationTopApplicationsStats
    intent: Get top applications by risk reduction
    question: Which applications reduce risk the most?
  - id: getOrganizationFindings
    intent: List all findings in an organization
    question: What findings exist across my whole organization?
  phrasing_ops: 7
  slug: mend-organizations-api
- baseURL: https://api-saas.mend.io
  baseurl_source: declared
  description: The Platform Assistant API from Mend — 2 operation(s) for platform assistant.
  name: Mend Platform Assistant API
  phrasing_intents:
  - id: proxyConversationRequest
    intent: List conversations the assistant is proxying
    question: Can I see the conversation history the assistant is proxying for my organization?
  - id: proxyConversationRequest_2
    intent: Replace a proxied assistant conversation
    question: How do I replace a conversation that the Mend assistant is proxying with a full PUT update?
  - id: proxyConversationRequest_1
    intent: Start a proxied assistant conversation
    question: How do I start a new conversation with the assistant through the proxy?
  - id: proxyConversationRequest_4
    intent: Delete a proxied conversation
    question: Can I delete a proxied conversation the assistant handled?
  - id: proxyConversationRequest_5
    intent: Get proxied conversation capabilities
    question: What methods does a proxied conversation support?
  - id: proxyConversationRequest_3
    intent: Patch a proxied conversation
    question: Can I update a proxied conversation without sending it back?
  - id: getMcpUpdates
    intent: Listen for MCP updates over Server Sent Events
    question: How do I receive MCP messages from the assistant over Server Sent Events?
  - id: sendMcpMessage
    intent: Send an MCP message to the assistant
    question: How do I send a message to the assistant over MCP?
  phrasing_ops: 8
  slug: mend-platform-assistant-api
- baseURL: https://api-saas.mend.io
  baseurl_source: declared
  description: The ProductReports API from Mend — 3 operation(s) for productreports.
  name: Mend Product Reports API
  phrasing_intents:
  - id: exportSastSuppressionsReport_1
    intent: Export a report of suppressed SAST findings
    question: Can I get a report of findings that were suppressed in a product?
  - id: exportSastResolvedReport_1
    intent: Export a report of resolved SAST findings
    question: Can I generate a report of findings that were resolved in a product?
  - id: exportSastFindingsReport_1
    intent: Export a report of SAST findings
    question: Can I export a report of all SAST findings in a product?
  phrasing_ops: 3
  slug: mend-productreports-api
- baseURL: https://api-saas.mend.io
  baseurl_source: declared
  description: The ProductsReports API from Mend — 5 operation(s) for productsreports.
  name: Mend Products Reports API
  phrasing_intents:
  - id: exportImgFindingsReport_4
    intent: Export a product's due diligence report
    question: How do I get a due diligence report for a product?
  - id: exportImgAttributionReport_4
    intent: Export a product's open source attribution report
    question: How do I generate an open source attribution report for a product?
  - id: exportSbomReport_1
    intent: Export a product's SBOM report
    question: How do I export a Software Bill of Materials for a product?
  - id: exportAiInventoryReport_5
    intent: Export a product's AI inventory report
    question: How do I get an AI inventory report for a product?
  - id: exportAiFindingsReport_5
    intent: Export a product's AI findings report
    question: How do I get an AI findings report for a product?
  phrasing_ops: 5
  slug: mend-productsreports-api
- baseURL: https://api-saas.mend.io
  baseurl_source: declared
  description: The project-approval-requests-controller API from Mend — 1 operation(s) for project-approval-requests-controller.
  name: Mend Project Approval Requests Controller API
  phrasing_intents:
  - id: getProjectApprovalRequests_1
    intent: List suppression requests on a project
    question: Which suppression requests are open on my project?
  - id: updateMultipleProjectApprovalRequests_1
    intent: Approve or reject several suppression requests
    question: How do I approve several suppression requests at once?
  - id: createApprovalRequest
    intent: Request a suppression for a scan
    question: How do I ask for a suppression on a specific scan?
  phrasing_ops: 3
  slug: mend-project-approval-requests-controller-api
- baseURL: https://api-saas.mend.io
  baseurl_source: declared
  description: The Project Classification Evidence API from Mend — 1 operation(s) for project classification evidence.
  name: Mend Project Classification Evidence API
  phrasing_intents:
  - id: getProjectClassificationEvidence
    intent: Get classification evidence for a project
    question: What evidence supports the classification of a project?
  phrasing_ops: 1
  slug: mend-project-classification-evidence-api
- baseURL: https://api-saas.mend.io
  baseurl_source: declared
  description: The project-hierarchy-controller API from Mend — 4 operation(s) for project-hierarchy-controller.
  name: Mend Project Hierarchy Controller API
  phrasing_intents:
  - id: getRootHierarchyWithNodeId
    intent: Get a root library's hierarchy with a root node ID
    question: How do I see the hierarchy of a root library when I know its root node ID?
  - id: getRootHierarchy
    intent: Get a root library's hierarchy
    question: How do I get the hierarchy of a root library without a root node ID?
  - id: getProjectHierarchyInfo
    intent: Get project hierarchy information
    question: What is the root library and root node of a project?
  - id: getHierarchy
    intent: Get the library hierarchy of a project
    question: How do I see the hierarchy of all libraries in a project?
  phrasing_ops: 4
  slug: mend-project-hierarchy-controller-api
- baseURL: https://api-saas.mend.io
  baseurl_source: declared
  description: The project-violations-controller API from Mend — 2 operation(s) for project-violations-controller.
  name: Mend Project Violations Controller API
  phrasing_intents:
  - id: updateMultipleProjectViolationSla_3
    intent: Set SLA dates for several findings
    question: Can I set the SLA due date on several findings at once?
  - id: getProjectViolations_3
    intent: List a project's violating findings
    question: What findings are violating my project?
  phrasing_ops: 2
  slug: mend-project-violations-controller-api
- baseURL: https://api-saas.mend.io
  baseurl_source: declared
  description: The ProjectReports API from Mend — 8 operation(s) for projectreports.
  name: Mend Project Reports API
  phrasing_intents:
  - id: exportSastSuppressionsReport
    intent: Export a SAST suppression report
    question: How do I get a report of findings that were suppressed in a SAST scan?
  - id: exportSastResolvedReport
    intent: Export a SAST resolved findings report
    question: How do I report findings that were resolved in a SAST scan?
  - id: exportSastFindingsReport
    intent: Export a SAST findings report for a project
    question: Can I export a SAST findings report for a project asynchronously?
  - id: exportImgFindingsReport_3
    intent: Export an image due diligence report
    question: How do I get an image due diligence report for a container project?
  - id: exportImgAttributionReport_3
    intent: Export an image attribution report
    question: How do I get a license attribution report for an image project?
  - id: exportSbomReport
    intent: Export an SBOM report for an image project
    question: How do I export a Software Bill of Materials for an image project?
  - id: exportAiInventoryReport_4
    intent: Export an AI inventory report for a project
    question: Can I get an AI inventory report for a project?
  - id: exportAiFindingsReport_4
    intent: Export an AI findings report
    question: How do I get a report of findings from an AI model scan?
  phrasing_ops: 8
  slug: mend-projectreports-api
- baseURL: https://api-saas.mend.io
  baseurl_source: declared
  description: The redis-test-controller API from Mend — 1 operation(s) for redis-test-controller.
  name: Mend Redis Test Controller API
  phrasing_intents:
  - id: holdConnection
    intent: Hold a Redis connection for 60 seconds
    question: How do I keep a Redis connection open for a minute?
  phrasing_ops: 1
  slug: mend-redis-test-controller-api
- baseURL: https://api-saas.mend.io
  baseurl_source: declared
  description: The Remediations API from Mend — 5 operation(s) for remediations.
  name: Mend Remediations API
  phrasing_intents:
  - id: getAverageTimeToRemediate
    intent: Get average time to remediate
    question: How long does it take, on average, to remediate vulnerabilities in my projects?
  - id: getRemediationsBySeverity
    intent: Get remediation stats by severity
    question: How many vulnerabilities are remediated at each severity level?
  - id: getRemediations
    intent: Get overall remediation statistics
    question: What are the overall remediation statistics for my projects?
  - id: getRemediationSnapshots
    intent: Get remediation duration buckets
    question: What are the remediation duration buckets for my projects?
  - id: getRemediationDurationBuckets
    intent: Get remediation duration buckets
    question: How long do my projects' remediations typically take?
  phrasing_ops: 5
  slug: mend-remediations-api
- baseURL: https://api-saas.mend.io
  baseurl_source: declared
  description: The Risk Report API from Mend — 2 operation(s) for risk report.
  name: Mend Risk Report API
  phrasing_intents:
  - id: getProductIndustryBenchmark
    intent: Get industry benchmarks for products
    question: What fraud and risk benchmarks apply to my product category?
  - id: getOrganizationIndustryBenchmark
    intent: Get industry benchmarks for organizations
    question: What industry benchmarks apply to my organization?
  phrasing_ops: 2
  slug: mend-risk-report-api
- baseURL: https://api-saas.mend.io
  baseurl_source: declared
  description: The SAML Integration - Account API from Mend — 6 operation(s) for saml integration - account.
  name: Mend SAML Integration - Account API
  phrasing_intents:
  - id: getSAMLSettings_1
    intent: Get SAML settings for an account
    question: What SAML settings are configured for my account?
  - id: updateSAMLSettings_1
    intent: Update SAML settings for an account
    question: How do I change the SSO metadata link for an account?
  - id: createSAMLSettings_1
    intent: Create SAML settings for an account
    question: How do I set up SSO for an account for the first time?
  - id: removeSAMLSettings_1
    intent: Remove SAML settings from an account
    question: How do I remove SSO from an account?
  - id: getSAMLSettings_3
    intent: Get SAML settings for a global account
    question: Is SSO currently enabled for a given organization, product or project?
  - id: updateSAMLSettings_3
    intent: Update SAML settings for an account
    question: How do I change the IdP domains for SSO on an account?
  - id: createSAMLSettings_3
    intent: Create SAML settings for a global account
    question: How do I configure SAML single sign-on for an organization, product or project?
  - id: removeSAMLSettings_3
    intent: Remove SAML settings from a global account
    question: Can I turn off SAML SSO for an organization, product or project by removing its settings?
  phrasing_ops: 12
  slug: mend-saml-integration-account-api
- baseURL: https://api-saas.mend.io
  baseurl_source: declared
  description: The SAML Integration - Internal API from Mend — 2 operation(s) for saml integration - internal.
  name: Mend SAML Integration - Internal API
  phrasing_intents:
  - id: initializeAuth0Tenant
    intent: Initialize an Auth0 tenant for SAML
    question: How do I set up an Auth0 tenant for SAML single sign-on?
  - id: checkSamlExpiries
    intent: Check SAML connection expiries
    question: Which of my SAML connections are about to expire?
  phrasing_ops: 2
  slug: mend-saml-integration-internal-api
- baseURL: https://api-saas.mend.io
  baseurl_source: declared
  description: The SAML Integration - Organization API from Mend — 6 operation(s) for saml integration - organization.
  name: Mend SAML Integration - Organization API
  phrasing_intents:
  - id: getSAMLSettings
    intent: Get SAML settings for an organization
    question: What SAML settings are configured for my organization?
  - id: updateSAMLSettings
    intent: Update SAML settings for an organization
    question: How do I change the SSO settings for an account?
  - id: createSAMLSettings
    intent: Create SAML settings for an organization
    question: How do I set up SSO for an organization?
  - id: removeSAMLSettings
    intent: Remove SAML settings from an organization
    question: How do I remove SSO settings from an account?
  - id: getSAMLSettings_2
    intent: Get SAML settings for an organization (v2.0)
    question: What SAML settings are configured for my organization in v2.0?
  - id: updateSAMLSettings_2
    intent: Update SAML settings for an organization (v2.0)
    question: How do I change the SSO settings for an account in v2.0?
  - id: createSAMLSettings_2
    intent: Create SAML settings for an organization (v2.0)
    question: How do I set up SSO for an organization in v2.0?
  - id: removeSAMLSettings_2
    intent: Remove SAML settings from an organization (v2.0)
    question: How do I remove SSO settings from an account in v2.0?
  phrasing_ops: 12
  slug: mend-saml-integration-organization-api
- baseURL: https://api-saas.mend.io
  baseurl_source: declared
  description: The SAST Agents API API from Mend — 12 operation(s) for sast agents api.
  name: Mend SAST Agents API
  phrasing_intents:
  - id: updateScan_1_1
    intent: Update an agent scan
    question: How do I update an agent scan through the API?
  - id: saveRemediation
    intent: Save a remediation
    question: How do I record a fix for a vulnerability?
  - id: saveEngineLogs
    intent: Save engine logs
    question: Can I upload engine logs from an agent?
  - id: saveCliLogs
    intent: Save CLI logs
    question: How do I send CLI logs from an agent?
  - id: getLicense
    intent: Get the agent license
    question: What license is my agent running under?
  - id: saveContributors
    intent: Save contributors to the agent
    question: How do I record the contributors for an agent?
  - id: getIncrementalFiles
    intent: Get incremental files for an agent
    question: Which files changed since the last agent scan?
  - id: saveIncrementalFiles
    intent: Save incremental files for an agent
    question: How do I send only changed files to an agent?
  phrasing_ops: 14
  slug: mend-sast-agents-api-api
- baseURL: https://api-saas.mend.io
  baseurl_source: declared
  description: The SAST Agents V1 API API from Mend — 4 operation(s) for sast agents v1 api.
  name: Mend SAST Agents V1 API
  phrasing_intents:
  - id: saveScanResults
    intent: Save SAST scan results
    question: How do I upload the results of a static analysis scan?
  - id: submitApplicationSnippets
    intent: Submit application snippets for analysis
    question: How do I send source snippets of an application to an agent?
  - id: getHistoricalAppData
    intent: Get historical findings for an application
    question: Can an agent retrieve past findings for an application?
  - id: getActiveFeatures
    intent: List active agent features
    question: Which features are active on my agent?
  phrasing_ops: 4
  slug: mend-sast-agents-v1-api-api
- baseURL: https://api-saas.mend.io
  baseurl_source: declared
  description: The SAST API from Mend — 1 operation(s) for sast.
  name: Mend SAST API
  phrasing_intents:
  - id: postEncryptionKey
    intent: Upload an encryption key for the organization
    question: How do I upload a key material file for my organization?
  phrasing_ops: 1
  slug: mend-sast-api
- baseURL: https://api-saas.mend.io
  baseurl_source: declared
  description: The SAST Applications API from Mend — 3 operation(s) for sast applications.
  name: Mend SAST Applications API
  phrasing_intents:
  - id: getApplication
    intent: Get an application
    question: How do I look up a SAST application by its identifier?
  - id: updateApplication
    intent: Update an application
    question: Can I change the details of an existing application?
  - id: getApplications
    intent: List SAST applications
    question: Which applications are tracked in SAST?
  - id: createApplication_1
    intent: Create a SAST application
    question: How do I add a new application to SAST?
  - id: getApplicationScans
    intent: List scans of an application
    question: What scans have been run against an application?
  phrasing_ops: 5
  slug: mend-sast-applications-api
- baseURL: https://api-saas.mend.io
  baseurl_source: declared
  description: The SAST Custom Rules API from Mend — 2 operation(s) for sast custom rules.
  name: Mend SAST Custom Rules API
  phrasing_intents:
  - id: getCustomRuleSet
    intent: Get a custom SAST rule set
    question: How do I view the rules in a custom SAST rule set?
  - id: getOrgCustomRuleSets
    intent: List custom SAST rule sets
    question: Which custom rule sets exist in my organization?
  phrasing_ops: 2
  slug: mend-sast-custom-rules-api
- baseURL: https://api-saas.mend.io
  baseurl_source: declared
  description: The SAST Engines API from Mend — 1 operation(s) for sast engines.
  name: Mend SAST Engines API
  phrasing_intents:
  - id: getEngineVulnerabilityType
    intent: Get a SAST engine vulnerability type
    question: What details does Mend SAST return for one vulnerability type on an engine?
  phrasing_ops: 1
  slug: mend-sast-engines-api
- baseURL: https://api-saas.mend.io
  baseurl_source: declared
  description: The SAST Findings API from Mend — 3 operation(s) for sast findings.
  name: Mend SAST Findings API
  phrasing_intents:
  - id: postFindingComment_1
    intent: Comment on a SAST finding
    question: How do I annotate a specific SAST finding with a comment?
  - id: getLatestFinding
    intent: Get the latest snapshot of a finding
    question: What is the most recent snapshot of a SAST finding?
  - id: getFinding_2
    intent: Get a SAST finding
    question: How do I retrieve a SAST finding by its identifier?
  phrasing_ops: 3
  slug: mend-sast-findings-api
- baseURL: https://api-saas.mend.io
  baseurl_source: declared
  description: The SAST Findings - Product API from Mend — 8 operation(s) for sast findings - product.
  name: Mend SAST Findings - Product API
  phrasing_intents:
  - id: getProductUserConfig
    intent: Get a SAST product's user configuration
    question: How do I read the SAST user configuration for a product?
  - id: createOrUpdateProductUserConfig
    intent: Create or update a SAST product's user configuration
    question: How do I set the SAST user configuration for a product?
  - id: deleteProductUserConfig
    intent: Delete a SAST product's user configuration
    question: How do I remove the SAST user configuration from a product?
  - id: getProductSastResultsSSRM_1
    intent: List SAST grouped findings for a product
    question: How do I list grouped SAST findings for a product?
  - id: getProductSastResultsSSRM
    intent: Query SAST SSRM results for a product
    question: How do I query SAST SSRM results for a product with filters and sorting?
  - id: postSastProductFindingsExport
    intent: Export SAST findings as CSV
    question: How do I export all SAST findings for a product as CSV?
  - id: applyProductBulkFindingsIssue
    intent: Issue a bulk action on SAST findings
    question: How do I open an issue in an ALM for many SAST findings at once?
  - id: applyBulkProductFindingsComments
    intent: Comment on many SAST findings at once
    question: How do I leave a comment on several SAST findings in one call?
  phrasing_ops: 11
  slug: mend-sast-findings-product-api
- baseURL: https://api-saas.mend.io
  baseurl_source: declared
  description: The SAST Findings - Project API from Mend — 26 operation(s) for sast findings - project.
  name: Mend SAST Findings - Project API
  phrasing_intents:
  - id: getProjectApplication
    intent: Get a SAST application
    question: What application is a SAST project configured with?
  - id: putProjectApplication
    intent: Update a SAST application
    question: Can I change the application object of a SAST project?
  - id: getProjectUserConfig
    intent: Get a SAST project's user config
    question: What user configuration is set on a SAST project?
  - id: createOrUpdateProjectUserConfig
    intent: Create or update a SAST project's user config
    question: How do I set a user configuration on a SAST project?
  - id: deleteProjectUserConfig
    intent: Delete a SAST project's user config
    question: Can I remove a user configuration from a SAST project?
  - id: getScanSastResultsSSRM
    intent: Get SAST SSRM results for a scan
    question: What SSRM results did a SAST scan produce?
  - id: postSastScanFindingsExport
    intent: Export a SAST scan's findings as CSV
    question: Can I download a SAST scan's findings as CSV?
  - id: getProjectSastGroupFindings
    intent: Get grouped SAST findings for a project
    question: What vulnerabilities are grouped together across a SAST project?
  phrasing_ops: 30
  slug: mend-sast-findings-project-api
- baseURL: https://api-saas.mend.io
  baseurl_source: declared
  description: The SAST Findings V4 API from Mend — 3 operation(s) for sast findings v4.
  name: Mend SAST Findings V4 API
  phrasing_intents:
  - id: updateFindingRepoMetadata
    intent: Update a finding's repository metadata
    question: How do I record which commit and branch a finding was found in?
  - id: postFindingComment
    intent: Comment on a finding
    question: How do I add a comment to a finding?
  - id: getFinding_1
    intent: Get a finding
    question: How do I read the details of one finding?
  - id: updateFinding
    intent: Update a finding's status or severity
    question: How do I mark a finding as fixed or dismissed?
  phrasing_ops: 4
  slug: mend-sast-findings-v4-api
- baseURL: https://api-saas.mend.io
  baseurl_source: declared
  description: The SAST Internal Findings API from Mend — 1 operation(s) for sast internal findings.
  name: Mend SAST Internal Findings API
  phrasing_intents:
  - id: getFindingsDetails
    intent: Get details of internal SAST findings
    question: Can I fetch the details of internal SAST findings in one request?
  phrasing_ops: 1
  slug: mend-sast-internal-findings-api
- baseURL: https://api-saas.mend.io
  baseurl_source: declared
  description: The SAST Organizations API from Mend — 1 operation(s) for sast organizations.
  name: Mend SAST Organizations API
  phrasing_intents:
  - id: getOrganizationScm
    intent: Get an organization's SCM settings
    question: What source control management settings does my organization use?
  phrasing_ops: 1
  slug: mend-sast-organizations-api
- baseURL: https://api-saas.mend.io
  baseurl_source: declared
  description: The SAST Scans API from Mend — 2 operation(s) for sast scans.
  name: Mend SAST Scans API
  phrasing_intents:
  - id: updateScanStatus
    intent: Update a SAST scan's status
    question: How do I change the status of a SAST scan?
  - id: createScan_1
    intent: Start a SAST scan
    question: How do I start a new SAST scan?
  phrasing_ops: 2
  slug: mend-sast-scans-api
- baseURL: https://api-saas.mend.io
  baseurl_source: declared
  description: The SAST Scans V2 API from Mend — 11 operation(s) for sast scans v2.
  name: Mend SAST Scans V2 API
  phrasing_intents:
  - id: updateScanRepoMetadata
    intent: Update a scan's repository metadata
    question: How do I change the repository metadata for a SAST scan?
  - id: saveRemediationFeedback
    intent: Record feedback on a remediation
    question: How do I send feedback on whether a remediation actually fixed a finding?
  - id: getScanFindingRemediation
    intent: Get the suggested remediation for a finding
    question: What fix does Mend suggest for a specific finding?
  - id: generateScanIssue
    intent: Generate a ticket for a finding
    question: How do I open a ticket for a SAST finding in my issue tracker?
  - id: getScanFinding
    intent: Get one finding from a scan
    question: What are the details of a single finding in a scan?
  - id: updateScanFinding
    intent: Update a finding in a SAST scan
    question: How do I change the status or severity of a finding found by a SAST scan?
  - id: getScanResults
    intent: Get the results of a scan
    question: What findings did a scan produce?
  - id: getScanFindingTraces
    intent: Get traces for a finding
    question: How do I see the call traces that led to a finding?
  phrasing_ops: 12
  slug: mend-sast-scans-v2-api
- baseURL: https://api-saas.mend.io
  baseurl_source: declared
  description: The SAST System Access API from Mend — 1 operation(s) for sast system access.
  name: Mend SAST System Access API
  phrasing_intents:
  - id: getSystemAccessLogsDownload
    intent: Download SAST system access logs
    question: Can I download the SAST system access logs for auditing?
  phrasing_ops: 1
  slug: mend-sast-system-access-api
- baseURL: https://api-saas.mend.io
  baseurl_source: declared
  description: The Scans - Project API from Mend — 10 operation(s) for scans - project.
  name: Mend Scans - Project API
  phrasing_intents:
  - id: getScan_2
    intent: Get a scan's status and progress
    question: Has my scan finished yet, and what progress has it made?
  - id: updateScan_1
    intent: Update a scan's status or visibility
    question: How do I mark a scan as finished or change its visibility?
  - id: getTags_1
    intent: List tags on a scan
    question: Which tags are attached to a particular scan?
  - id: addTagOverride_1
    intent: Override a scan tag
    question: How do I override a tag on a scan so it takes precedence?
  - id: addTag_1
    intent: Add a tag to a scan
    question: How do I label a scan with a new tag?
  - id: removeTag_1
    intent: Remove a tag from a scan
    question: How do I remove a tag from a scan?
  - id: createScan_2
    intent: Create a new scan
    question: How do I kick off a new scan in a project?
  - id: getScanViolations
    intent: List a scan's findings
    question: What findings were found in a scan?
  phrasing_ops: 14
  slug: mend-scans-project-api
- baseURL: https://api-saas.mend.io
  baseurl_source: declared
  description: The SCM Scan Requests API from Mend — 1 operation(s) for scm scan requests.
  name: Mend SCM Scan Requests API
  phrasing_intents:
  - id: getScmScanRequests
    intent: List SCM scan requests for an organization
    question: Which source control scan requests have been made in my organization?
  phrasing_ops: 1
  slug: mend-scm-scan-requests-api
- baseURL: https://api-saas.mend.io
  baseurl_source: declared
  description: The Settings - Add Product To Admins Group API from Mend — 1 operation(s) for settings - add product to admins group.
  name: Mend Settings - Add Product To Admins Group API
  phrasing_intents:
  - id: getSetting
    intent: Get the add-product-to-admins-group setting
    question: Is new applications automatically added to the admin group?
  - id: updateSetting
    intent: Turn adding products to admins on or off
    question: How do I stop new applications being added to the admin group?
  phrasing_ops: 2
  slug: mend-settings-add-product-to-admins-group-api
- baseURL: https://api-saas.mend.io
  baseurl_source: declared
  description: The Settings - AI Usage API from Mend — 6 operation(s) for settings - ai usage.
  name: Mend Settings - AI Usage API
  phrasing_intents:
  - id: getAIUsageProjectClassificationSettings
    intent: Get AI project classification settings
    question: Is AI project classification enabled for my organization?
  - id: updateAIUsageProjectClassificationSettings
    intent: Update AI project classification settings
    question: Can I change the AI project classification consent setting?
  - id: getAIUsageCodeScanCustomizationSettings
    intent: Get AI code scan customization settings
    question: Is AI code scan customization enabled for the org?
  - id: updateAIUsageCodeScanCustomizationSettings
    intent: Update AI code scan customization settings
    question: Can I turn off AI code scan customization?
  - id: getOrgAIUsageCodeRemediation
    intent: Get AI code remediation settings
    question: Is AI code remediation enabled for the organization?
  - id: updateOrgAIUsageCodeRemediation
    intent: Update AI code remediation settings
    question: Can I disable AI code remediation?
  - id: getAIUsageCodeFindingsTriageSettings
    intent: Get AI findings triage settings
    question: Is AI findings triage enabled for the organization?
  - id: updateAIUsageCodeFindingsTriageSettings
    intent: Update AI findings triage settings
    question: Can I change the AI findings triage consent setting?
  phrasing_ops: 12
  slug: mend-settings-ai-usage-api
- baseURL: https://api-saas.mend.io
  baseurl_source: declared
  description: The Settings - Alerts API from Mend — 3 operation(s) for settings - alerts.
  name: Mend Settings - Alerts API
  phrasing_intents:
  - id: restoreToDefaults
    intent: Reset an organization's alert settings to defaults
    question: How do I reset my organization's alert settings back to Mend's defaults?
  - id: recalculateProjectAlerts
    intent: Recalculate alerts for one project
    question: How do I recalculate alerts for a single project after changing the settings?
  - id: getOrgAlertTypeSettings
    intent: Get an organization's alert settings
    question: What alert settings are currently turned on for my organization?
  - id: updateOrgAlertTypeSettings
    intent: Update an organization's alert settings
    question: How do I turn on or off specific alert types for my organization?
  phrasing_ops: 4
  slug: mend-settings-alerts-api
- baseURL: https://api-saas.mend.io
  baseurl_source: declared
  description: The Settings - CLI Version API from Mend — 2 operation(s) for settings - cli version.
  name: Mend Settings - CLI Version API
  phrasing_intents:
  - id: getOrgCLIVersion
    intent: Get the organization's CLI version
    question: Which version of the Mend CLI is my organization on?
  - id: updateOrgCLIVersion
    intent: Update the organization's CLI version
    question: How do I set a specific Mend CLI version for my organization?
  - id: getCLIVersionMatrix
    intent: Get the Mend CLI version matrix
    question: Which Mend CLI versions are supported for my organization?
  phrasing_ops: 3
  slug: mend-settings-cli-version-api
- baseURL: https://api-saas.mend.io
  baseurl_source: declared
  description: The Settings - Notifications API from Mend — 1 operation(s) for settings - notifications.
  name: Mend Settings - Notifications API
  phrasing_intents:
  - id: getOrgNotificationsSettings
    intent: Get an organization's email notification settings
    question: Which email notifications does my organization receive for inventory, vulnerabilities and requests?
  - id: updateOrgNotificationsSettings
    intent: Update an organization's email notification settings
    question: How do I change which emails my organization gets for inventory and vulnerability changes?
  phrasing_ops: 2
  slug: mend-settings-notifications-api
- baseURL: https://api-saas.mend.io
  baseurl_source: declared
  description: The Settings - Organization API from Mend — 1 operation(s) for settings - organization.
  name: Mend Settings - Organization API
  phrasing_intents:
  - id: getProjectActivityFilter
    intent: Get the project activity filter settings
    question: Which projects are included in my organization's activity filter?
  phrasing_ops: 1
  slug: mend-settings-organization-api
- baseURL: https://api-saas.mend.io
  baseurl_source: declared
  description: The Settings - Repo Integration API from Mend — 1 operation(s) for settings - repo integration.
  name: Mend Settings - Repo Integration API
  phrasing_intents:
  - id: getOrgPersistClone
    intent: Get the repo integration persist clone setting
    question: Is the Mend repo integration persist clone enabled for my organization?
  - id: updateOrgPersistClone
    intent: Enable or disable repo integration clone persistence
    question: How do I turn on persist clone for the Mend repo integration?
  phrasing_ops: 2
  slug: mend-settings-repo-integration-api
- baseURL: https://api-saas.mend.io
  baseurl_source: declared
  description: The Statistics - Organization API from Mend — 3 operation(s) for statistics - organization.
  name: Mend Statistics - Organization API
  phrasing_intents:
  - id: getAverageStatistics_1
    intent: Get average statistics across contexts
    question: What are the average statistics across several projects or products?
  - id: getProjectsStatistics_1
    intent: Get statistics for specific projects
    question: How do I pull statistics for a set of projects by UUID?
  - id: checkStatisticsDelay
    intent: Check statistics delay for an organization
    question: Why might the statistics in the Mend UI be delayed?
  phrasing_ops: 3
  slug: mend-statistics-organization-api
- baseURL: https://api-saas.mend.io
  baseurl_source: declared
  description: The Statistics - Product API from Mend — 5 operation(s) for statistics - product.
  name: Mend Statistics - Product API
  phrasing_intents:
  - id: getAverageStatistics
    intent: Get average statistics for contexts
    question: What are the average statistics for a set of products or projects?
  - id: getProjectsStatistics
    intent: Get statistics for specific projects
    question: How do I get statistics for a list of projects?
  - id: getTopProductSummaries
    intent: Get top product summaries for an org
    question: Which products in my organization have the highest statistics?
  - id: getProductStatisticSummaries
    intent: Get product statistics summaries for an org
    question: How do I get summary statistics for products across an organization?
  - id: getLastProductStatistics
    intent: Get the latest statistics for a product
    question: What were the most recent statistics for a product?
  phrasing_ops: 5
  slug: mend-statistics-product-api
- baseURL: https://api-saas.mend.io
  baseurl_source: declared
  description: The Statistics - Project API from Mend — 3 operation(s) for statistics - project.
  name: Mend Statistics - Project API
  phrasing_intents:
  - id: getProjectsStatisticsOverTime
    intent: Get a project's statistics over time
    question: How has a project's statistics changed over a time range?
  - id: getLastProjectStatistics
    intent: Get a project's latest statistics
    question: What were a project's statistics on the most recent date?
  - id: getProjectsStatistics_2
    intent: Get a project's statistics for categories
    question: What are the current statistics for a project?
  phrasing_ops: 3
  slug: mend-statistics-project-api
- baseURL: https://api-saas.mend.io
  baseurl_source: declared
  description: The suggested-fix-setting-controller API from Mend — 2 operation(s) for suggested-fix-setting-controller.
  name: Mend Suggested Fix Setting Controller API
  phrasing_intents:
  - id: setSuggestedFixSettingByDomain
    intent: Set the suggested fix policy for a domain
    question: How do I turn suggested fixes on or off for a domain?
  - id: getSuggestedFixSettingByDomain
    intent: Get the suggested fix setting for a domain
    question: Is suggested fixing turned on for a domain?
  phrasing_ops: 2
  slug: mend-suggested-fix-setting-controller-api
- baseURL: https://api-saas.mend.io
  baseurl_source: declared
  description: The Summary - Label API from Mend — 1 operation(s) for summary - label.
  name: Mend Summary - Label API
  phrasing_intents:
  - id: getLabelSummaries
    intent: Get statistics for labels
    question: How do I get summary statistics for labels across my projects?
  phrasing_ops: 1
  slug: mend-summary-label-api
- baseURL: https://api-saas.mend.io
  baseurl_source: declared
  description: The Summary - Project API from Mend — 2 operation(s) for summary - project.
  name: Mend Summary - Project API
  phrasing_intents:
  - id: getTotalSummary
    intent: Get total statistics for projects
    question: What are the total statistics across a set of projects?
  - id: getProjectSummaries_1
    intent: Get per-project summaries
    question: Can I get a separate summary for each project?
  phrasing_ops: 2
  slug: mend-summary-project-api
- baseURL: https://api-saas.mend.io
  baseurl_source: declared
  description: The Summary - Scan API from Mend — 1 operation(s) for summary - scan.
  name: Mend Summary - Scan API
  phrasing_intents:
  - id: getScanSummaries_1
    intent: Get statistics for a scan
    question: How do I get summary statistics for a scan?
  phrasing_ops: 1
  slug: mend-summary-scan-api
- baseURL: https://api-saas.mend.io
  baseurl_source: declared
  description: The Suppression Requests API from Mend — 3 operation(s) for suppression requests.
  name: Mend Suppression Requests API
  phrasing_intents:
  - id: getProjectApprovalRequests
    intent: List suppression requests on a project
    question: Which suppression requests are waiting on a project?
  - id: updateMultipleProjectApprovalRequests
    intent: Bulk update suppression requests on a project
    question: How do I bulk approve a batch of suppression requests in one project?
  - id: getApplicationApprovalRequests
    intent: List suppression requests on an application
    question: Which suppression requests are open on an application?
  - id: updateMultipleApplicationApprovalRequests
    intent: Bulk update suppression requests on an application
    question: Can I clear a list of suppression requests for an application in one call?
  - id: getOrgApprovalRequests
    intent: List suppression requests for the organization
    question: Which suppression requests are open at the organization level?
  phrasing_ops: 5
  slug: mend-suppression-requests-api
- baseURL: https://api-saas.mend.io
  baseurl_source: declared
  description: The Tracked Issues API from Mend — 4 operation(s) for tracked issues.
  name: Mend Tracked Issues API
  phrasing_intents:
  - id: getTrackedIssueByUuid
    intent: Get one tracked issue
    question: How do I look up a single tracked issue by its UUID?
  - id: updateTrackedIssueByUuid
    intent: Update a tracked issue
    question: Can I change the status or failure reason of a tracked issue?
  - id: getTrackedIssuesInList
    intent: Get tracked issues by ID list
    question: How do I fetch several tracked issues by their IDs in one call?
  - id: getTrackedIssuesInListByProduct
    intent: Get tracked issues by ID list for a product
    question: Can I fetch tracked issues for a specific product by ID list?
  - id: getTrackedIssues
    intent: List a project's tracked issues
    question: What tracked issues are open in my project?
  phrasing_ops: 5
  slug: mend-tracked-issues-api
- baseURL: https://api-saas.mend.io
  baseurl_source: declared
  description: The Usage Events API from Mend — 2 operation(s) for usage events.
  name: Mend Usage Events API
  phrasing_intents:
  - id: publishUsageEvents
    intent: Publish UI usage events for analytics
    question: How do I send UI usage events so they show up in Mend analytics?
  - id: sendStatsEvent
    intent: Publish internal statistics events
    question: How do I send internal statistics events for analytics?
  phrasing_ops: 2
  slug: mend-usage-events-api
- baseURL: https://api-saas.mend.io
  baseurl_source: declared
  description: The User Management API from Mend — 4 operation(s) for user management.
  name: Mend User Management API
  phrasing_intents:
  - id: resetPassword
    intent: Complete a password reset
    question: How do I set a new password for a user with a reset ID?
  - id: getInvitedUser
    intent: Get an invited user's details
    question: What are the details of a user who was invited but not activated yet?
  - id: activateUser
    intent: Activate an invited user
    question: How do I activate a user who was invited but never signed up?
  - id: requestPasswordRecovery
    intent: Send a password reset email
    question: How do I send a user a link to reset their password?
  - id: validateUserResetToken
    intent: Check a password reset token
    question: Is a password reset ID still valid?
  phrasing_ops: 5
  slug: mend-user-management-api
- baseURL: https://api-saas.mend.io
  baseurl_source: declared
  description: The User Management - Permissions API from Mend — 3 operation(s) for user management - permissions.
  name: Mend User Management - Permissions API
  phrasing_intents:
  - id: getPermissionsByScope
    intent: Check a user's permission scope
    question: Which organization, application and account scopes does a user have a given permission at?
  - id: getUserPermissions
    intent: List a user's organization permissions
    question: What actions is the logged-in user allowed to do in an organization?
  - id: getUserPermissions_1
    intent: List a user's account permissions
    question: What actions is the logged-in user allowed to do in a specific account?
  phrasing_ops: 3
  slug: mend-user-management-permissions-api
- baseURL: https://api-saas.mend.io
  baseurl_source: declared
  description: The User Management - Roles Definitions API from Mend — 8 operation(s) for user management - roles definitions.
  name: Mend User Management - Roles Definitions API
  phrasing_intents:
  - id: getRoleDefinitions
    intent: List an organization's role definitions
    question: Which roles can be assigned in my organization?
  - id: createCustomRoleDefinition
    intent: Create a custom role definition in an organization
    question: How do I define a new role with specific capabilities for my organization?
  - id: getRoleDefinitions_1
    intent: List an account's role definitions
    question: Which roles can be assigned in a particular account?
  - id: createCustomRoleDefinition_1
    intent: Create a custom role definition in an account
    question: How do I define a new role with specific capabilities for an account?
  - id: getRoleDefinition
    intent: Get an organization role definition
    question: What capabilities does a specific org role have?
  - id: deleteRoleDefinition
    intent: Delete an organization role definition
    question: How do I remove a role definition from my organization?
  - id: updateRoleDefinition
    intent: Update an organization role definition
    question: Can I rename an organization role definition or change its capabilities?
  - id: getRoleDefinition_1
    intent: Get an account role definition
    question: What capabilities does a specific account role have?
  phrasing_ops: 14
  slug: mend-user-management-roles-definitions-api
- baseURL: https://api-saas.mend.io
  baseurl_source: declared
  description: The User Notifications API from Mend — 2 operation(s) for user notifications.
  name: Mend User Notifications API
  phrasing_intents:
  - id: getUserNotification
    intent: Get one user notification
    question: How do I read a single notification I received?
  - id: updateUserNotification
    intent: Mark a user notification as read
    question: How do I mark a notification as read?
  - id: getUserNotifications
    intent: List my user notifications
    question: What notifications have I received?
  phrasing_ops: 3
  slug: mend-user-notifications-api
- baseURL: https://api-saas.mend.io
  baseurl_source: declared
  description: The Workflows API from Mend — 13 operation(s) for workflows.
  name: Mend Workflows API
  phrasing_intents:
  - id: getAutomationWorkflowsV3
    intent: List organization automation workflows
    question: Which automation workflows are set up for my organization?
  - id: updateAutomationWorkflowV3
    intent: Update an org-level automation workflow
    question: How do I change the trigger or actions on an automation workflow in an org?
  - id: createAutomationWorkflow
    intent: Create an org-level automation workflow
    question: Can I build a new workflow for my organization using an existing template?
  - id: getAccountWorkflowsV3
    intent: List an account's automation workflows
    question: Which automation workflows exist under my account?
  - id: updateAccountWorkflow
    intent: Update an account-level workflow
    question: How do I change the actions of a workflow I own as an account user?
  - id: createAccountWorkflow
    intent: Create an account-level workflow
    question: Can I create a new workflow directly under an account?
  - id: deleteAccountWorkflowsV3
    intent: Delete several account-level workflows at once
    question: Can I delete multiple workflows from one account in a single request?
  - id: deactivateAutomationWorkflow
    intent: Deactivate an org-level workflow
    question: Can I turn off a workflow in my organization without deleting it?
  phrasing_ops: 20
  slug: mend-workflows-api
artifact_total: 337
collections:
- collection_type: open
  name: Mend Access Management API
  slug: open-mend-access-management-api
- collection_type: open
  name: Mend Access Management Access Management - Organizations API
  slug: open-mend-access-management-organizations-api
- collection_type: open
  name: Mend Access Management Administration - Groups API
  slug: open-mend-administration-groups-api
- collection_type: open
  name: Mend Access Management Administration - Labels API
  slug: open-mend-administration-labels-api
- collection_type: open
  name: Mend Access Management Administration - Users API
  slug: open-mend-administration-users-api
- collection_type: open
  name: Mend Access Management AI API
  slug: open-mend-ai-api
- collection_type: open
  name: Mend Access Management Alerts - Product API
  slug: open-mend-alerts-product-api
- collection_type: open
  name: Mend Access Management Alerts - Project API
  slug: open-mend-alerts-project-api
- collection_type: open
  name: Mend Access Management Applications API
  slug: open-mend-applications-api
- collection_type: open
  name: Mend Access Management Asynchronous Process Control API
  slug: open-mend-asynchronous-process-control-api
- collection_type: open
  name: Mend Access Management CustomAttribute - Organization API
  slug: open-mend-customattribute-organization-api
- collection_type: open
  name: Mend Access Management CustomAttribute - Product API
  slug: open-mend-customattribute-product-api
- collection_type: open
  name: Mend Access Management CustomAttribute - Project API
  slug: open-mend-customattribute-project-api
- collection_type: open
  name: Mend Access Management Dependencies Source Files API
  slug: open-mend-dependencies-source-files-api
- collection_type: open
  name: Mend Access Management domain-controller API
  slug: open-mend-domain-controller-api
- collection_type: open
  name: Mend Access Management Entities - Organization API
  slug: open-mend-entities-organization-api
- collection_type: open
  name: Mend Access Management Entities - Product API
  slug: open-mend-entities-product-api
- collection_type: open
  name: Mend Access Management Entities - Project API
  slug: open-mend-entities-project-api
- collection_type: open
  name: Mend Access Management Findings - Project API
  slug: open-mend-findings-project-api
- collection_type: open
  name: Mend Access Management Findings - Scan API
  slug: open-mend-findings-scan-api
- collection_type: open
  name: Mend Access Management General Info - Licenses API
  slug: open-mend-general-info-licenses-api
- collection_type: open
  name: Mend Access Management General Info - Permissions API
  slug: open-mend-general-info-permissions-api
- collection_type: open
  name: Mend Access Management General Info - Vulnerabilities API
  slug: open-mend-general-info-vulnerabilities-api
- collection_type: open
  name: Mend Access Management Integrations API
  slug: open-mend-integrations-api
- collection_type: open
  name: Mend Access Management Library - Organization API
  slug: open-mend-library-organization-api
- collection_type: open
  name: Mend Access Management Library - Product API
  slug: open-mend-library-product-api
- collection_type: open
  name: Mend Access Management Library - Project API
  slug: open-mend-library-project-api
- collection_type: open
  name: Mend Access Management Library - Source Files API
  slug: open-mend-library-source-files-api
- collection_type: open
  name: Mend Access Management Policies - Organization API
  slug: open-mend-policies-organization-api
- collection_type: open
  name: Mend Access Management Policies - Product API
  slug: open-mend-policies-product-api
- collection_type: open
  name: Mend Access Management Policies - Project API
  slug: open-mend-policies-project-api
- collection_type: open
  name: Mend Access Management product-attribution-report-controller API
  slug: open-mend-product-attribution-report-controller-api
- collection_type: open
  name: Mend Access Management project-attribution-report-controller API
  slug: open-mend-project-attribution-report-controller-api
- collection_type: open
  name: Mend Access Management Projects API
  slug: open-mend-projects-api
- collection_type: open
  name: Mend Access Management Red Team API
  slug: open-mend-red-team-api
- collection_type: open
  name: Mend Access Management Reports API
  slug: open-mend-reports-api
- collection_type: open
  name: Mend Access Management Scans API
  slug: open-mend-scans-api
- collection_type: open
  name: Mend Access Management Settings - In-House API
  slug: open-mend-settings-in-house-api
- collection_type: open
  name: Mend Access Management Settings - Whitelist API
  slug: open-mend-settings-whitelist-api
- collection_type: open
  name: Mend Access Management Summary - Organization API
  slug: open-mend-summary-organization-api
- collection_type: open
  name: Mend Access Management Update Request API
  slug: open-mend-update-request-api
- collection_type: open
  name: Mend Access Management User Management - Groups API
  slug: open-mend-user-management-groups-api
- collection_type: open
  name: Mend Access Management User Management - Roles And Permissions API
  slug: open-mend-user-management-roles-and-permissions-api
- collection_type: open
  name: Mend Access Management User Management - Users API
  slug: open-mend-user-management-users-api
- collection_type: open
  name: Mend Access Management User Profile API
  slug: open-mend-user-profile-api
- collection_type: open
  name: Mend Access Management Vulnerable Libraries API
  slug: open-mend-vulnerable-libraries-api
- collection_type: open
  name: Mend Access Management Zero-Day Events API
  slug: open-mend-zero-day-events-api
common:
- group: design
  href: https://artifacts.apis.io/mend/rules/mend-rules.yml
  title: ''
  type: Spectral
  url: rules/mend-rules.yml
- group: design
  href: https://artifacts.apis.io/mend/json-ld/mend-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/mend-context.jsonld
- group: design
  href: https://artifacts.apis.io/mend/vocabulary/mend-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/mend-vocabulary.yml
- group: other
  href: https://artifacts.apis.io/mend/a2a/mend-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/mend-a2a.yml
- group: other
  href: https://artifacts.apis.io/mend/hosts/mend-hosts.yml
  title: ''
  type: Hosts
  url: hosts/mend-hosts.yml
- group: other
  href: https://artifacts.apis.io/mend/vendors/mend-vendors.yml
  title: ''
  type: Vendors
  url: vendors/mend-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.mend.io/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.mend.io/privacy-policy
- group: company
  title: ''
  type: Newsroom
  url: https://www.mend.io/newsroom/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.mend.io/pricing/
- group: commercial
  href: https://artifacts.apis.io/mend/plans/mend-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/mend-plans-pricing.yml
- group: other
  href: https://artifacts.apis.io/mend/capabilities/mend-capability-edges.yml
  title: Mend Business Capability Map
  type: CapabilityMap
  url: capabilities/mend-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/mend/overlays/mend-platform-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/mend-platform-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/mend/agentic-access/mend-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/mend-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/mend/security/mend-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/mend-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/mend/security/mend-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/mend-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/mend/authentication/mend-authentication.yml
  title: ''
  type: Authentication
  url: authentication/mend-authentication.yml
- group: design
  href: https://artifacts.apis.io/mend/conventions/mend-conventions.yml
  title: ''
  type: Conventions
  url: conventions/mend-conventions.yml
- group: design
  href: https://artifacts.apis.io/mend/errors/mend-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/mend-problem-types.yml
- group: design
  href: https://artifacts.apis.io/mend/lifecycle/mend-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/mend-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/mend/changelog/mend-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/mend-changelog.yml
- group: design
  href: https://artifacts.apis.io/mend/conformance/mend-conformance.yml
  title: ''
  type: Conformance
  url: conformance/mend-conformance.yml
- group: design
  href: https://artifacts.apis.io/mend/data-model/mend-data-model.yml
  title: ''
  type: DataModel
  url: data-model/mend-data-model.yml
- group: agent
  href: https://artifacts.apis.io/mend/mcp/mend-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/mend-mcp.yml
- group: agent
  href: https://artifacts.apis.io/mend/llms/mend-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/mend-llms.txt
- group: build
  href: https://artifacts.apis.io/mend/cli/mend-cli.yml
  title: ''
  type: CLI
  url: cli/mend-cli.yml
- group: agent
  href: https://artifacts.apis.io/mend/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: company
  title: ''
  type: Website
  url: https://www.mend.io/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://api-docs.mend.io/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.mend.io/
- group: docs
  title: ''
  type: APIReference
  url: https://api-docs.mend.io/platform/3.0
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.mend.io/platform/latest/getting-started-with-mend-api-3-0
- group: operate
  title: ''
  type: Support
  url: https://support.mend.io/
- group: company
  title: ''
  type: Blog
  url: https://www.mend.io/blog/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.mend.io/pricing/
- group: build
  title: ''
  type: Integrations
  url: https://www.mend.io/integrations/
- group: start
  title: ''
  type: Login
  url: https://saas.mend.io/login
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/mend-toolkit
- group: operate
  title: ''
  type: StatusPage
  url: https://status.mend.io/
- group: auth
  title: ''
  type: TrustCenter
  url: https://trust.mend.io/
- group: auth
  title: ''
  type: Compliance
  url: https://trust.mend.io/
- group: commercial
  href: https://artifacts.apis.io/mend/terms/mend-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/mend-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/mend/privacy/mend-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/mend-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/mend/eligibility/mend-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/mend-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/mend/ai-preferences/mend-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/mend-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/mend/data-license/mend-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/mend-data-license.yml
created: '2026-07-17'
description: Mend.io (formerly WhiteSource) is a unified application security and AI security platform that helps engineering and security teams find and automatically remediate vulnerabilities across open-source dependencies, proprietary code, containers, and AI models/agents. Its products span Software Composition Analysis (SCA), Static Application Security Testing (SAST), container image scanning, SBOM generation, automated dependency updates (Renovate), and AI-native security for LLM-powered applications. Mend exposes a REST-compliant AppSec Platform API (v3.0) and an SCA API (v2.0) for automating scans, projects, applications, findings, reports, and administration, secured with a short-lived per-organization JWT obtained from a user key.
finops:
- has_sources: true
  method: derived
  name: Mend Finops
  primary_unit: dev
  service_category: ''
  slug: mend-finops
  template: false
image: https://api-docs.mend.io/assets/mend-io-logo.06cad8388af3f063d8c0af6ef0386393959988075733a762b0899791865771ba.9c1bb791.svg
json_schemas:
- name: AttributionImgReportExportDTO
  property_count: 22
  slug: mend-attribution-img-report-export-dto
- name: AttributionReportLibrarySettingRuleDTO
  property_count: 1
  slug: mend-attribution-report-library-setting-rule-dto
- name: common.BaseApiResponseV3
  property_count: 3
  slug: mend-common-base-api-response-v3
- name: ContextEntityRequestDTO
  property_count: 1
  slug: mend-context-entity-request-dto
- name: CopyrightReferenceRequestDTO
  property_count: 6
  slug: mend-copyright-reference-request-dto
- name: CreateGroupRequestDTO
  property_count: 2
  slug: mend-create-group-request-dto
- name: CreateInHouseRuleRequestDTO
  property_count: 4
  slug: mend-create-in-house-rule-request-dto
- name: CreateProjectByProductRequestDTO
  property_count: 2
  slug: mend-create-project-by-product-request-dto
- name: CreateProjectInOrgRequestDTOV3
  property_count: 3
  slug: mend-create-project-in-org-request-dtov3
- name: CreateSecurityFindingsByLibraryReportDTOV3
  property_count: 5
  slug: mend-create-security-findings-by-library-report-dtov3
- name: CreateSecurityFindingsReportDTOV3
  property_count: 5
  slug: mend-create-security-findings-report-dtov3
- name: CreateUserRequestDTO
  property_count: 2
  slug: mend-create-user-request-dto
- name: CreateWhiteListRuleRequestDTO
  property_count: 2
  slug: mend-create-white-list-rule-request-dto
- name: CustomAttributeValueDTO
  property_count: 1
  slug: mend-custom-attribute-value-dto
- name: DomainLabelRequestDTO
  property_count: 2
  slug: mend-domain-label-request-dto
- name: dto.MendCursoredResponse-array_dto_FindingV3
  property_count: 3
  slug: mend-dto-mend-cursored-response-array-dto-finding-v3
- name: dto.MendResponse-dto_FindingV3
  property_count: 3
  slug: mend-dto-mend-response-dto-finding-v3
- name: dto.PatchFinding
  property_count: 5
  slug: mend-dto-patch-finding
- name: DWRResponseAsyncProcessStatusV2DTO
  property_count: 2
  slug: mend-dwrresponse-async-process-status-v2-dto
- name: DWRResponseBoolean
  property_count: 2
  slug: mend-dwrresponse-boolean
- name: DWRResponseCollectionDomainDTO
  property_count: 2
  slug: mend-dwrresponse-collection-domain-dto
- name: DWRResponseCollectionLibraryImpactDTO
  property_count: 2
  slug: mend-dwrresponse-collection-library-impact-dto
- name: DWRResponseCollectionPolicyDTO
  property_count: 2
  slug: mend-dwrresponse-collection-policy-dto
- name: DWRResponseCollectionProjectDTO
  property_count: 2
  slug: mend-dwrresponse-collection-project-dto
- name: DWRResponseContextEntityDTO
  property_count: 2
  slug: mend-dwrresponse-context-entity-dto
- name: DWRResponseCreatedCreateProjectResponseDTO
  property_count: 3
  slug: mend-dwrresponse-created-create-project-response-dto
- name: DWRResponseCreatedProductDTO
  property_count: 3
  slug: mend-dwrresponse-created-product-dto
- name: DWRResponseCreatedProjectDTO
  property_count: 3
  slug: mend-dwrresponse-created-project-dto
- name: DWRResponseEnrichedUserInfoDTO
  property_count: 2
  slug: mend-dwrresponse-enriched-user-info-dto
- name: DWRResponseLicenseDTO
  property_count: 2
  slug: mend-dwrresponse-license-dto
- name: DWRResponseListEnrichedUserInfoDTO
  property_count: 2
  slug: mend-dwrresponse-list-enriched-user-info-dto
- name: DWRResponseListLightLibraryDTO
  property_count: 2
  slug: mend-dwrresponse-list-light-library-dto
- name: DWRResponseListProjectLibraryDTO
  property_count: 2
  slug: mend-dwrresponse-list-project-library-dto
- name: DWRResponseListRolePermissionsDTO
  property_count: 2
  slug: mend-dwrresponse-list-role-permissions-dto
- name: DWRResponseListVulnerabilityProfileDTO
  property_count: 2
  slug: mend-dwrresponse-list-vulnerability-profile-dto
- name: DWRResponseListWhiteListRuleDTO
  property_count: 2
  slug: mend-dwrresponse-list-white-list-rule-dto
- name: DWRResponseMessageDTO
  property_count: 2
  slug: mend-dwrresponse-message-dto
- name: DWRResponsePageableCollectionDomainEntitiesDTO
  property_count: 3
  slug: mend-dwrresponse-pageable-collection-domain-entities-dto
- name: DWRResponsePageableCollectionDomainEntitiesProductDTO
  property_count: 3
  slug: mend-dwrresponse-pageable-collection-domain-entities-product-dto
- name: DWRResponsePageableCollectionLegalAndComplianceAlertBaseDTO
  property_count: 3
  slug: mend-dwrresponse-pageable-collection-legal-and-compliance-alert-base-dto
- name: DWRResponsePageableCollectionLibraryCountByProductDTO
  property_count: 3
  slug: mend-dwrresponse-pageable-collection-library-count-by-product-dto
- name: DWRResponsePageableCollectionLibraryCountByProjectDTO
  property_count: 3
  slug: mend-dwrresponse-pageable-collection-library-count-by-project-dto
- name: DWRResponsePageableCollectionLibraryVersionDTO
  property_count: 3
  slug: mend-dwrresponse-pageable-collection-library-version-dto
- name: DWRResponsePageableCollectionLicenseDTO
  property_count: 3
  slug: mend-dwrresponse-pageable-collection-license-dto
- name: DWRResponsePageableCollectionProductDTO
  property_count: 3
  slug: mend-dwrresponse-pageable-collection-product-dto
- name: DWRResponsePageableCollectionProjectDTO
  property_count: 3
  slug: mend-dwrresponse-pageable-collection-project-dto
- name: DWRResponsePageableCollectionSecurityAlertDTO
  property_count: 3
  slug: mend-dwrresponse-pageable-collection-security-alert-dto
- name: DWRResponsePageableCollectionSecurityAlertLibraryDTO
  property_count: 3
  slug: mend-dwrresponse-pageable-collection-security-alert-library-dto
- name: DWRResponsePageableCollectionSourceFileInventoryDTO
  property_count: 3
  slug: mend-dwrresponse-pageable-collection-source-file-inventory-dto
- name: DWRResponsePageableCollectionUserKeyDTO
  property_count: 3
  slug: mend-dwrresponse-pageable-collection-user-key-dto
- name: DWRResponsePageableCollectionVulnerableLibrariesCountDTO
  property_count: 3
  slug: mend-dwrresponse-pageable-collection-vulnerable-libraries-count-dto
- name: DWRResponsePageableCollectionVulnrerableLibrariesByProjectCountDTO
  property_count: 3
  slug: mend-dwrresponse-pageable-collection-vulnrerable-libraries-by-project-count-dto
- name: DWRResponsePageableDomainSummaryInHouseLibraryPerProductDTO
  property_count: 3
  slug: mend-dwrresponse-pageable-domain-summary-in-house-library-per-product-dto
- name: DWRResponsePageableDomainSummeryInHouseLibraryPerProjectDTO
  property_count: 3
  slug: mend-dwrresponse-pageable-domain-summery-in-house-library-per-project-dto
- name: DWRResponsePageableInHouseSettingsDTO
  property_count: 3
  slug: mend-dwrresponse-pageable-in-house-settings-dto
- name: DWRResponsePageableListCustomAttributeDTO
  property_count: 3
  slug: mend-dwrresponse-pageable-list-custom-attribute-dto
- name: DWRResponsePageableListDueDiligenceDTO
  property_count: 3
  slug: mend-dwrresponse-pageable-list-due-diligence-dto
- name: DWRResponsePageableListGroupSummaryDTO
  property_count: 3
  slug: mend-dwrresponse-pageable-list-group-summary-dto
- name: DWRResponsePageableListLibraryDTO
  property_count: 3
  slug: mend-dwrresponse-pageable-list-library-dto
- name: DWRResponsePageableListLightLibraryDTO
  property_count: 3
  slug: mend-dwrresponse-pageable-list-light-library-dto
- name: DWRResponsePageableListMultipleGroupRolesPerContextDTO
  property_count: 3
  slug: mend-dwrresponse-pageable-list-multiple-group-roles-per-context-dto
- name: DWRResponsePageableListUserInfoDTO
  property_count: 3
  slug: mend-dwrresponse-pageable-list-user-info-dto
- name: DWRResponsePageableListVulnerabilityProfileDTO
  property_count: 3
  slug: mend-dwrresponse-pageable-list-vulnerability-profile-dto
- name: DWRResponsePageableListWhiteListRuleDTO
  property_count: 3
  slug: mend-dwrresponse-pageable-list-white-list-rule-dto
- name: DWRResponsePageableV3CollectionApplicationDTOV3
  property_count: 3
  slug: mend-dwrresponse-pageable-v3-collection-application-dtov3
- name: DWRResponsePageableV3CollectionProjectDTOV3
  property_count: 3
  slug: mend-dwrresponse-pageable-v3-collection-project-dtov3
- name: DWRResponsePageableV3CollectionSourceFileInventoryDTOV3
  property_count: 3
  slug: mend-dwrresponse-pageable-v3-collection-source-file-inventory-dtov3
- name: DWRResponsePageableV3ListApplicationSummaryDTOV3
  property_count: 3
  slug: mend-dwrresponse-pageable-v3-list-application-summary-dtov3
- name: DWRResponsePageableV3ListGroupSummaryDTOV3
  property_count: 3
  slug: mend-dwrresponse-pageable-v3-list-group-summary-dtov3
- name: DWRResponsePageableV3ListGroupWithRoleDefinitionsSummaryDTOV3
  property_count: 3
  slug: mend-dwrresponse-pageable-v3-list-group-with-role-definitions-summary-dtov3
- name: DWRResponsePageableV3ListMultipleGroupRolesPerContextDTOV3
  property_count: 3
  slug: mend-dwrresponse-pageable-v3-list-multiple-group-roles-per-context-dtov3
- name: DWRResponsePageableV3ListOrganizationLabelDTOV3
  property_count: 3
  slug: mend-dwrresponse-pageable-v3-list-organization-label-dtov3
- name: DWRResponsePageableV3ListProjectSummaryDTOV3
  property_count: 3
  slug: mend-dwrresponse-pageable-v3-list-project-summary-dtov3
- name: DWRResponsePageableV3ListProjectTraceDTOV3
  property_count: 3
  slug: mend-dwrresponse-pageable-v3-list-project-trace-dtov3
- name: DWRResponsePageableV3ListProjectViolationDTOV3
  property_count: 3
  slug: mend-dwrresponse-pageable-v3-list-project-violation-dtov3
- name: DWRResponsePageableV3ListScanSummaryDTOV3
  property_count: 3
  slug: mend-dwrresponse-pageable-v3-list-scan-summary-dtov3
- name: DWRResponsePageableV3ListScanTagDTO
  property_count: 3
  slug: mend-dwrresponse-pageable-v3-list-scan-tag-dto
- name: DWRResponsePageableV3ListUserInfoDTO
  property_count: 3
  slug: mend-dwrresponse-pageable-v3-list-user-info-dto
- name: DWRResponsePageableV3ListUserInfoDTOV3
  property_count: 3
  slug: mend-dwrresponse-pageable-v3-list-user-info-dtov3
- name: DWRResponsePageableV3ListZeroDayEventDTOV3
  property_count: 3
  slug: mend-dwrresponse-pageable-v3-list-zero-day-event-dtov3
- name: DWRResponsePageableV3ListZeroDayEventFindingDTOV3
  property_count: 3
  slug: mend-dwrresponse-pageable-v3-list-zero-day-event-finding-dtov3
- name: DWRResponsePolicyDTO
  property_count: 2
  slug: mend-dwrresponse-policy-dto
- name: DWRResponseProductDTO
  property_count: 2
  slug: mend-dwrresponse-product-dto
- name: DWRResponseProjectDTO
  property_count: 2
  slug: mend-dwrresponse-project-dto
- name: DWRResponseScanSummaryReceiverUserDTO
  property_count: 2
  slug: mend-dwrresponse-scan-summary-receiver-user-dto
- name: DWRResponseSessionInfo
  property_count: 2
  slug: mend-dwrresponse-session-info
- name: DWRResponseUserInfoResponseDTO
  property_count: 2
  slug: mend-dwrresponse-user-info-response-dto
- name: DWRResponseUserKeyDTO
  property_count: 2
  slug: mend-dwrresponse-user-key-dto
- name: DWRResponseUserPermissionListDTO
  property_count: 2
  slug: mend-dwrresponse-user-permission-list-dto
- name: DWRResponseV3AccessTokenResponseDTO
  property_count: 2
  slug: mend-dwrresponse-v3-access-token-response-dto
- name: DWRResponseV3Boolean
  property_count: 2
  slug: mend-dwrresponse-v3-boolean
- name: DWRResponseV3CollectionSourceLibraryResponseDTO_MatchSuggestions
  property_count: 2
  slug: mend-dwrresponse-v3-collection-source-library-response-dto-match-suggestions
- name: DWRResponseV3ListIntegrationDTOV3
  property_count: 2
  slug: mend-dwrresponse-v3-list-integration-dtov3
- name: DWRResponseV3LoginResponseDTO
  property_count: 2
  slug: mend-dwrresponse-v3-login-response-dto
- name: DWRResponseV3MessageDTO
  property_count: 2
  slug: mend-dwrresponse-v3-message-dto
- name: DWRResponseV3ScanDiffResponseDTOV3
  property_count: 2
  slug: mend-dwrresponse-v3-scan-diff-response-dtov3
- name: DWRResponseV3ScanDTOV3
  property_count: 2
  slug: mend-dwrresponse-v3-scan-dtov3
- name: DWRResponseV3ScanSummaryDTOV3
  property_count: 2
  slug: mend-dwrresponse-v3-scan-summary-dtov3
- name: DWRResponseV3UserInfoResponseDTO
  property_count: 2
  slug: mend-dwrresponse-v3-user-info-response-dto
- name: DWRResponseVitalsDTO
  property_count: 2
  slug: mend-dwrresponse-vitals-dto
- name: DWRResponseVulnerabilityFixSummaryInfoDTO
  property_count: 2
  slug: mend-dwrresponse-vulnerability-fix-summary-info-dto
- name: DWRResponseVulnerabilityProfileDTO
  property_count: 2
  slug: mend-dwrresponse-vulnerability-profile-dto
- name: Initiates the update process for an individual In-House library rule
  property_count: 3
  slug: mend-dwrresponse-warning-in-house-rule-dto
- name: Initiates the update process for an individual In-House library rule
  property_count: 3
  slug: mend-dwrresponse-warning-list-in-house-rule-dto
- name: DWRResponseWhiteListRuleDTO
  property_count: 2
  slug: mend-dwrresponse-white-list-rule-dto
- name: FindingsReportExportDTOV3
  property_count: 8
  slug: mend-findings-report-export-dtov3
- name: FindingsReportExportProjectDTOV3
  property_count: 7
  slug: mend-findings-report-export-project-dtov3
- name: GenerateUserKeyRequestDTO
  property_count: 1
  slug: mend-generate-user-key-request-dto
- name: github_com_mend_cloud-native_modules_common_model.FindingStatus
  property_count: 21
  slug: mend-github-com-mend-cloud-native-modules-common-model-finding-status
- name: github_com_mend_cloud-native_modules_scanner_model.Package
  property_count: 4
  slug: mend-github-com-mend-cloud-native-modules-scanner-model-package
- name: github_com_mend_cloud-native_modules_scanner_model.SecretFinding
  property_count: 14
  slug: mend-github-com-mend-cloud-native-modules-scanner-model-secret-finding
- name: GroupRoleRequestDTO
  property_count: 3
  slug: mend-group-role-request-dto
- name: GroupRoleRequestDTOV3
  property_count: 3
  slug: mend-group-role-request-dtov3
- name: InHouseRequestDTO
  property_count: 3
  slug: mend-in-house-request-dto
- name: InviteUserRequestDTO
  property_count: 1
  slug: mend-invite-user-request-dto
- name: LabelRequestDTOV3
  property_count: 2
  slug: mend-label-request-dtov3
- name: LibraryLicenseRequestDTO
  property_count: 3
  slug: mend-library-license-request-dto
- name: LibraryMatchSuggestionsRequestDTOV3_MatchSuggestions
  property_count: 2
  slug: mend-library-match-suggestions-request-dtov3-match-suggestions
- name: LoginModelDTO
  property_count: 3
  slug: mend-login-model-dto
- name: LoginModelDTOV3
  property_count: 2
  slug: mend-login-model-dtov3
- name: model.SecurityFindingExternal
  property_count: 20
  slug: mend-model-security-finding-external
- name: MultiContextRequestDTOV3
  property_count: 2
  slug: mend-multi-context-request-dtov3
- name: OrganizationLabelRequestDTO
  property_count: 2
  slug: mend-organization-label-request-dto
- name: PolicyRequestDTO
  property_count: 4
  slug: mend-policy-request-dto
- name: ProjectListRequestDTO
  property_count: 1
  slug: mend-project-list-request-dto
- name: ReportExportProcessDTO
  property_count: 18
  slug: mend-report-export-process-dto
- name: SbomScanResponseDTO
  property_count: 4
  slug: mend-sbom-scan-response-dto
- name: SessionInfo
  property_count: 8
  slug: mend-session-info
- name: SourceFileRemappingAppRequestDTOV3
  property_count: 6
  slug: mend-source-file-remapping-app-request-dtov3
- name: SourceFileRemappingOrgRequestDTOV3
  property_count: 5
  slug: mend-source-file-remapping-org-request-dtov3
- name: SourceFilesRemappingAsyncStatusDtoV3
  property_count: 4
  slug: mend-source-files-remapping-async-status-dto-v3
- name: StreamingResponseBody
  property_count: 0
  slug: mend-streaming-response-body
- name: UpdateGroupRequestDTO
  property_count: 2
  slug: mend-update-group-request-dto
- name: UpdateInHouseRuleRequestDTO
  property_count: 4
  slug: mend-update-in-house-rule-request-dto
- name: UpdateInHouseRulesRequestDTO
  property_count: 5
  slug: mend-update-in-house-rules-request-dto
- name: UpdatePrioritiesRequestDTO
  property_count: 1
  slug: mend-update-priorities-request-dto
- name: UpdateRiskRequestDTO
  property_count: 3
  slug: mend-update-risk-request-dto
- name: UpdateWhiteListRuleRequestDTO
  property_count: 2
  slug: mend-update-white-list-rule-request-dto
- name: UpdateWhiteListRuleDTO
  property_count: 3
  slug: mend-update-white-list-rules-request-dto
- name: v3.V3BaseResponse-v3_V3TestRunTriggerResponse
  property_count: 2
  slug: mend-v3-v3-base-response-v3-v3-test-run-trigger-response
- name: v3.V3ImplementationWeaknessResponse
  property_count: 10
  slug: mend-v3-v3-implementation-weakness-response
- name: v3.V3TestRunTriggerRequest
  property_count: 3
  slug: mend-v3-v3-test-run-trigger-request
jsonld:
- class_count: 120
  name: Mend Context
  property_count: 225
  slug: mend-context
layout: provider
mcp_servers:
- description: Remote MCP server at api-docs.mend.io over HTTP requiring OAuth; 7 tools listed.
  name: Mend MCP Server
  slug: mend-api-docs
modified: '2026-07-20'
name: Mend
nav: Providers
network: true
overview: 'Mend publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 136 APIs, including Access Management API, Access Management - Organizations API, Administration - Groups API, and 133 more. Tagged areas include Application Security, Software Composition Analysis, SAST, Container Security, and AI Security.


  The Mend catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Mend''s developer surface includes pricing, authentication, changelog, CLI, documentation, API reference, getting-started guide, and 39 more developer resources.'
plans:
- name: Mend Plans Pricing
  plan_count: 3
  slug: mend-plans-pricing
random_paper: 20
rules:
- authorship: generated
  effective_rule_count: 58
  extends:
  - spectral:oas
  name: Mend API Rules
  rule_count: 17
  severity_counts:
    error: 10
    hint: 0
    info: 3
    warn: 4
  slug: mend-rules
score:
  band: exemplar
  composite: 69.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.39
      facet: regulatory
      mean: 15.1
      score: 24.4
      weight: 0.15
    - against: peer mean
      contribution: 2.62
      facet: upsert
      mean: 7.06
      score: 33.3
      weight: 0.1
    base: 65.91
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 69.93
  coverage:
    artifact_dirs: 43
    catalog_earned: 77.8
    catalog_earned_first_party: 12.0
    catalog_gap: 37.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 95.7
    contract_governance: 22.0
    contract_quality: 75.7
    developer_ergonomics: 66.9
    discoverability: 75.0
    operational_transparency: 33.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 69.9
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 136
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 24.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 33.3
screenshot: https://apis.io/screenshots/mend/mend-2026-08-07T172510.png
security:
- kind: authentication
  name: Mend Authentication
  slug: mend-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Mend Domain Security
  slug: mend-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Mend Trust Center
  slug: mend-trust-center
  summary_line: trust center published
skill_count: 3
skills:
- name: export-sbom-report
  slug: mend-export-sbom-report
  url: https://artifacts.apis.io/mend/skills/mend-export-sbom-report.md
- name: monitor-zero-day-events
  slug: mend-monitor-zero-day-events
  url: https://artifacts.apis.io/mend/skills/mend-monitor-zero-day-events.md
- name: triage-security-findings
  slug: mend-triage-security-findings
  url: https://artifacts.apis.io/mend/skills/mend-triage-security-findings.md
slug: mend
tags:
- Application Security
- Software Composition Analysis
- SAST
- Container Security
- AI Security
- Dependency Management
- Vulnerability Management
- DevSecOps
- SBOM
- Open Source Security
- Company
website: https://www.mend.io/
---
