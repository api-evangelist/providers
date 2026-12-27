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
    dry_run_mode: true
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
    pagination_ratio: na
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
  score: 27.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 38
  human_in_the_loop: 0
  name: Accredible Agentic Access
  operation_count: 64
  slug: accredible-agentic-access
  summary_line: 64 operations · 38 acting
api_count: 2
apis:
- baseURL: https://api.accredible.com/v1
  baseurl_source: declared
  description: Issuer-level and per-credential engagement analytics.
  name: Accredible Analytics API
  phrasing_intents:
  - id: IndexAnalytics
    intent: List credential analytics events
    question: How do I see analytics events for a group's credentials?
  phrasing_ops: 1
  slug: accredible-analytics-api
- baseURL: https://api.accredible.com/v1
  baseurl_source: declared
  description: Issue, retrieve, update, delete, search, and verify digital credentials.
  name: Accredible Credentials API
  phrasing_intents:
  - id: CreateANewCredential
    intent: Issue a single credential to a recipient
    question: How do I issue a certificate to a participant in a course?
  - id: BulkCreateCredentials(v1)
    intent: Issue many credentials in one request (v1)
    question: Can I issue a batch of certificates to a class in one API call?
  - id: BulkCreateCredentials(v2)
    intent: Issue many credentials in one request (v2)
    question: Can the v2 bulk create return partial successes with errors for each credential?
  - id: ViewACredential
    intent: View a single credential
    question: How do I look up one issued credential by its ID?
  - id: UpdateACredential
    intent: Update a credential's details
    question: Can I change the recipient's email on an existing credential?
  - id: DeleteACredential
    intent: Delete a credential
    question: How do I delete a credential that was issued by mistake?
  - id: ViewManyCredentials
    intent: List credentials (deprecated v1)
    question: Is there a deprecated v1 endpoint that lists credentials by recipient email?
  - id: SearchForCredentials(v1)
    intent: Search credentials (deprecated v1)
    question: Is there a deprecated v1 search that finds credentials by name?
  phrasing_ops: 15
  slug: accredible-credentials-api
- baseURL: https://api.accredible.com/v1
  baseurl_source: declared
  description: Independent sub-organizations within an issuer account.
  name: Accredible Departments API
  phrasing_intents:
  - id: CreateANewDepartment
    intent: Create a department
    question: How do I add a new department to my account?
  - id: ViewADepartment
    intent: View a department
    question: What details are stored for a department?
  - id: UpdateADepartment
    intent: Update a department
    question: How do I change a department's logo or URL?
  - id: DeleteADepartment
    intent: Delete a department
    question: How do I remove a department from my account?
  - id: SearchForDepartments
    intent: Search departments
    question: Which departments match a given meta data value?
  phrasing_ops: 5
  slug: accredible-departments-api
- baseURL: https://api.accredible.com/v1
  baseurl_source: declared
  description: Reusable visual specifications for rendering badges and certificates.
  name: Accredible Designs API
  phrasing_intents:
  - id: CreateADesign
    intent: Create a certificate or badge design
    question: How do I upload a new certificate or badge design?
  - id: ViewAllDesignsDEPRECATED
    intent: List credential designs (deprecated)
    question: Is there a deprecated endpoint for listing all certificate and badge designs?
  - id: ViewADesign
    intent: View a credential design
    question: What are the details of a particular certificate or badge design?
  - id: UpdateADesign
    intent: Update a credential design
    question: How do I change the content of an existing certificate or badge design?
  - id: DeleteADesign
    intent: Delete a credential design
    question: How do I remove a certificate or badge design I no longer use?
  - id: CopyADesign
    intent: Copy a credential design
    question: How do I duplicate an existing certificate or badge design?
  - id: SearchForDesigns
    intent: Search credential designs
    question: Can I search designs by kind or metadata?
  - id: PreviewADesign
    intent: Preview a credential design
    question: How do I see how a certificate or badge will look with a recipient's name?
  phrasing_ops: 10
  slug: accredible-designs-api
- baseURL: https://api.accredible.com/v1
  baseurl_source: declared
  description: Supplemental work samples attached to a credential.
  name: Accredible Evidence Items API
  phrasing_intents:
  - id: CreateANewEvidenceItem
    intent: Add an evidence item to a credential
    question: How do I attach proof of completion to a learner's credential?
  - id: ViewAnEvidenceItem
    intent: View an evidence item on a credential
    question: What proof is attached to a learner's credential?
  - id: UpdateAnEvidenceItem
    intent: Update an evidence item on a credential
    question: How do I change the details of an evidence item on a credential?
  - id: DeleteAnEvidenceItem
    intent: Delete an evidence item from a credential
    question: How do I remove proof from a learner's credential?
  phrasing_ops: 4
  slug: accredible-evidence-items-api
