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
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: mostly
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
  score: 29.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 25
  human_in_the_loop: 0
  name: Epignosis (TalentLMS, eFront, TalentCards) Agentic Access
  operation_count: 58
  slug: epignosis-talentlms-efront-talentcards-agentic-access
  summary_line: 58 operations · 25 acting
api_count: 1
apis:
- description: JSON REST API for TalentLMS, scoped to a per-tenant subdomain (https://{domain}.talentlms.com/api/v1/). Manages users, courses, categories, groups, branches, enrollments, units, tests, surveys, ILT se
  name: TalentLMS API
  slug: talentlms-api
- baseURL: https://samples.talentlms.com/api/v1/
  baseurl_source: declared
  description: The Account API from Epignosis (TalentLMS, eFront, TalentCards) — 1 operation(s) for account.
  name: Epignosis (TalentLMS, eFront, TalentCards) Account API
  phrasing_intents:
  - id: postAccountStatus
    intent: Check whether a user account exists
    question: How do I verify a user login exists before sending them a password reset?
  phrasing_ops: 1
  slug: epignosis-talentlms-efront-talentcards-account-api
- baseURL: https://samples.talentlms.com/api/v1/
  baseurl_source: declared
  description: The Autologin API from Epignosis (TalentLMS, eFront, TalentCards) — 1 operation(s) for autologin.
  name: Epignosis (TalentLMS, eFront, TalentCards) Autologin API
  phrasing_intents:
  - id: getAutologinByLoginName
    intent: Get a user's auto-login URL
    question: How do I get a direct login link for a user?
  phrasing_ops: 1
  slug: epignosis-talentlms-efront-talentcards-autologin-api
- baseURL: https://samples.talentlms.com/api/v1/
  baseurl_source: declared
  description: The Branch API from Epignosis (TalentLMS, eFront, TalentCards) — 5 operation(s) for branch.
  name: Epignosis (TalentLMS, eFront, TalentCards) Branch API
  phrasing_intents:
  - id: getBranchById
    intent: Get a branch by ID
    question: What details are stored for a single branch?
  - id: getBranches
    intent: List branches
    question: Which branches exist in the system?
  - id: postBranch
    intent: Create a branch
    question: How do I create a new branch?
  - id: postBranchAddUser
    intent: Add a user to a branch (POST)
    question: How do I add a user to a branch with the POST endpoint?
  - id: putBranchByIdAddUser
    intent: Add a user to a branch (PUT)
    question: How do I add a user to a branch with the PUT endpoint?
  phrasing_ops: 5
  slug: epignosis-talentlms-efront-talentcards-branch-api
- baseURL: https://samples.talentlms.com/api/v1/
  baseurl_source: declared
  description: The Catalog API from Epignosis (TalentLMS, eFront, TalentCards) — 1 operation(s) for catalog.
  name: Epignosis (TalentLMS, eFront, TalentCards) Catalog API
  phrasing_intents:
  - id: getUserByIdCatalog
    intent: Get a user's course catalog
    question: Which courses are available to a particular learner?
  phrasing_ops: 1
  slug: epignosis-talentlms-efront-talentcards-catalog-api
- baseURL: https://samples.talentlms.com/api/v1/
  baseurl_source: declared
  description: The Category API from Epignosis (TalentLMS, eFront, TalentCards) — 2 operation(s) for category.
  name: Epignosis (TalentLMS, eFront, TalentCards) Category API
  phrasing_intents:
  - id: getCategoryById
    intent: Get one course category
    question: What are the details of a single course category?
  - id: getCategories
    intent: List course categories as a tree
    question: How are the course categories structured in a tree?
  phrasing_ops: 2
  slug: epignosis-talentlms-efront-talentcards-category-api
- baseURL: https://samples.talentlms.com/api/v1/
  baseurl_source: declared
  description: The Content API from Epignosis (TalentLMS, eFront, TalentCards) — 1 operation(s) for content.
  name: Epignosis (TalentLMS, eFront, TalentCards) Content API
  phrasing_intents:
  - id: getContentById
    intent: Get a content item by ID
    question: Can I fetch a single course or lesson by its ID?
  phrasing_ops: 1
  slug: epignosis-talentlms-efront-talentcards-content-api
- baseURL: https://samples.talentlms.com/api/v1/
  baseurl_source: declared
  description: The Course API from Epignosis (TalentLMS, eFront, TalentCards) — 11 operation(s) for course.
  name: Epignosis (TalentLMS, eFront, TalentCards) Course API
  phrasing_intents:
  - id: getCourseById
    intent: Get a course by ID
    question: What details are stored for one course?
  - id: getCourseByCourseIdUserProgressByUserId
    intent: Get a user's progress in a course
    question: How far has a particular user progressed in a course?
  - id: getCourseUserStatusByCourseId},{UserId
    intent: Get a user's status in a course
    question: Has a user completed a course or is it still in progress?
  - id: postCourseUserStatusByCourseId},{UserId
    intent: Update a user's status in a course
    question: Can I mark a user as passed or failed in a course?
  - id: getCourseUserTestAttemptsByCourseId},{UserId
    intent: List a user's test attempts in a course
    question: What test attempts has a user made in a course?
  - id: getCourses
    intent: List all courses
    question: What courses are available?
  - id: getCourseByIdContent
    intent: Get the content IDs of a course
    question: Which content items belong to a course?
  - id: postCourse
    intent: Create a course
    question: How do I create a new course?
  phrasing_ops: 12
  slug: epignosis-talentlms-efront-talentcards-course-api
- baseURL: https://samples.talentlms.com/api/v1/
  baseurl_source: declared
  description: The Curriculum API from Epignosis (TalentLMS, eFront, TalentCards) — 3 operation(s) for curriculum.
  name: Epignosis (TalentLMS, eFront, TalentCards) Curriculum API
  phrasing_intents:
  - id: getCurriculums
    intent: List available curriculums
    question: What curriculums are available to assign?
  - id: putCurriculumByIdAddUser
    intent: Add a user to a curriculum
    question: How do I assign a student to a curriculum?
  - id: putCurriculumByIdRemoveUser
    intent: Remove a user from a curriculum
    question: How do I unassign a student from a curriculum?
  phrasing_ops: 3
  slug: epignosis-talentlms-efront-talentcards-curriculum-api
- baseURL: https://samples.talentlms.com/api/v1/
  baseurl_source: declared
  description: The Extended Field API from Epignosis (TalentLMS, eFront, TalentCards) — 1 operation(s) for extended field.
  name: Epignosis (TalentLMS, eFront, TalentCards) Extended Field API
  phrasing_intents:
  - id: getExtendedFieldsUsers
    intent: List user extended fields
    question: What extra user fields can I read in eFront?
  phrasing_ops: 1
  slug: epignosis-talentlms-efront-talentcards-extended-field-api
- baseURL: https://samples.talentlms.com/api/v1/
  baseurl_source: declared
  description: The Group API from Epignosis (TalentLMS, eFront, TalentCards) — 6 operation(s) for group.
  name: Epignosis (TalentLMS, eFront, TalentCards) Group API
  phrasing_intents:
  - id: getGroupById
    intent: Get a group by ID
    question: What details are stored for one group in efront?
  - id: getGroups
    intent: List all groups
    question: Which groups exist in my efront instance?
  - id: postGroupAddUser
    intent: Add a user to a group (POST)
    question: How do I add a user to a group with a POST request?
  - id: putGroupByIdAddUser
    intent: Add a user to a group via PUT
    question: How do I enroll a user in a group by PUTting their id to the group's AddUser URL?
  - id: putGroupByIdRemoveUser
    intent: Remove a user from a group (PUT)
    question: How do I remove a user from a group with a PUT request?
  - id: putJobByIdRemoveUser
    intent: Remove a user from a job
    question: How do I take a user off a job?
  phrasing_ops: 6
  slug: epignosis-talentlms-efront-talentcards-group-api
- baseURL: https://samples.talentlms.com/api/v1/
  baseurl_source: declared
  description: The Job API from Epignosis (TalentLMS, eFront, TalentCards) — 6 operation(s) for job.
  name: Epignosis (TalentLMS, eFront, TalentCards) Job API
  phrasing_intents:
  - id: getJobById
    intent: Get a job by ID
    question: How do I look up one job by its ID?
  - id: putJobById
    intent: Edit a job
    question: How do I rename or re-describe an existing job?
  - id: getJobs
    intent: List all jobs
    question: What jobs are currently listed?
  - id: getUserByIdJobs
    intent: List a user's jobs
    question: Which jobs is a particular user assigned to?
  - id: postJobAddUser
    intent: Add a user to a job (legacy)
    question: How do I assign a user to a job using the older AddUser endpoint?
  - id: postJob
    intent: Create a job
    question: How do I create a new job?
  - id: putJobByIdAddUser
    intent: Add a user to a job
    question: How do I add a user to a job by job ID?
  phrasing_ops: 7
  slug: epignosis-talentlms-efront-talentcards-job-api
- baseURL: https://samples.talentlms.com/api/v1/
  baseurl_source: declared
  description: The Plugin API from Epignosis (TalentLMS, eFront, TalentCards) — 2 operation(s) for plugin.
  name: Epignosis (TalentLMS, eFront, TalentCards) Plugin API
  phrasing_intents:
  - id: getPlugins
    intent: List available plugins
    question: Which plugins are available in eFront?
  - id: getPluginByPluginName
    intent: Get a plugin by name
    question: What information does a specific plugin report?
  - id: postPluginByPluginName
    intent: Call a plugin's callback method
    question: Can I trigger a callback method on a plugin?
  phrasing_ops: 3
  slug: epignosis-talentlms-efront-talentcards-plugin-api
- baseURL: https://samples.talentlms.com/api/v1/
  baseurl_source: declared
  description: The System API from Epignosis (TalentLMS, eFront, TalentCards) — 1 operation(s) for system.
  name: Epignosis (TalentLMS, eFront, TalentCards) System API
  phrasing_intents:
  - id: getSystemInfo
    intent: Get system information
    question: What version and build is the efront system running?
  phrasing_ops: 1
  slug: epignosis-talentlms-efront-talentcards-system-api
- baseURL: https://samples.talentlms.com/api/v1/
  baseurl_source: declared
  description: The Training Session API from Epignosis (TalentLMS, eFront, TalentCards) — 4 operation(s) for training session.
  name: Epignosis (TalentLMS, eFront, TalentCards) Training Session API
  phrasing_intents:
  - id: getTrainingSessions
    intent: List training sessions
    question: What training sessions are scheduled?
  - id: getTrainingSessionById
    intent: Get a training session
    question: How do I look up one training session by id?
  - id: getCourseByIdTrainingSessions
    intent: List a course's training sessions
    question: Which training sessions belong to a course?
  - id: getTrainingSessionByIdUsers
    intent: List users in a training session
    question: Who is enrolled in a training session?
  phrasing_ops: 4
  slug: epignosis-talentlms-efront-talentcards-training-session-api
- baseURL: https://samples.talentlms.com/api/v1/
  baseurl_source: declared
  description: The User API from Epignosis (TalentLMS, eFront, TalentCards) — 10 operation(s) for user.
  name: Epignosis (TalentLMS, eFront, TalentCards) User API
  phrasing_intents:
  - id: getUsers
    intent: List all users
    question: Who are all the users in the system?
  - id: getLogoutByLoginName
    intent: Log out a user by login
    question: How do I log out a user by their login name?
  - id: getCourseUserStatusByCourseId},{UserId
    intent: Get a user's status in a course
    question: What is a particular user's status in a course?
  - id: postCourseUserStatusByCourseId},{UserId
    intent: Set a user's score or status in a course
    question: How do I record a learner's score in a course?
  - id: getUserById
    intent: Get a user
    question: What are the details of one user?
  - id: putUserById
    intent: Update a user's profile
    question: How do I change a user's email or password?
  - id: getUsersByEMailAddress
    intent: Find users by email
    question: Which users have a given email address?
  - id: postCourseUserStatus
    intent: Record a user's score or status in a course
    question: How do I record a student's final score in a course?
  phrasing_ops: 12
  slug: epignosis-talentlms-efront-talentcards-user-api
- baseURL: https://samples.talentlms.com/api/v1/
  baseurl_source: declared
  description: The User Type API from Epignosis (TalentLMS, eFront, TalentCards) — 2 operation(s) for user type.
  name: Epignosis (TalentLMS, eFront, TalentCards) User Type API
  phrasing_intents:
  - id: getUserTypes
    intent: List user types
    question: What user types are available for roles and permissions?
  - id: getUserTypeById
    intent: Get a user type
    question: What are the details of a specific user type?
  phrasing_ops: 2
  slug: epignosis-talentlms-efront-talentcards-user-type-api
artifact_total: 45
collections:
- collection_type: open
  name: Efront Account API
  slug: open-epignosis-talentlms-efront-talentcards-account-api
- collection_type: open
  name: Efront Account Autologin API
  slug: open-epignosis-talentlms-efront-talentcards-autologin-api
- collection_type: open
  name: Efront Account Branch API
  slug: open-epignosis-talentlms-efront-talentcards-branch-api
- collection_type: open
  name: Efront Account Catalog API
  slug: open-epignosis-talentlms-efront-talentcards-catalog-api
- collection_type: open
  name: Efront Account Category API
  slug: open-epignosis-talentlms-efront-talentcards-category-api
- collection_type: open
  name: Efront Account Content API
  slug: open-epignosis-talentlms-efront-talentcards-content-api
- collection_type: open
  name: Efront Account Course API
  slug: open-epignosis-talentlms-efront-talentcards-course-api
- collection_type: open
  name: Efront Account Curriculum API
  slug: open-epignosis-talentlms-efront-talentcards-curriculum-api
- collection_type: open
  name: Efront Account Extended Field API
  slug: open-epignosis-talentlms-efront-talentcards-extended-field-api
- collection_type: open
  name: Efront Account Group API
  slug: open-epignosis-talentlms-efront-talentcards-group-api
- collection_type: open
  name: Efront Account Job API
  slug: open-epignosis-talentlms-efront-talentcards-job-api
- collection_type: open
  name: Efront Account Plugin API
  slug: open-epignosis-talentlms-efront-talentcards-plugin-api
- collection_type: open
  name: Efront Account System API
  slug: open-epignosis-talentlms-efront-talentcards-system-api
- collection_type: open
  name: Efront Account Training Session API
  slug: open-epignosis-talentlms-efront-talentcards-training-session-api
- collection_type: open
  name: Efront Account User API
  slug: open-epignosis-talentlms-efront-talentcards-user-api
- collection_type: open
  name: Efront Account User Type API
  slug: open-epignosis-talentlms-efront-talentcards-user-type-api
common:
- group: commercial
  href: https://artifacts.apis.io/epignosis-talentlms-efront-talentcards/plans/epignosis-talentlms-efront-talentcards-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/epignosis-talentlms-efront-talentcards-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/epignosis-talentlms-efront-talentcards/rate-limits/epignosis-talentlms-efront-talentcards-talentlms-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/epignosis-talentlms-efront-talentcards-talentlms-rate-limits.yml
- group: company
  title: ''
  type: Blog
  url: https://www.epignosishq.com/category/news/
- group: company
  title: ''
  type: BlogRSS
  url: https://www.epignosishq.com/category/news/feed/
- group: other
  href: https://artifacts.apis.io/epignosis-talentlms-efront-talentcards/capabilities/epignosis-talentlms-efront-talentcards-capability-edges.yml
  title: Epignosis (TalentLMS, eFront, TalentCards) Business Capability Map
  type: CapabilityMap
  url: capabilities/epignosis-talentlms-efront-talentcards-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/epignosis-talentlms-efront-talentcards/overlays/epignosis-talentlms-efront-talentcards-efront-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/epignosis-talentlms-efront-talentcards-efront-overlay.yaml
- group: company
  title: ''
  type: Website
  url: https://www.epignosishq.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://www.talentlms.com/features/api-connectors
- group: docs
  title: ''
  type: Documentation
  url: https://market.talentlms.com/pages/docs/TalentLMS-API-Documentation.pdf
- group: docs
  title: ''
  type: APIReference
  url: https://app.swaggerhub.com/apis/Epignosis/Efront-API/1.0.0
- group: operate
  title: ''
  type: Support
  url: https://help.talentlms.com/
- group: company
  title: ''
  type: Blog
  url: https://www.talentlms.com/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://www.talentlms.com/pricing
- group: start
  title: ''
  type: SignUp
  url: https://www.talentlms.com/create
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.talentlms.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.talentlms.com/privacy
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/epignosis
- group: operate
  title: ''
  type: StatusPage
  url: https://status.talentlms.com
- group: auth
  title: ''
  type: Compliance
  url: https://www.talentlms.com/security
- group: auth
  title: ''
  type: TrustCenter
  url: https://www.talentlms.com/security
- group: auth
  title: ''
  type: Security
  url: https://www.talentlms.com/vulnerabilitypolicy
- group: build
  href: https://artifacts.apis.io/epignosis-talentlms-efront-talentcards/packages/epignosis-talentlms-efront-talentcards-packages.yml
  title: ''
  type: Packages
  url: packages/epignosis-talentlms-efront-talentcards-packages.yml
- group: build
  href: https://artifacts.apis.io/epignosis-talentlms-efront-talentcards/packages/epignosis-talentlms-efront-talentcards-packages.yml
  title: ''
  type: SDKs
  url: packages/epignosis-talentlms-efront-talentcards-packages.yml
- group: auth
  href: https://artifacts.apis.io/epignosis-talentlms-efront-talentcards/authentication/epignosis-talentlms-efront-talentcards-authentication.yml
  title: ''
  type: Authentication
  url: authentication/epignosis-talentlms-efront-talentcards-authentication.yml
- group: design
  href: https://artifacts.apis.io/epignosis-talentlms-efront-talentcards/conventions/epignosis-talentlms-efront-talentcards-conventions.yml
  title: ''
  type: Conventions
  url: conventions/epignosis-talentlms-efront-talentcards-conventions.yml
- group: design
  href: https://artifacts.apis.io/epignosis-talentlms-efront-talentcards/conformance/epignosis-talentlms-efront-talentcards-conformance.yml
  title: ''
  type: Conformance
  url: conformance/epignosis-talentlms-efront-talentcards-conformance.yml
- group: design
  href: https://artifacts.apis.io/epignosis-talentlms-efront-talentcards/lifecycle/epignosis-talentlms-efront-talentcards-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/epignosis-talentlms-efront-talentcards-lifecycle.yml
- group: auth
  href: https://artifacts.apis.io/epignosis-talentlms-efront-talentcards/security/epignosis-talentlms-efront-talentcards-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/epignosis-talentlms-efront-talentcards-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/epignosis-talentlms-efront-talentcards/security/epignosis-talentlms-efront-talentcards-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/epignosis-talentlms-efront-talentcards-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/epignosis-talentlms-efront-talentcards/mcp/epignosis-talentlms-efront-talentcards-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/epignosis-talentlms-efront-talentcards-mcp.yml
- group: agent
  href: https://artifacts.apis.io/epignosis-talentlms-efront-talentcards/llms/epignosis-talentlms-efront-talentcards-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/epignosis-talentlms-efront-talentcards-llms.txt
- group: agent
  href: https://artifacts.apis.io/epignosis-talentlms-efront-talentcards/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/epignosis-talentlms-efront-talentcards/agentic-access/epignosis-talentlms-efront-talentcards-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/epignosis-talentlms-efront-talentcards-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/epignosis-talentlms-efront-talentcards/terms/epignosis-talentlms-efront-talentcards-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/epignosis-talentlms-efront-talentcards-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/epignosis-talentlms-efront-talentcards/privacy/epignosis-talentlms-efront-talentcards-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/epignosis-talentlms-efront-talentcards-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/epignosis-talentlms-efront-talentcards/compliance/epignosis-talentlms-efront-talentcards-compliance.yml
  title: ''
  type: Attestations
  url: compliance/epignosis-talentlms-efront-talentcards-compliance.yml
- group: other
  href: https://artifacts.apis.io/epignosis-talentlms-efront-talentcards/eligibility/epignosis-talentlms-efront-talentcards-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/epignosis-talentlms-efront-talentcards-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/epignosis-talentlms-efront-talentcards/ai-preferences/epignosis-talentlms-efront-talentcards-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/epignosis-talentlms-efront-talentcards-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/epignosis-talentlms-efront-talentcards/data-license/epignosis-talentlms-efront-talentcards-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/epignosis-talentlms-efront-talentcards-data-license.yml
created: '2026-07-17'
description: 'Epignosis is a learning-technology company serving more than 70,000 organizations worldwide with a family of cloud training products: TalentLMS (an all-in-one LMS for growing businesses), eFront (a flexible enterprise LMS), TalentCards (mobile-first microlearning for deskless workers) and TalentHR. Each product exposes a REST API for managing users, courses, groups, branches, enrollments, and reporting. The TalentLMS API is a JSON REST API scoped to a per-tenant subdomain with API-key HTTP Basic auth and per-plan hourly rate limits; eFront publishes an OpenAPI 3.0 definition on SwaggerHub; TalentCards ships a PHP API wrapper. Epignosis holds ISO/IEC 27001:2022, ISO 9001:2015, CSA STAR Level 1 and is GDPR compliant.'
finops:
- has_sources: true
  method: derived
  name: Epignosis (TalentLMS, eFront, TalentCards) Finops
  primary_unit: portal
  service_category: ''
  slug: epignosis-talentlms-efront-talentcards-finops
  template: false
image: https://www.epignosishq.com/favicon.ico
layout: provider
modified: '2026-10-06'
name: Epignosis (TalentLMS, eFront, TalentCards)
nav: Providers
network: true
overview: 'Epignosis (TalentLMS, eFront, TalentCards) publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 17 APIs, including Account API, Autologin API, Branch API, and 14 more. Tagged areas include Company, Education, LMS, Training, and E-Learning.


  The Epignosis (TalentLMS, eFront, TalentCards) catalog on APIs.io includes 1 Spectral governance ruleset.


  Epignosis (TalentLMS, eFront, TalentCards)''s developer surface includes engineering blog, documentation, API reference, support, pricing, signup flow, authentication, and 32 more developer resources.'
plans:
- name: Epignosis (TalentLMS, eFront, TalentCards) Plans Pricing
  plan_count: 5
  slug: epignosis-talentlms-efront-talentcards-plans-pricing
- name: Epignosis (TalentLMS, eFront, TalentCards) Price Estimates
  plan_count: 0
  slug: epignosis-talentlms-efront-talentcards-price-estimates
random_paper: 39
rate_limits:
- limit_count: 0
  name: Epignosis (TalentLMS, eFront, TalentCards) Talentlms Rate Limits
  slug: epignosis-talentlms-efront-talentcards-talentlms-rate-limits
rules:
- authorship: generated
  effective_rule_count: 97
  extends:
  - spectral:oas
  name: Epignosis (TalentLMS, eFront, TalentCards) API Rules
  rule_count: 56
  severity_counts:
    error: 44
    hint: 0
    info: 4
    warn: 8
  slug: epignosis-talentlms-efront-talentcards-rules
score:
  band: strong
  composite: 58.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.91
      facet: regulatory
      mean: 18.4
      score: 37.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 55.87
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 58.08
  coverage:
    artifact_dirs: 38
    catalog_earned: 56.5
    catalog_earned_first_party: 12.0
    catalog_gap: 58.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 100.0
    contract_governance: 31.8
    contract_quality: 54.8
    developer_ergonomics: 36.6
    discoverability: 73.2
    operational_transparency: 28.6
  previous_composite: 58.1
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 16
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 37.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/epignosis-talentlms-efront-talentcards/epignosis-talentlms-efront-talentcards-2026-07-25T213519.png
security:
- kind: authentication
  name: Epignosis (TalentLMS, eFront, TalentCards) Authentication
  slug: epignosis-talentlms-efront-talentcards-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Epignosis (TalentLMS, eFront, TalentCards) Domain Security
  slug: epignosis-talentlms-efront-talentcards-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Epignosis (TalentLMS, eFront, TalentCards) Vulnerability Disclosure
  slug: epignosis-talentlms-efront-talentcards-vulnerability-disclosure
  summary_line: disclosure policy published
- kind: trust-center
  name: Epignosis (TalentLMS, eFront, TalentCards) Trust Center
  slug: epignosis-talentlms-efront-talentcards-trust-center
  summary_line: ISO/IEC 27001:2022, ISO 9001:2015, GDPR, CSA STAR Level 1, EU Cloud Code of Conduct
skill_count: 2
skills:
- name: Enroll a user in a course and track progress
  slug: epignosis-talentlms-efront-talentcards-enroll-user-in-course
  url: https://artifacts.apis.io/epignosis-talentlms-efront-talentcards/skills/epignosis-talentlms-efront-talentcards-enroll-user-in-course.md
- name: Onboard a user to eFront
  slug: epignosis-talentlms-efront-talentcards-onboard-user
  url: https://artifacts.apis.io/epignosis-talentlms-efront-talentcards/skills/epignosis-talentlms-efront-talentcards-onboard-user.md
slug: epignosis-talentlms-efront-talentcards
tags:
- Company
- Education
- LMS
- Training
- E-Learning
- Microlearning
- Corporate Training
- Software-as-a-Service
website: https://www.epignosishq.com/
---
