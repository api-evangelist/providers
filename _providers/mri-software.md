---
access_model:
  confidence: high
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: derived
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 26.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 99
  human_in_the_loop: 0
  name: MRI Software Agentic Access
  operation_count: 190
  slug: mri-software-agentic-access
  summary_line: 190 operations · 99 acting
api_count: 1
apis:
- description: An open and connected ecosystem of secure REST APIs built by MRI and its partners that enables controlled data exchange between MRI's core property management and accounting platform and third-party o
  name: MRI Information Exchange (MIX) API
  slug: mri-information-exchange-api
- description: REST APIs providing programmatic access to MRI's core property management platform, covering residential and commercial property portfolios, units, leases, resident ledgers, maintenance work orders, a
  name: MRI Property Management X API
  slug: mri-property-management-api
- baseURL: https://api.whosonlocation.com/v1
  baseurl_source: declared
  description: <p>All asset types are associated with an asset group. An asset group connects asset types that have similar characteristics. Use the API to retrieve a list of all asset groups, add or update, or dele
  name: MRI Software Asset groups API
  phrasing_intents:
  - id: getAssetGroupList
    intent: List asset groups
    question: What asset groups exist in OnLocation?
  - id: createAssetGroup
    intent: Create an asset group
    question: How do I group assets together so I can assign them to a location?
  - id: getAssetGroup
    intent: Get an asset group
    question: What class and description does a given asset group have?
  - id: updateAssetGroup
    intent: Update an asset group
    question: How do I rename an existing asset group?
  - id: deleteAssetGroup
    intent: Delete an asset group
    question: How do I delete an asset group I no longer use?
  phrasing_ops: 5
  slug: mri-software-asset-groups-api
- baseURL: https://api.whosonlocation.com/v1
  baseurl_source: declared
  description: <p>Manage the movement of assets using the API. Retrieve a list of all asset movements, view a specific movement, and update an movement.</p><p>Learn more about assets in the <a href='https://onlocati
  name: MRI Software Asset movements API
  phrasing_intents:
  - id: getAssetMovementList
    intent: List asset movements
    question: Which assets have been moved out of stock recently?
  - id: getAssetMovement
    intent: Get an asset movement
    question: What are the details of one asset movement?
  - id: updateAssetMovement
    intent: Update an asset movement
    question: How do I record that an asset was returned by a staff member?
  phrasing_ops: 3
  slug: mri-software-asset-movements-api
- baseURL: https://api.whosonlocation.com/v1
  baseurl_source: declared
  description: <p>An asset type is a subset of an asset group. Use the API to retrieve a list of all asset types, add or update, or delete an asset type.</p><p>Learn more about assets in the <a href='https://onlocat
  name: MRI Software Asset types API
  phrasing_intents:
  - id: getAssetTypeList
    intent: List asset types
    question: What asset types are defined for tagging assets?
  - id: createAssetType
    intent: Create an asset type
    question: How do I define a new asset type for my assets?
  - id: getAssetType
    intent: Get an asset type
    question: What name and group does a given asset type have?
  - id: updateAssetType
    intent: Update an asset type
    question: How do I rename an existing asset type?
  - id: deleteAssetType
    intent: Delete an asset type
    question: How do I remove an asset type I no longer use?
  phrasing_ops: 5
  slug: mri-software-asset-types-api
- baseURL: https://api.whosonlocation.com/v1
  baseurl_source: declared
  description: <p>Manage your organization’s assets with OnLocation. Use the API to retrieve a list of assets, add or update, or delete an asset, or issue or return an asset. Your account owner must first enable the
  name: MRI Software Assets API
  phrasing_intents:
  - id: getAssetList
    intent: List assets
    question: Which assets are tracked in the asset register?
  - id: createAsset
    intent: Create an asset
    question: How do I add a new asset to the register?
  - id: getAsset
    intent: Retrieve an asset
    question: What details are stored for a specific asset?
  - id: updateAsset
    intent: Update an asset
    question: Can I change the notes or location of an existing asset?
  - id: deleteAsset
    intent: Delete an asset
    question: How do I remove an asset from the register?
  - id: issueAsset
    intent: Issue an asset to someone
    question: How do I issue an asset to a staff member?
  - id: returnAsset
    intent: Return an asset
    question: How do I record that an issued asset has been returned?
  phrasing_ops: 7
  slug: mri-software-assets-api
- baseURL: https://api.whosonlocation.com/v1
  baseurl_source: declared
  description: <p>When records are created, updated or deleted within your account, an audit log is created. Use the audit log API to retrieve the last 30 days worth of data corresponding to changes within your acco
  name: MRI Software Audit log API
  phrasing_intents:
  - id: getAuditlogList
    intent: List audit log entries
    question: Who changed what in OnLocation recently?
  - id: getAuditSettings
    intent: Get audit log settings
    question: What audit logging is turned on?
  phrasing_ops: 2
  slug: mri-software-audit-log-api
- baseURL: https://api.whosonlocation.com/v1
  baseurl_source: declared
  description: <p>Each certification added to an employee or contractor profile can have a document attached. Use the API to return a list of certification documents, and update or delete a certification document.</
  name: MRI Software Certification holder documents API
  phrasing_intents:
  - id: getCertificationHolderDocuments
    intent: List a certification holder's documents
    question: What documents has a certification holder uploaded?
  - id: saveCertificationHolderDocument
    intent: Upload a certification holder document
    question: How do I upload a certificate document for a holder?
  - id: getCertificationHolderDocument
    intent: Retrieve one certification holder document
    question: Can I fetch a single document a holder uploaded?
  - id: deleteCertificationHolderDocument
    intent: Delete a certification holder document
    question: How do I remove a document a holder uploaded?
  phrasing_ops: 4
  slug: mri-software-certification-holder-documents-api
- baseURL: https://api.whosonlocation.com/v1
  baseurl_source: declared
  description: '<p>Certifications can be assigned to employees and contractors. Each certification record includes the dates that the certification is valid for, along with the person''s name, email, and if there are '
  name: MRI Software Certification holders API
  phrasing_intents:
  - id: getCertificationHolderList
    intent: List employees and contractors holding a certification
    question: Who holds a given certification, like a trademark certificate?
  - id: createCertificationHolder
    intent: Add a holder to a certification
    question: How do I add a contractor to a certification?
  - id: getCertificationHolder
    intent: Get a certification holder
    question: What are the details of one certification holder?
  - id: updateCertificationHolder
    intent: Update a certification holder
    question: Can I change the valid-to date of a certification holder?
  - id: deleteCertificationHolder
    intent: Remove a certification holder
    question: How do I remove someone from a certification?
  phrasing_ops: 5
  slug: mri-software-certification-holders-api