- baseURL: https://api.accredible.com/v1
  baseurl_source: declared
  description: Course or achievement containers that credentials are issued against.
  name: Accredible Groups API
  phrasing_intents:
  - id: CreateAGroup
    intent: Create a credential group
    question: How do I create a group for a course or certification?
  - id: ViewAGroup
    intent: View a credential group
    question: What are the details of a credential group?
  - id: UpdateAGroup
    intent: Update a credential group
    question: How do I change the description of an existing credential group?
  - id: DeleteAGroup
    intent: Delete a credential group
    question: How do I delete a credential group?
  - id: CloneAGroup
    intent: Clone a credential group
    question: Can I duplicate an existing credential group?
  - id: ViewAllGroups
    intent: List credential groups (deprecated)
    question: Is the old list-all groups endpoint still supported?
  - id: SearchForGroups
    intent: Search credential groups
    question: How do I find credential groups by course name?
  - id: ViewAllSkillCategories
    intent: List skill categories
    question: What skill categories exist for credential groups?
  phrasing_ops: 8
  slug: accredible-groups-api
- baseURL: https://api.accredible.com/v1
  baseurl_source: declared
  description: Peer, teacher, or manager endorsements attached to a credential.
  name: Accredible References API
  phrasing_intents:
  - id: CreateANewReference
    intent: Add a reference to a credential
    question: How do I add a reference to a learner's credential?
  - id: ViewAReference
    intent: View a reference on a credential
    question: Who wrote a reference on a learner's credential?
  - id: UpdateAReference
    intent: Update a reference on a credential
    question: How do I correct a reference on a credential?
  - id: DeleteAReference
    intent: Delete a reference from a credential
    question: How do I remove a reference from a credential?
  phrasing_ops: 4
  slug: accredible-references-api
- baseURL: https://api.accredible.com/v1
  baseurl_source: declared
  description: Recipient single sign-on link generation.
  name: Accredible SSO API
  phrasing_intents:
  - id: GenerateSSOLink
    intent: Generate a single sign-on link for a credential
    question: How do I give a recipient a link to view their credential?
  phrasing_ops: 1
  slug: accredible-sso-api
- baseURL: https://api.accredible.com/v1
  baseurl_source: declared
  description: Administrators and roles within the issuer account.
  name: Accredible Team Members API
  phrasing_intents:
  - id: CreateATeamMember
    intent: Add a team member with department permissions
    question: How do I add a new person to my Accredible account with access to certain departments?
  - id: ViewATeamMember
    intent: View a team member's permissions
    question: Which departments is a given team member allowed to access?
  - id: UpdateATeamMember
    intent: Update a team member's permissions
    question: How do I change which departments a team member has access to?
  - id: DeleteATeamMember
    intent: Remove a team member from departments
    question: How do I remove someone from my Accredible account?
  phrasing_ops: 4
  slug: accredible-team-members-api
- baseURL: https://api.accredible.com/v1
  baseurl_source: declared
  description: 'Attributes provide a way to add information to certificates/emails. A full guide on Attributes can be found here: https://help.accredible.com/a-quick-guide-to-attributes'
  name: Accredible Attributes API
  phrasing_intents:
  - id: CreateANewCustomAttributeKey
    intent: Create a custom attribute key
    question: How do I add a custom field like department or date to credentials?
  - id: SearchForAttributeKeys
    intent: Search custom attribute keys
    question: Which custom attribute keys exist for a given department?
  phrasing_ops: 2
  slug: accredible-attributes-api
- baseURL: https://api.accredible.com/v1
  baseurl_source: declared
  description: A Collection is a curated set of groups. To create one, you'll need to provide a collection name, a description, and indicate whether it should be public or private. Once created, you can assign group
  name: Accredible Collections API
  phrasing_intents:
  - id: CreateACollection
    intent: Create a credential collection
    question: How do I group several credentials into one collection?
  - id: UpdateACollection
    intent: Update a credential collection
    question: Can I change the name or description of an existing collection?
  - id: DeleteACollection
    intent: Delete a credential collection
    question: How do I remove a credential collection?
  - id: SearchForCollections
    intent: Search credential collections
    question: Which credential collections exist in my account?
  phrasing_ops: 4
  slug: accredible-collections-api
- baseURL: https://api.accredible.com/v1
  baseurl_source: declared
  description: The following endpoints require the `data_exports` feature to be switched on, which is based on your pricing plan.
  name: Accredible Data Exports API
  phrasing_intents:
  - id: ViewAllDataExports
    intent: List data exports
    question: Which data exports have been run for my departments?
  - id: CreateNewDataExport
    intent: Export department data
    question: How do I export all credentials from a department?
  - id: ViewADataExport
    intent: View a data export
    question: Has my data export finished and where is the file?
  phrasing_ops: 3
  slug: accredible-data-exports-api