- baseURL: https://api.whosonlocation.com/v1
  baseurl_source: declared
  description: <p>Certification types are used to group similar types of certifications, for example qualifications, certificates, licenses, degrees. Use the API to return the full list of certification types, or ad
  name: MRI Software Certification types API
  phrasing_intents:
  - id: getCertificationTypeList
    intent: List certification types
    question: What certification types can I assign to a certification?
  - id: createCertificationType
    intent: Create a certification type
    question: How do I add a new certification type?
  - id: getCertificationType
    intent: Retrieve a certification type
    question: What is the name of a certification type?
  - id: updateCertificationType
    intent: Update a certification type
    question: Can I rename an existing certification type?
  - id: deleteCertificationType
    intent: Delete a certification type
    question: How do I remove a certification type?
  phrasing_ops: 5
  slug: mri-software-certification-types-api
- baseURL: https://api.whosonlocation.com/v1
  baseurl_source: declared
  description: <p>Certifications are used to record employee and contractor accreditations in OnLocation. Use the API to retrieve the certifications created for your organization, add or update, or delete a certific
  name: MRI Software Certifications API
  phrasing_intents:
  - id: getCertificationList
    intent: List certifications
    question: What certifications are available to assign to staff?
  - id: createCertification
    intent: Create a certification
    question: How do I add a new certification type for contractors?
  - id: getCertification
    intent: Get a certification
    question: How do I look up one certification by ID?
  - id: updateCertification
    intent: Update a certification
    question: Can I change the description of an existing certification?
  - id: deleteCertification
    intent: Delete a certification
    question: How do I remove a certification type?
  phrasing_ops: 5
  slug: mri-software-certifications-api
- baseURL: https://api.whosonlocation.com/v1
  baseurl_source: declared
  description: The Communities API from MRI Software — 2 operation(s) for communities.
  name: MRI Software Communities API
  phrasing_intents:
  - id: getCommunityList
    intent: List communities
    question: Which communities exist in the onLocation system?
  - id: createCommunity
    intent: Create a community
    question: How do I create a new community?
  - id: getCommunity
    intent: Retrieve a community
    question: What are the details of a specific community?
  - id: updateCommunity
    intent: Update a community
    question: How do I rename an existing community?
  phrasing_ops: 4
  slug: mri-software-communities-api
- baseURL: https://api.whosonlocation.com/v1
  baseurl_source: declared
  description: The Community field list API from MRI Software — 1 operation(s) for community field list.
  name: MRI Software Community field list API
  phrasing_intents:
  - id: getCommunityFieldList
    intent: List a community's fields
    question: What fields are configured for a community?
  phrasing_ops: 1
  slug: mri-software-community-field-list-api
- baseURL: https://api.whosonlocation.com/v1
  baseurl_source: declared
  description: The Community field tabs API from MRI Software — 1 operation(s) for community field tabs.
  name: MRI Software Community field tabs API
  phrasing_intents:
  - id: getCommunityTabList
    intent: List field tabs in a community
    question: What field tabs exist in a community and in what order?
  phrasing_ops: 1
  slug: mri-software-community-field-tabs-api
- baseURL: https://api.whosonlocation.com/v1
  baseurl_source: declared
  description: The Community member movements API from MRI Software — 2 operation(s) for community member movements.
  name: MRI Software Community member movements API
  phrasing_intents:
  - id: getCommunityMemberMovementList
    intent: List community member movements
    question: How do I see where members moved in a community?
  - id: createOrUpdateCommunityMemberMovement
    intent: Record a member's onsite or offsite movement
    question: How do I record that a member arrived at a location?
  - id: getCommunityMemberMovement
    intent: Get one community member movement
    question: How do I look up a single member movement record?
  phrasing_ops: 3
  slug: mri-software-community-member-movements-api
- baseURL: https://api.whosonlocation.com/v1
  baseurl_source: declared
  description: The CommunityMembers API from MRI Software — 2 operation(s) for communitymembers.
  name: MRI Software Community Members API
  phrasing_intents:
  - id: getCommunityMemberList
    intent: List members of a community
    question: Who are the members of a community?
  - id: createCommunityMember
    intent: Add a member to a community
    question: How do I add a new person to a community?
  - id: getCommunityMember
    intent: Get a community member
    question: What title and email does a community member have?
  - id: updateCommunityMember
    intent: Update a community member
    question: How do I change a community member's email?
  - id: deleteCommunityMember
    intent: Delete a community member
    question: How do I remove someone from a community?
  phrasing_ops: 5
  slug: mri-software-communitymembers-api
- baseURL: https://api.whosonlocation.com/v1
  baseurl_source: declared
  description: <p>Contractor contact role types are used to categorize contractor members. Use the API to retrieve a list of role types set up at your organization.</p><p>Learn more about role types in the <a href='
  name: MRI Software Contractor contact role types API
  phrasing_intents:
  - id: getContractorRole
    intent: List contractor contact role types
    question: What contact roles have been created for contractors in my organization?
  phrasing_ops: 1
  slug: mri-software-contractor-contact-role-types-api
- baseURL: https://api.whosonlocation.com/v1
  baseurl_source: declared
  description: <p>Contractor organization insurance policies can have documents attached to them. Use the API to retrieve a list of all documents attached to a policy, add new documents, and update or delete existin
  name: MRI Software Contractor insurance documents API
  phrasing_intents:
  - id: getContractorInsuranceDocumentsList
    intent: List documents on a contractor policy
    question: What documents are attached to a contractor's insurance policy?
  - id: saveContractorInsuranceDocument
    intent: Add a document to a contractor policy
    question: How do I upload a new insurance document onto a contractor's policy?
  - id: getContractorInsuranceDocument
    intent: Get one document on a contractor policy
    question: How do I download a single document from a contractor's insurance policy?
  - id: deleteContractorInsuranceDocument
    intent: Delete a document from a contractor policy
    question: How do I remove a document from a contractor's insurance policy?
  phrasing_ops: 4
  slug: mri-software-contractor-insurance-documents-api
- baseURL: https://api.whosonlocation.com/v1
  baseurl_source: declared
  description: <p>Insurance management in OnLocation is used to manage contractor organizations' insurance policies. Use the API to retrieve a list of all insurance policies, add new ones, and update or delete exist
  name: MRI Software Contractor insurance policies API
  phrasing_intents:
  - id: getContractorList
    intent: List contractor insurance policies
    question: Which contractor insurance policies are on file?
  - id: createContractorInsurance
    intent: Add a contractor insurance policy
    question: How do I add a new contractor insurance policy?
  - id: getContractorInsurance
    intent: Get a contractor insurance policy
    question: What are the details of one contractor insurance policy?
  - id: updateContractorInsurance
    intent: Update a contractor insurance policy
    question: How do I change the expiry date of an existing contractor insurance policy?
  - id: deleteContractorInsurance
    intent: Delete a contractor insurance policy
    question: How do I remove a contractor insurance policy?
  - id: getSpInsuranceTypeList
    intent: List contractor insurance types
    question: Which insurance types are configured for my organization?
  phrasing_ops: 6
  slug: mri-software-contractor-insurance-policies-api
- baseURL: https://api.whosonlocation.com/v1
  baseurl_source: declared
  description: <p>Each time a contractor signs in or out, they create a movement. Use the API to return all contractor member movements, or add or update a movement record.</p>
  name: MRI Software Contractor member movements API
  phrasing_intents:
  - id: getContractorMemberMovement
    intent: List contractor onsite movements
    question: How do I see where contractors have moved on-site?
  - id: updateContractorMemberMovement
    intent: Record a contractor's onsite movement
    question: How do I record a contractor signing in or out?
  phrasing_ops: 2
  slug: mri-software-contractor-member-movements-api
- baseURL: https://api.whosonlocation.com/v1
  baseurl_source: declared
  description: <p>A contractor member belongs to an organization that is contracted to provide a service. Each member has a profile in OnLocation that includes their contact details, status, access permission dates,
  name: MRI Software Contractor members API
  phrasing_intents:
  - id: getContractorMemberList
    intent: List contractor organization members
    question: Who are all the contractors in my organization?
  - id: createContractorMember
    intent: Add a contractor organization member
    question: How do I add a new contractor to the organization?
  - id: getContractorMember
    intent: Get a contractor organization member
    question: What is the profile of one contractor member?
  - id: updateContractorMember
    intent: Update a contractor organization member
    question: How do I change a contractor's phone number or location?
  - id: deleteContractorMember
    intent: Delete a contractor organization member
    question: How do I remove a contractor from the organization?
  phrasing_ops: 5
  slug: mri-software-contractor-members-api
- baseURL: https://api.whosonlocation.com/v1
  baseurl_source: declared
  description: <p>Each contractor organization has individual members that are authorized to work on-site. A contractor member can belong to multiple contractor organizations in OnLocation.</p> <p>Use the API to ret
  name: MRI Software Contractor membership API
  phrasing_intents:
  - id: getContractorMembershipList
    intent: List contractor memberships
    question: Which contractors are members of each organization?
  - id: createContractorMembership
    intent: Add a contractor to an organization
    question: How do I add a contractor to an organization?
  - id: getContractorMembership
    intent: Get a contractor membership
    question: What roles and locations does a specific contractor membership have?
  - id: updateContractorMembership
    intent: Update a contractor membership
    question: Can I change the roles or locations on an existing contractor membership?
  - id: deleteContractorMembership
    intent: Remove a contractor membership
    question: How do I remove a contractor from an organization?
  phrasing_ops: 5
  slug: mri-software-contractor-membership-api
- baseURL: https://api.whosonlocation.com/v1
  baseurl_source: declared
  description: '<p>Categories are used to describe the different functions of your contractor organizations. You can use them to sort your organizations and make it easier to report on them and create triggers. </p> '
  name: MRI Software Contractor organization categories API
  phrasing_intents:
  - id: getSpCategoryList
    intent: List contractor organization categories
    question: What contractor organization categories are available?
  - id: createSpCategory
    intent: Create a contractor organization category
    question: How do I add a new contractor organization category?
  - id: getSpCategory
    intent: Get a contractor organization category
    question: How do I look up one contractor organization category by ID?
  - id: updateSpCategory
    intent: Update a contractor organization category
    question: Can I rename an existing contractor organization category?
  - id: deleteSpCategory
    intent: Delete a contractor organization category
    question: How do I remove a contractor organization category?
  phrasing_ops: 5
  slug: mri-software-contractor-organization-categories-api
- baseURL: https://api.whosonlocation.com/v1
  baseurl_source: declared
  description: <p>Groups are a subset of contractor organization categories. For example, electrical, cleaning, and maintenance could be groups under the facilities category. They are used to organize your organizat
  name: MRI Software Contractor organization groups API
  phrasing_intents:
  - id: getSpGroupList
    intent: List contractor organization groups
    question: Which contractor organization groups exist?
  - id: createSpGroup
    intent: Create a contractor organization group
    question: How do I create a new contractor organization group?
  - id: getSpGroup
    intent: Get a contractor organization group
    question: What are the details of a contractor organization group?
  - id: updateSpGroup
    intent: Update a contractor organization group
    question: How do I rename an existing contractor organization group?
  - id: deleteSpGroup
    intent: Delete a contractor organization group
    question: How do I delete a contractor organization group?
  phrasing_ops: 5
  slug: mri-software-contractor-organization-groups-api
- baseURL: https://api.whosonlocation.com/v1
  baseurl_source: declared
  description: <p>A contractor organization is contracted to provide a service. Each organization has a profile in OnLocation that includes contact information, status, location access, insurance policies, and linke
  name: MRI Software Contractor organizations API
  phrasing_intents:
  - id: getContractorOrganisationList
    intent: List contractor organizations
    question: Which contractor organizations are registered in OnLocation?
  - id: createContractorOrganisation
    intent: Create a contractor organization
    question: How do I add a new contractor organization?
  - id: getContractorOrganisation
    intent: Get a contractor organization
    question: What are the details of one contractor organization?
  - id: updateContractorOrganization
    intent: Update a contractor organization
    question: How do I change an existing contractor organization's details?
  - id: deleteContractorOrganisation
    intent: Delete a contractor organization
    question: How do I remove a contractor organization?
  - id: getSpOrgGroup
    intent: Get a contractor organization's group
    question: Which group is a contractor organization assigned to?
  - id: updateSpOrgGroup
    intent: Update a contractor organization's group
    question: How do I change which group a contractor organization belongs to?
  phrasing_ops: 7
  slug: mri-software-contractor-organizations-api
- baseURL: https://api.whosonlocation.com/v1
  baseurl_source: declared
  description: <p>Users can add new tabs to organize the custom fields in their employee or contractor profiles. Use the custom fields API to retrieve any employee, contractor organization, and contractor member cus
  name: MRI Software Custom field tabs API
  phrasing_intents:
  - id: getCustomFieldTabList
    intent: List custom field tabs
    question: Which custom field tabs are set up for staff, contractors or contractor members?
  phrasing_ops: 1
  slug: mri-software-custom-field-tabs-api