- baseURL: https://api.accredible.com/v1
  baseurl_source: declared
  description: The Issuers API from Accredible — 1 operation(s) for issuers.
  name: Accredible Issuers API
  phrasing_intents:
  - id: ViewAnIssuer
    intent: Get the issuing organization's details
    question: What details are stored for my issuing organization?
  phrasing_ops: 1
  slug: accredible-issuers-api
- baseURL: https://api.accredible.com/v1
  baseurl_source: declared
  description: A Skills Framework is a structured taxonomy of skills. Accredible maintains external frameworks such as O*NET, ESCO and NACE, and your organization can upload its own custom frameworks. Tagging a Grou
  name: Accredible Skills Frameworks API
  phrasing_intents:
  - id: ViewAllSkillFrameworks
    intent: List skill frameworks enabled for a department
    question: Which skill frameworks can I attach to groups in my department?
  - id: SearchSkillsInAFrameworkVersion
    intent: Search skills in a skill framework version
    question: How do I find the skill id for a framework skill?
  phrasing_ops: 2
  slug: accredible-skills-frameworks-api
artifact_total: 39
collections:
- collection_type: open
  name: Accredible Analytics API
  slug: open-accredible-analytics-api
- collection_type: open
  name: Accredible Analytics Credentials API
  slug: open-accredible-credentials-api
- collection_type: open
  name: Accredible Analytics Departments API
  slug: open-accredible-departments-api
- collection_type: open
  name: Accredible Analytics Designs API
  slug: open-accredible-designs-api
- collection_type: open
  name: Accredible Analytics Evidence Items API
  slug: open-accredible-evidence-items-api
- collection_type: open
  name: Accredible Analytics Groups API
  slug: open-accredible-groups-api
- collection_type: open
  name: Accredible Analytics Issuer API
  slug: open-accredible-issuer-api
- collection_type: open
  name: Accredible Analytics References API
  slug: open-accredible-references-api
- collection_type: open
  name: Accredible Analytics SSO API
  slug: open-accredible-sso-api
- collection_type: open
  name: Accredible Analytics Team Members API
  slug: open-accredible-team-members-api
- collection_type: open
  name: Accredible API
  slug: open-accredible
common:
- group: design
  href: https://artifacts.apis.io/accredible/rules/accredible-rules.yml
  title: ''
  type: Spectral
  url: rules/accredible-rules.yml
- group: design
  href: https://artifacts.apis.io/accredible/vocabulary/accredible-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/accredible-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/accredible/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: auth
  title: ''
  type: Security
  url: https://www.accredible.com/whitehat
- group: design
  href: https://artifacts.apis.io/accredible/errors/accredible-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/accredible-problem-types.yml
- group: design
  href: https://artifacts.apis.io/accredible/conformance/accredible-conformance.yml
  title: ''
  type: Conformance
  url: conformance/accredible-conformance.yml
- group: other
  href: https://artifacts.apis.io/accredible/overlays/accredible-analytics-api-phrasing-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/accredible-analytics-api-phrasing-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/accredible/llms/accredible-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/accredible-llms.txt
- group: auth
  href: https://artifacts.apis.io/accredible/well-known/accredible-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/accredible-security.txt
- group: agent
  href: https://artifacts.apis.io/accredible/well-known/accredible-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/accredible-well-known.yml
- group: other
  href: https://artifacts.apis.io/accredible/hosts/accredible-hosts.yml
  title: ''
  type: Hosts
  url: hosts/accredible-hosts.yml
- group: build
  href: https://artifacts.apis.io/accredible/integrations/accredible-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/accredible-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/accredible/vendors/accredible-vendors.yml
  title: ''
  type: Vendors
  url: vendors/accredible-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.accredible.com/legal/terms-of-service
- group: operate
  title: ''
  type: Support
  url: https://help.accredible.com/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.accredible.com/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.accredible.com/privacy-policy/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.accredible.com/pricing
- group: company
  title: ''
  type: Newsroom
  url: https://www.accredible.com/newsroom
- group: start
  title: ''
  type: Login
  url: https://www.accredible.com/sign-in
- group: auth
  href: https://artifacts.apis.io/accredible/security/accredible-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/accredible-vulnerability-disclosure.yml
- group: other
  href: https://artifacts.apis.io/accredible/capabilities/accredible-capability-edges.yml
  title: Accredible Business Capability Map
  type: CapabilityMap
  url: capabilities/accredible-capability-edges.yml
- group: company
  title: ''
  type: Blog
  url: https://www.accredible.com/blog
- group: agent
  href: https://artifacts.apis.io/accredible/agentic-access/accredible-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/accredible-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/accredible/security/accredible-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/accredible-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/accredible/security/accredible-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/accredible-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/accredible/authentication/accredible-authentication.yml
  title: ''
  type: Authentication
  url: authentication/accredible-authentication.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/accredible
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/accredible
- group: company
  title: ''
  type: Website
  url: https://www.accredible.com
- group: docs
  title: ''
  type: Documentation
  url: https://docs.api.accredible.com/
- group: commercial
  href: https://artifacts.apis.io/accredible/plans/accredible-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/accredible-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/accredible/rate-limits/accredible-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/accredible-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/accredible/finops/accredible-finops.yml
  title: ''
  type: FinOps
  url: finops/accredible-finops.yml
- group: other
  href: https://artifacts.apis.io/accredible/compliance/accredible-compliance.yml
  title: ''
  type: Attestations
  url: compliance/accredible-compliance.yml
created: '2026-07-05'
description: Accredible is a digital credentialing platform for issuing, managing, and verifying digital certificates and Open Badges. The REST API lets issuers create and update credentials (certificates and badges) for recipients, organize them into Groups (courses/achievements), apply reusable visual Designs, attach Evidence Items and References, generate PDFs and blockchain-verifiable records, pull engagement analytics, manage Departments and Team Members, and generate recipient SSO links. Credentials are issued against a Group and rendered with a Design; the platform hosts a public verification page and share links for each credential.
finops:
- has_sources: true
  method: generated
  name: Accredible Finops
  primary_unit: ''
  service_category: Digital Credentialing
  slug: accredible-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/accredible.png
layout: provider
modified: '2026-10-06'
name: Accredible
nav: Providers
network: true
overview: 'Accredible publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 14 APIs, including Analytics API, Credentials API, Departments API, and 11 more. Tagged areas include Digital Credentials, Certificates, Badges, Open Badges, and Credentialing.


  The Accredible catalog on APIs.io includes 1 Spectral governance ruleset.


  Accredible''s developer surface includes support, pricing, engineering blog, authentication, documentation, and 30 more developer resources.'
plans:
- name: Accredible Plans Pricing
  plan_count: 3
  slug: accredible-plans-pricing
random_paper: 22
rate_limits:
- limit_count: 3
  name: Accredible Rate Limits
  slug: accredible-rate-limits
rules:
- authorship: generated
  effective_rule_count: 94
  extends:
  - spectral:oas
  name: Accredible API Rules
  rule_count: 53
  severity_counts:
    error: 45
    hint: 0
    info: 3
    warn: 5
  slug: accredible-rules
score:
  band: developing
  composite: 51.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.24
      facet: regulatory
      mean: 15.1
      score: 36.7
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 48.94
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 51.47
  coverage:
    artifact_dirs: 29
    catalog_earned: 57.8
    catalog_earned_first_party: 12.0
    catalog_gap: 57.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 72.3
    contract_governance: 22.0
    contract_quality: 57.3
    developer_ergonomics: 21.5
    discoverability: 85.7
    operational_transparency: 35.7
  previous_composite: 51.5
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 14
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 36.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/accredible/accredible-2026-07-25T181445.png
security:
- kind: authentication
  name: Accredible Authentication
  slug: accredible-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Accredible Domain Security
  slug: accredible-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Accredible Vulnerability Disclosure
  slug: accredible-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: Accredible Trust Center
  slug: accredible-trust-center
  summary_line: trust center published
skill_count: 5
skills:
- name: accredible-collections-create-and-search
  slug: accredible-collections-create-and-search
  url: https://artifacts.apis.io/accredible/skills/accredible-collections-create-and-search.md
- name: accredible-create-and-search-attribute-keys
  slug: accredible-create-and-search-attribute-keys
  url: https://artifacts.apis.io/accredible/skills/accredible-create-and-search-attribute-keys.md
- name: accredible-data-exports-create-and-view
  slug: accredible-data-exports-create-and-view
  url: https://artifacts.apis.io/accredible/skills/accredible-data-exports-create-and-view.md
- name: accredible-evidence-item-crud
  slug: accredible-evidence-item-crud
  url: https://artifacts.apis.io/accredible/skills/accredible-evidence-item-crud.md
- name: accredible-references-crud
  slug: accredible-references-crud
  url: https://artifacts.apis.io/accredible/skills/accredible-references-crud.md
slug: accredible
tags:
- Digital Credentials
- Certificates
- Badges
- Open Badges
- Credentialing
- Verification
- Digital Badges
website: https://www.accredible.com
---