- baseURL: https://api.whosonlocation.com/v1
  baseurl_source: declared
  description: <p>Custom fields are used to record information that is not covered by the the default employee and contractor profile fields. Use the custom fields API to retrieve any employee custom fields, contrac
  name: MRI Software Custom fields API
  phrasing_intents:
  - id: getCustomFieldElementTypeList
    intent: List custom fields for an element type
    question: What custom fields are defined for staff, contractor organizations or members?
  phrasing_ops: 1
  slug: mri-software-custom-fields-api
- baseURL: https://api.whosonlocation.com/v1
  baseurl_source: declared
  description: <p>When someone answers a custom question in a questionnaire submission, OnLocation records their submission and links it to the questionnaire submission ID and custom question ID.</p><p>Use the API t
  name: MRI Software Custom question answers API
  phrasing_intents:
  - id: getCustomQuestionnaireSubmissionAnswerList
    intent: List custom questionnaire answers
    question: What answers did users give to custom questions on a submission?
  - id: getCustomQuestionnaireSubmissionAnswer
    intent: Get one custom question answer
    question: How do I read a single custom question answer by ID?
  phrasing_ops: 2
  slug: mri-software-custom-question-answers-api
- baseURL: https://api.whosonlocation.com/v1
  baseurl_source: declared
  description: Returns a list of all custom questionnaire submissions (excluding the answers). Includes location, kiosk, who submitted the answer, where the movement took place, date and time.
  name: MRI Software Custom questionnaire submissions API
  phrasing_intents:
  - id: getCustomQuestionnaireSubmissionList
    intent: List custom questionnaire submissions
    question: How do I pull every custom questionnaire submission on a location?
  - id: getCustomQuestionnaireSubmission
    intent: Get a custom questionnaire submission
    question: How do I look up one custom questionnaire submission by ID?
  phrasing_ops: 2
  slug: mri-software-custom-questionnaire-submissions-api
- baseURL: https://api.whosonlocation.com/v1
  baseurl_source: declared
  description: <p>A custom questionnaire is a set of custom questions that are asked during sign in, sign out, or visitor pre-registration. The custom questionnaire API retrieves your custom questionnaires and can r
  name: MRI Software Custom questionnaires API
  phrasing_intents:
  - id: getCustomQuestionnaireList
    intent: List custom questionnaires
    question: Which custom questionnaires have been created in OnLocation?
  - id: getCustomQuestionnaire
    intent: Get a custom questionnaire
    question: How do I look up one custom questionnaire by its ID?
  phrasing_ops: 2
  slug: mri-software-custom-questionnaires-api
- baseURL: https://api.whosonlocation.com/v1
  baseurl_source: declared
  description: <p>A custom questionnaire is made up of a set of custom questions. Use the API to list all custom questions created for your organization. View details including the question type (eg multi-choice, wa
  name: MRI Software Custom questions API
  phrasing_intents:
  - id: getCustomQuestionnaireQuestionList
    intent: List custom questions
    question: What custom questions are available for on-location forms?
  - id: getCustomQuestionnaireQuestion
    intent: Get a custom question
    question: Can I fetch one custom question by ID?
  phrasing_ops: 2
  slug: mri-software-custom-questions-api
- baseURL: https://api.whosonlocation.com/v1
  baseurl_source: declared
  description: <p>Each time an employee signs in or out, or moves between zones, they create a movement. Use the API to return all employee movements, or add or update a movement record.</p>
  name: MRI Software Employee movements API
  phrasing_intents:
  - id: getStaffMovementList
    intent: List employee sign-in and sign-out events
    question: Can I see every staff member's sign-in and sign-out events?
  - id: createOrUpdateStaffMovement
    intent: Record or update an employee movement
    question: How do I record that a staff member arrived at a location?
  - id: getStaffMovement
    intent: Retrieve one employee movement
    question: Can I look up a single employee movement by ID?
  phrasing_ops: 3
  slug: mri-software-employee-movements-api
- baseURL: https://api.whosonlocation.com/v1
  baseurl_source: declared
  description: <p>Each employee has a profile in OnLocation. It contains their name, contact information, locations, department, user roles and role types, and tokens.</p></p>Use the employee API to return a list of
  name: MRI Software Employees API
  phrasing_intents:
  - id: getStaffList
    intent: List all employees
    question: How do I get the full list of employees in OnLocation?
  - id: updateStaffList
    intent: Bulk update employees
    question: How do I bulk update employee records from a CSV file?
  - id: createStaff
    intent: Add an employee profile
    question: How do I add a new staff member to OnLocation?
  - id: getStaffPhoto
    intent: Download an employee's photo
    question: How do I download the profile photo of an employee?
  - id: updateStaffProfileImage
    intent: Replace an employee's photo
    question: How do I replace an employee's profile photo?
  - id: getStaffProfileImage
    intent: Check an employee's photo exists
    question: How do I check whether an employee has a profile photo without downloading it?
  - id: getStaff
    intent: Get one employee's record
    question: How do I look up a single employee by ID?
  - id: updateStaff
    intent: Update an employee's record
    question: How do I change an employee's phone number or email?
  phrasing_ops: 10
  slug: mri-software-employees-api
- baseURL: https://api.whosonlocation.com/v1
  baseurl_source: declared
  description: '<p>Induction courses are to record if an employee or contractor has completed required training. There are four types of induction course in OnLocation: internal, external, eLearning and SCORM Cloud. '
  name: MRI Software Induction courses API
  phrasing_intents:
  - id: getInductionList
    intent: List induction courses
    question: What induction courses are available?
  - id: createInduction
    intent: Create an induction course
    question: How do I add a new induction course?
  - id: getInduction
    intent: Get an induction course
    question: What are the details of one induction course?
  - id: updateInduction
    intent: Update an induction course
    question: How do I change the description of an existing induction course?
  - id: deleteInduction
    intent: Delete an induction course
    question: How do I remove an induction course?
  phrasing_ops: 5
  slug: mri-software-induction-courses-api
- baseURL: https://api.whosonlocation.com/v1
  baseurl_source: declared
  description: <p>An induction holder is someone who has completed an induction course. Induction holder records include the learner's name, email, status of the course, the number of attempts, when it's due to be r
  name: MRI Software Induction holders API
  phrasing_intents:
  - id: getInductionHolderList
    intent: List holders of an induction course
    question: Who holds a particular induction course?
  - id: createOrUpdateInductionHolder
    intent: Add or update an induction holder
    question: How do I add a staff member to an induction course?
  - id: getInductionHolder
    intent: Get one induction holder
    question: What are the details of one induction holder?
  - id: updateInductionHolder
    intent: Update an induction holder
    question: How do I mark an induction holder as completed?
  - id: deleteInductionHolder
    intent: Remove an induction holder
    question: How do I remove someone from an induction course?
  phrasing_ops: 5
  slug: mri-software-induction-holders-api
- baseURL: https://api.whosonlocation.com/v1
  baseurl_source: declared
  description: <p>Departments are used to assign employees to different operational areas of a location. Use the API to retrieve a list of all departments, create new departments and the locations they apply to, upd
  name: MRI Software Location departments API
  phrasing_intents:
  - id: getDepartmentList
    intent: List departments
    question: Which departments exist in our organization?
  - id: createDepartment
    intent: Create a department
    question: How do I add a new department to the organization?
  - id: getDepartment
    intent: Retrieve a department
    question: How do I look up one department by its ID?
  - id: updateDepartment
    intent: Update a department
    question: Can I rename an existing department?
  - id: deleteDepartment
    intent: Delete a department
    question: How do I remove a department we no longer use?
  phrasing_ops: 5
  slug: mri-software-location-departments-api
- baseURL: https://api.whosonlocation.com/v1
  baseurl_source: declared
  description: <p>Zone groups are used to group your location's zones together. For example, a zone group may be a building and each floor is a zone. Use the API to retrieve a list of all zone groups, add new zone g
  name: MRI Software Location zone groups API
  phrasing_intents:
  - id: getZoneGroupList
    intent: List zone groups
    question: What zone groups are defined in OnLocation?
  - id: createZoneGroup
    intent: Create a zone group
    question: How do I create a new zone group?
  - id: getZoneGroup
    intent: Retrieve a zone group
    question: What are the details of one zone group?
  - id: updateZoneGroup
    intent: Update a zone group
    question: How do I rename an existing zone group?
  - id: deleteZoneGroup
    intent: Delete a zone group
    question: How do I delete a zone group?
  phrasing_ops: 5
  slug: mri-software-location-zone-groups-api
- baseURL: https://api.whosonlocation.com/v1
  baseurl_source: declared
  description: <p>Zones are used to split your location into specific areas. If you use the Desks and Spaces add-on, you can also create bookable workspaces within each zone. Use the API to retrieve a list of all zo
  name: MRI Software Location zones API
  phrasing_intents:
  - id: getZoneList
    intent: List zones
    question: What zones are set up in my location?
  - id: createZone
    intent: Create a zone
    question: How do I create a new zone for a location?
  - id: getZone
    intent: Get a zone
    question: What are the details of one zone?
  - id: updateZone
    intent: Update a zone
    question: How do I change the maximum occupancy of an existing zone?
  - id: deleteZone
    intent: Delete a zone
    question: How do I permanently remove a zone?
  - id: putZoneByIdArchive
    intent: Archive a zone
    question: How do I archive a zone so it can't be reactivated?
  - id: linkZone
    intent: Link a zone to an access point
    question: How do I attach a zone to an access point?
  - id: unlinkZone
    intent: Unlink a zone from an access point
    question: How do I detach a zone from an access point?
  phrasing_ops: 8
  slug: mri-software-location-zones-api
- baseURL: https://api.whosonlocation.com/v1
  baseurl_source: declared
  description: <p>Each OnLocation account is made up of one or more locations. A location record contains the name, contact details, timezone, date format, employee count, and the access points set up for that locat
  name: MRI Software Locations API
  phrasing_intents:
  - id: getLocationList
    intent: List all locations
    question: Which locations are set up in my account?
  - id: createLocation
    intent: Add a new location
    question: How do I add a new office location to my account?
  - id: getLocation
    intent: Get a location's details
    question: What are the details of one location?
  - id: updateLocation
    intent: Update a location's details
    question: How do I change the address or phone number of an existing location?
  - id: deleteLocation
    intent: Delete a location
    question: How do I remove a location from my account?
  phrasing_ops: 5
  slug: mri-software-locations-api
- baseURL: https://api.whosonlocation.com/v1
  baseurl_source: declared
  description: OnLocation sends email, SMS, and OnLocation Mobile push notifications. Use the notification API to retrieve a list of all notifications and provide a notification ID to retrieve a single notification.
  name: MRI Software Notifications API
  phrasing_intents:
  - id: getNotificationList
    intent: List all notifications
    question: What notifications have been sent across my location?
  - id: getNotification
    intent: Retrieve a notification
    question: How do I look up one notification by its ID?
  phrasing_ops: 2
  slug: mri-software-notifications-api
- baseURL: https://api.whosonlocation.com/v1
  baseurl_source: declared
  description: <p>A pre-registered visitor is someone who has been approved by an employee to visit a location. Each visitor is linked to a visit event. Use the pre-registered visitor API to retrieve your pre-regist
  name: MRI Software Pre-registered visitors API
  phrasing_intents:
  - id: getVisitorRegisterList
    intent: List pre-registered visitor events
    question: Who has pre-registered for events at our locations?
  - id: createVisitorRegister
    intent: Add a pre-registered visitor event
    question: How do I pre-register a visitor for an event?
  - id: getVisitorRegister
    intent: Retrieve a pre-registered visitor event
    question: What details are on a pre-registered visitor event?
  - id: updateVisitorRegister
    intent: Update a pre-registered visitor event
    question: Can I change the time or staff on a pre-registered visitor event?
  - id: deleteVisitorRegister
    intent: Delete a pre-registered visitor event
    question: Can I remove a pre-registered visitor event?
  phrasing_ops: 5
  slug: mri-software-pre-registered-visitors-api
- baseURL: https://api.whosonlocation.com/v1
  baseurl_source: declared
  description: The qualifications endpoints have been deprecated as Qualifications Management has been renamed Certifications Management. Use the <a href='/openapi/wol/tag/Certification-holder-documents/'>certificat
  name: MRI Software Qualification holder documents (deprecated) API
  phrasing_intents:
  - id: saveQualificationHolderDocument
    intent: Add a qualification holder document
    question: How do I upload a qualification document for a holder?
  - id: getQualificationHolderDocument
    intent: Get a qualification holder document
    question: How do I download a qualification holder document?
  - id: deleteQualificationHolderDocument
    intent: Delete a qualification holder document
    question: How do I remove a qualification holder document?
  phrasing_ops: 3
  slug: mri-software-qualification-holder-documents-deprecated-api
- baseURL: https://api.whosonlocation.com/v1
  baseurl_source: declared
  description: The qualifications endpoints have been deprecated as Qualifications Management has been renamed Certifications Management. Use the <a href='/openapi/wol/tag/Certification-holders/'>certification holde
  name: MRI Software Qualification holders (deprecated) API
  phrasing_intents:
  - id: getQualificationHolderList
    intent: List holders of a qualification
    question: Who holds a particular qualification?
  - id: createQualificationHolder
    intent: Add a holder to a qualification
    question: How do I add a contractor to a qualification?
  - id: getQualificationHolder
    intent: Get one qualification holder
    question: What are the details of a single qualification holder?
  - id: updateQualificationHolder
    intent: Update a qualification holder
    question: How do I change the dates on an existing qualification holder?
  - id: deleteQualificationHolder
    intent: Delete a qualification holder association
    question: How do I unlink a holder from a qualification?
  - id: getQualificationHolderDocuments
    intent: List documents for a qualification holder
    question: What documents are on file for a qualification holder?
  phrasing_ops: 6
  slug: mri-software-qualification-holders-deprecated-api
- baseURL: https://api.whosonlocation.com/v1
  baseurl_source: declared
  description: The qualifications endpoints have been deprecated as Qualifications Management has been renamed Certifications Management. Use the <a href='/openapi/wol/tag/Certification-types/'>certification types</
  name: MRI Software Qualification types (deprecated) API
  phrasing_intents:
  - id: getQualificatioTypenList
    intent: List qualification types
    question: What qualification types are available for qualifications?
  - id: createQualificationType
    intent: Create a qualification type
    question: How do I add a new qualification type?
  - id: getQualificationType
    intent: Get a qualification type
    question: How do I look up one qualification type by ID?
  - id: updateQualificationType
    intent: Update a qualification type
    question: How do I rename an existing qualification type?
  - id: deleteQualificationType
    intent: Delete a qualification type
    question: How do I remove a qualification type?
  phrasing_ops: 5
  slug: mri-software-qualification-types-deprecated-api
- baseURL: https://api.whosonlocation.com/v1
  baseurl_source: declared
  description: The qualifications endpoints have been deprecated as Qualifications Management has been renamed Certifications Management. Use the <a href='/openapi/wol/tag/Certifications/'>certifications</a> endpoin
  name: MRI Software Qualifications (deprecated) API
  phrasing_intents:
  - id: getQualificationList
    intent: List qualifications
    question: What qualifications are available to assign to staff?
  - id: createQualification
    intent: Create a qualification
    question: How do I add a new qualification for contractors?
  - id: getQualification
    intent: Retrieve a qualification
    question: What category and certification type does a qualification have?
  - id: updateQualification
    intent: Update a qualification
    question: How do I change the category of an existing qualification?
  - id: deleteQualification
    intent: Delete a qualification
    question: How do I remove a qualification that is no longer used?
  phrasing_ops: 5
  slug: mri-software-qualifications-deprecated-api
- baseURL: https://api.whosonlocation.com/v1
  baseurl_source: declared
  description: <p>Each employee can maintain a saved visitor list in OnLocation. Use the saved visitor API to retrieve all saved visitors, add a new saved visitor, or update or delete a saved visitor.</p><p>Learn mo
  name: MRI Software Saved visitors API
  phrasing_intents:
  - id: getVisitorPersonList
    intent: List saved visitors
    question: Which employees have saved visitors in OnLocation?
  - id: getVisitorPerson
    intent: Retrieve a saved visitor
    question: How do I look up one saved visitor by ID?
  - id: deleteVisitorPerson
    intent: Delete a saved visitor
    question: How do I remove a saved visitor?
  phrasing_ops: 3
  slug: mri-software-saved-visitors-api
- baseURL: https://api.whosonlocation.com/v1
  baseurl_source: declared
  description: <p>A visitor event is a record listing the details of a visit, including the visitor's name, where they visited, contact details, basic question answers, and sign in/out mode and time.</p><p>Use the v
  name: MRI Software Visitor events API
  phrasing_intents:
  - id: getVisitorEventList
    intent: List visitor sign-in and sign-out events
    question: Which visitors signed in and out at our site today?
  - id: createVisitorEvent
    intent: Record a visitor's sign-in or sign-out
    question: How do I log a visitor's arrival or departure?
  - id: getVisitorEvent
    intent: Retrieve one visitor event
    question: What details are stored for a single visitor event?
  - id: updateVisitorEvent
    intent: Update a visitor event
    question: Can I correct a visitor's sign-out time?
  - id: deleteVisitorEvent
    intent: Delete a visitor event
    question: Can I remove a visitor's sign-in record?
  phrasing_ops: 5
  slug: mri-software-visitor-events-api
- baseURL: https://api.whosonlocation.com/v1
  baseurl_source: declared
  description: <p>Each visitor group is created by an employee and includes a set of their visitors who are pre-registered to attend the same events. Use the visitor group API to retrieve your visitor group list, ad
  name: MRI Software Visitor groups API
  phrasing_intents:
  - id: getVisitorGroupList
    intent: List visitor groups
    question: Which visitor groups have employees added?
  - id: createVisitorPerson
    intent: Create a visitor group
    question: How do I create a visitor group for a location and staff member?
  - id: getVisitorGroup
    intent: Get a visitor group
    question: What are the details of one visitor group?
  - id: updateVisitorGroup
    intent: Update a visitor group
    question: How do I rename an existing visitor group?
  - id: deleteVisitorGroup
    intent: Delete a visitor group
    question: How do I delete a visitor group?
  phrasing_ops: 5
  slug: mri-software-visitor-groups-api
artifact_total: 125
common:
- group: other
  href: https://artifacts.apis.io/mri-software/capabilities/mri-software-capability-edges.yml
  title: MRI Software Business Capability Map
  type: CapabilityMap
  url: capabilities/mri-software-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/mri-software/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/mri-software/agentic-access/mri-software-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/mri-software-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/mri-software/rules/mri-software-rules.yml
  title: ''
  type: Spectral
  url: rules/mri-software-rules.yml
- group: design
  href: https://artifacts.apis.io/mri-software/json-ld/mri-software-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/mri-software-context.jsonld
- group: design
  href: https://artifacts.apis.io/mri-software/vocabulary/mri-software-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/mri-software-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/mri-software/data-model/mri-software-data-model.yml
  title: ''
  type: DataModel
  url: data-model/mri-software-data-model.yml
- group: operate
  href: https://artifacts.apis.io/mri-software/changelog/mri-software-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/mri-software-changelog.yml
- group: design
  href: https://artifacts.apis.io/mri-software/conventions/mri-software-conventions.yml
  title: ''
  type: Conventions
  url: conventions/mri-software-conventions.yml
- group: auth
  href: https://artifacts.apis.io/mri-software/authentication/mri-software-authentication.yml
  title: ''
  type: Authentication
  url: authentication/mri-software-authentication.yml
- group: auth
  href: https://artifacts.apis.io/mri-software/scopes/mri-software-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/mri-software-scopes.yml
- group: design
  href: https://artifacts.apis.io/mri-software/lifecycle/mri-software-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/mri-software-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/mri-software/errors/mri-software-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/mri-software-problem-types.yml
- group: design
  href: https://artifacts.apis.io/mri-software/conformance/mri-software-conformance.yml
  title: ''
  type: Conformance
  url: conformance/mri-software-conformance.yml
- group: other
  href: https://artifacts.apis.io/mri-software/overlays/mri-software-onlocation-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/mri-software-onlocation-overlay.yaml
- group: auth
  href: https://artifacts.apis.io/mri-software/well-known/mri-software-statuspage-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/mri-software-statuspage-security.txt
- group: auth
  href: https://artifacts.apis.io/mri-software/well-known/mri-software-status-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/mri-software-status-security.txt
- group: agent
  href: https://artifacts.apis.io/mri-software/well-known/mri-software-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/mri-software-well-known.yml
- group: other
  href: https://artifacts.apis.io/mri-software/hosts/mri-software-hosts.yml
  title: ''
  type: Hosts
  url: hosts/mri-software-hosts.yml
- group: build
  href: https://artifacts.apis.io/mri-software/integrations/mri-software-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/mri-software-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/mri-software/vendors/mri-software-vendors.yml
  title: ''
  type: Vendors
  url: vendors/mri-software-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.mrisoftware.com/terms-of-use/
- group: operate
  title: ''
  type: Support
  url: https://www.mrisoftware.com/contact-support/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.mrisoftware.com/privacy-policy/
- group: company
  title: ''
  type: Newsroom
  url: https://www.mrisoftware.com/news/
- group: start
  title: ''
  type: Login
  url: https://www.mrisoftware.com/login/
- group: other
  title: ''
  type: Leadership
  url: https://www.mrisoftware.com/leadership/
- group: auth
  href: https://artifacts.apis.io/mri-software/security/mri-software-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/mri-software-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.mrisoftware.com/
- group: docs
  title: ''
  type: Documentation
  url: https://www.mrisoftware.com/mrifunctionalspecs/
- group: build
  title: ''
  type: GitHubOrg
  url: https://github.com/MRI-Software
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/mri-software-llc
- group: company
  title: ''
  type: Blog
  url: https://www.mrisoftware.com/blog/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.mrisoftware.com/products/onlocation/pricing/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.mrisoftware.com/
- group: other
  title: ''
  type: X
  url: https://x.com/mrisoftware
- group: commercial
  href: https://artifacts.apis.io/mri-software/plans/mri-software-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/mri-software-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/mri-software/rate-limits/mri-software-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/mri-software-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/mri-software/finops/mri-software-finops.yml
  title: ''
  type: FinOps
  url: finops/mri-software-finops.yml
- group: commercial
  href: https://artifacts.apis.io/mri-software/terms/mri-software-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/mri-software-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/mri-software/privacy/mri-software-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/mri-software-privacy-policy.yml
- group: commercial
  href: https://artifacts.apis.io/mri-software/data-license/mri-software-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/mri-software-data-license.yml
created: '2026-06-13'
description: MRI Software is a real estate technology platform serving over 45,000 clients across 170+ countries. It provides REST APIs and an open integration ecosystem for property management, investment management, lease accounting, facilities management, visitor and contractor management, and commercial real estate analytics. The MRI Information Exchange (MIX) hosts over 1,000 vetted APIs for data exchange between MRI's core platform and third-party or custom applications.
finops:
- has_sources: false
  method: generated
  name: MRI Software Finops
  primary_unit: ''
  service_category: ''
  slug: mri-software-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/mri-software.png
json_schemas:
- name: AssetRequest
  property_count: 12
  slug: mri-software-asset-request
- name: AssetResponse
  property_count: 14
  slug: mri-software-asset-response
- name: AssetgroupRequest
  property_count: 3
  slug: mri-software-assetgroup-request
- name: AssetgroupResponse
  property_count: 4
  slug: mri-software-assetgroup-response
- name: AssetmovementRequest
  property_count: 5
  slug: mri-software-assetmovement-request
- name: AssetmovementResponse
  property_count: 11
  slug: mri-software-assetmovement-response
- name: AssettypeRequest
  property_count: 3
  slug: mri-software-assettype-request
- name: AssettypeResponse
  property_count: 4
  slug: mri-software-assettype-response
- name: AuditResponse
  property_count: 10
  slug: mri-software-audit-response
- name: CertificationHolderRequest
  property_count: 5
  slug: mri-software-certification-holder-request
- name: CertificationHolderResponse
  property_count: 14
  slug: mri-software-certification-holder-response
- name: CertificationRequest
  property_count: 4
  slug: mri-software-certification-request
- name: CertificationResponse
  property_count: 18
  slug: mri-software-certification-response
- name: CertificationTypeRequest
  property_count: 1
  slug: mri-software-certification-type-request
- name: CertificationTypeResponse
  property_count: 4
  slug: mri-software-certification-type-response
- name: CommunityFieldResponse
  property_count: 6
  slug: mri-software-community-field-response
- name: CommunityMemberMovementResponse
  property_count: 31
  slug: mri-software-community-member-movement-response
- name: CommunityMemberRequest
  property_count: 7
  slug: mri-software-community-member-request
- name: CommunityMemberResponse
  property_count: 11
  slug: mri-software-community-member-response
- name: CommunityMemberUpdateRequest
  property_count: 6
  slug: mri-software-community-member-update-request
- name: CommunityRequest
  property_count: 4
  slug: mri-software-community-request
- name: CommunityResponse
  property_count: 7
  slug: mri-software-community-response
- name: CommunityTabResponse
  property_count: 3
  slug: mri-software-community-tab-response
- name: ContractorInsuranceRequest
  property_count: 7
  slug: mri-software-contractor-insurance-request
- name: ContractorInsuranceResponse
  property_count: 14
  slug: mri-software-contractor-insurance-response
- name: ContractorMemberRequest
  property_count: 14
  slug: mri-software-contractor-member-request
- name: ContractorMemberResponse
  property_count: 24
  slug: mri-software-contractor-member-response
- name: ContractorMembershipRequest
  property_count: 4
  slug: mri-software-contractor-membership-request
- name: ContractorMembershipResponse
  property_count: 9
  slug: mri-software-contractor-membership-response
- name: ContractorMovementRequest
  property_count: 23
  slug: mri-software-contractor-movement-request
- name: ContractorMovementResponse
  property_count: 48
  slug: mri-software-contractor-movement-response
- name: ContractorOrganisationRequest
  property_count: 13
  slug: mri-software-contractor-organisation-request
- name: ContractorRoleResponse
  property_count: 1
  slug: mri-software-contractor-role-response
- name: CustomQuestionnaireQuestionResponse
  property_count: 23
  slug: mri-software-custom-questionnaire-question-response
- name: CustomQuestionnaireResponse
  property_count: 10
  slug: mri-software-custom-questionnaire-response
- name: CustomQuestionnaireSubmissionAnswerResponse
  property_count: 8
  slug: mri-software-custom-questionnaire-submission-answer-response
- name: CustomQuestionnaireSubmissionResponse
  property_count: 10
  slug: mri-software-custom-questionnaire-submission-response
- name: CustomfieldElement
  property_count: 12
  slug: mri-software-customfield-element
- name: CustomfieldTab
  property_count: 7
  slug: mri-software-customfield-tab
- name: DepartmentRequest
  property_count: 1
  slug: mri-software-department-request
- name: DepartmentResponse
  property_count: 5
  slug: mri-software-department-response
- name: DocumentResponse
  property_count: 6
  slug: mri-software-document-response
- name: InductionHolderPostRequest
  property_count: 3
  slug: mri-software-induction-holder-post-request
- name: InductionHolderPutRequest
  property_count: 3
  slug: mri-software-induction-holder-put-request
- name: InductionHolderResponse
  property_count: 12
  slug: mri-software-induction-holder-response
- name: InductionRequest
  property_count: 9
  slug: mri-software-induction-request
- name: InductionResponse
  property_count: 15
  slug: mri-software-induction-response
- name: LocationRequest
  property_count: 7
  slug: mri-software-location-request
- name: LocationResponse
  property_count: 13
  slug: mri-software-location-response
- name: NotificationResponse
  property_count: 14
  slug: mri-software-notification-response
- name: SpCategoryRequest
  property_count: 1
  slug: mri-software-sp-category-request
- name: SpCategoryResponse
  property_count: 3
  slug: mri-software-sp-category-response
- name: SpGroupPutRequest
  property_count: 1
  slug: mri-software-sp-group-put-request
- name: SpGroupRequest
  property_count: 2
  slug: mri-software-sp-group-request
- name: SpGroupResponse
  property_count: 4
  slug: mri-software-sp-group-response
- name: SpInsuranceTypeResponse
  property_count: 4
  slug: mri-software-sp-insurance-type-response
- name: StaffMovementResponse
  property_count: 34
  slug: mri-software-staff-movement-response
- name: StaffRequest
  property_count: 15
  slug: mri-software-staff-request
- name: StaffResponse
  property_count: 25
  slug: mri-software-staff-response
- name: StaffRoleTypeResponse
  property_count: 5
  slug: mri-software-staff-role-type-response
- name: VisitorEventResponse
  property_count: 41
  slug: mri-software-visitor-event-response
- name: VisitorRegisterResponse
  property_count: 13
  slug: mri-software-visitor-register-response
- name: ZoneGroupRequest
  property_count: 2
  slug: mri-software-zone-group-request
- name: ZoneGroupResponse
  property_count: 6
  slug: mri-software-zone-group-response
- name: ZoneRequest
  property_count: 7
  slug: mri-software-zone-request
- name: ZoneResponse
  property_count: 14
  slug: mri-software-zone-response
jsonld:
- class_count: 89
  name: Mri Software Context
  property_count: 262
  slug: mri-software-context
layout: provider
modified: '2026-10-20'
name: MRI Software
nav: Providers
network: true
overview: 'MRI Software publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 48 APIs, including Asset groups API, Asset movements API, Asset types API, and 45 more. Tagged areas include Real Estate, Property Management, Investment Management, Lease Accounting, and Facilities Management.


  The MRI Software catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  MRI Software''s developer surface includes changelog, authentication, support, documentation, engineering blog, pricing, and 36 more developer resources.'
plans:
- name: MRI Software Plans Pricing
  plan_count: 5
  slug: mri-software-plans-pricing
random_paper: 8
rate_limits:
- limit_count: 1
  name: MRI Software Rate Limits
  slug: mri-software-rate-limits
rules:
- authorship: generated
  effective_rule_count: 56
  extends:
  - spectral:oas
  name: MRI Software API Rules
  rule_count: 15
  severity_counts:
    error: 12
    hint: 0
    info: 1
    warn: 2
  slug: mri-software-rules
scopes:
- name: MRI Software Scopes
  scope_count: 2
  slug: mri-software-scopes
  summary_line: 2 scopes
score:
  band: strong
  composite: 61.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.09
      facet: regulatory
      mean: 15.1
      score: 35.7
      weight: 0.15
    - against: peer mean
      contribution: 2.62
      facet: upsert
      mean: 7.06
      score: 33.3
      weight: 0.1
    base: 55.85
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 61.57
  coverage:
    artifact_dirs: 37
    catalog_earned: 68.8
    catalog_earned_first_party: 8.0
    catalog_gap: 46.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 53.2
    contract_governance: 22.0
    contract_quality: 70.9
    developer_ergonomics: 48.3
    discoverability: 71.4
    operational_transparency: 61.9
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  previous_composite: 61.6
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 46
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 35.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 33.3
screenshot: https://apis.io/screenshots/mri-software/mri-software-2026-06-20T185841.png
security:
- kind: authentication
  name: MRI Software Authentication
  slug: mri-software-authentication
  summary_line: 3 schemes
- kind: domain-security
  name: MRI Software Domain Security
  slug: mri-software-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 2
skills:
- name: pre-register-visitor
  slug: mri-software-pre-register-visitor
  url: https://artifacts.apis.io/mri-software/skills/mri-software-pre-register-visitor.md
- name: sync-employees
  slug: mri-software-sync-employees
  url: https://artifacts.apis.io/mri-software/skills/mri-software-sync-employees.md
slug: mri-software
tags:
- Real Estate
- Property Management
- Investment Management
- Lease Accounting
- Facilities Management
- Commercial Real Estate
- Visitor Management
- PropTech
website: https://www.mrisoftware.com/
---
