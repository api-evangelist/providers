---
access_model:
  confidence: medium
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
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
    agent_skills: verified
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
    pagination_ratio: paginated
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 42.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 14
  human_in_the_loop: 0
  name: SailPoint Agentic Access
  operation_count: 30
  slug: sailpoint-agentic-access
  summary_line: 30 operations · 14 acting
api_count: 1
apis:
- description: The SailPoint Developer Forums are a great place to find solutions to common development problems.
  name: SailPoint
  slug: sailpoint
- description: The NERM V1 API provides endpoints for managing non-employee lifecycle, profiles, risk levels, risk scores, workflows, delegations, forms, roles, and user management within the Non-Employee Risk Manag
  name: SailPoint Non-Employee Risk Management V1 API
  slug: nerm-v1-api
- description: 'The NERM V2025 API provides the latest annual-release endpoints for the Non-Employee Risk Management platform, supporting application integrations and programmatic management of non-employee profiles '
  name: SailPoint Non-Employee Risk Management V2025 API
  slug: nerm-v2025-api
- baseURL_template: https://{tenant}.api.identitynow.com/v3
  baseurl_source: spec_template
  description: Use this API to implement and customize access profile functionality. Access profiles group entitlements, which represent access rights on sources. For example, an Active Directory source can have mul
  name: SailPoint Access Profiles API
  phrasing_intents:
  - id: listAccessProfiles
    intent: List access profiles
    question: Which entitlements are grouped into each access profile?
  - id: createAccessProfile
    intent: Create an access profile
    question: How do I group entitlements into a reusable access profile?
  - id: getAccessProfile
    intent: Get an access profile
    question: What entitlements and owner does a given access profile have?
  - id: patchAccessProfile
    intent: Update an access profile
    question: Can I rename an existing access profile?
  - id: deleteAccessProfile
    intent: Delete an access profile
    question: How do I remove an access profile that roles still reference?
  - id: listAccessProfileEntitlements
    intent: List entitlements of an access profile
    question: Which entitlements belong to a particular access profile?
  - id: bulkDeleteAccessProfiles
    intent: Bulk delete access profiles
    question: Can I delete several access profiles at once?
  phrasing_ops: 7
  slug: sailpoint-access-profiles-api
- baseURL_template: https://{tenant}.api.identitynow.com/v3
  baseurl_source: spec_template
  description: Use this API to implement certification functionality. Certifications enable administrators and designated reviewers to review users' access to entitlements and decide whether to approve, revoke, or r
  name: SailPoint Certifications API
  phrasing_intents:
  - id: listIdentityCertifications
    intent: List identity access certifications
    question: Which identity access certifications are open to me?
  - id: getIdentityCertification
    intent: Get an identity certification
    question: What are the details of one identity certification?
  - id: listCertificationAccessReviewItems
    intent: List access review items in a certification
    question: Which access items are up for review in a certification?
  - id: makeCertificationDecision
    intent: Approve, revoke or acknowledge review items
    question: How do I approve or revoke access items in a certification?
  - id: reassignIdentityCertification
    intent: Reassign identities or items in a certification
    question: How do I hand over a certification to another reviewer?
  - id: signOffIdentityCertification
    intent: Finalize a certification
    question: How do I close out a certification once all decisions are made?
  - id: listCertificationReviewers
    intent: List reviewers of a certification
    question: Who are the reviewers assigned to a certification?
  - id: listCertificationTasks
    intent: List pending certification tasks
    question: What tasks are still pending on a certification?
  phrasing_ops: 9
  slug: sailpoint-certifications-api
- baseURL_template: https://{tenant}.api.identitynow.com/v3
  baseurl_source: spec_template
  description: Use this API to retrieve and manage public identity information. Public identities represent users within the Identity Security Cloud platform, including their attributes, lifecycle state, and manager
  name: SailPoint Identities API
  phrasing_intents:
  - id: getPublicIdentities
    intent: List public identities
    question: Which identities are public in Identity Security Cloud?
  - id: getPublicIdentity
    intent: Get a public identity
    question: How do I look up one public identity by ID?
  - id: listIdentityProfiles
    intent: List identity profiles
    question: What identity profiles exist and which sources are authoritative?
  - id: createIdentityProfile
    intent: Create an identity profile
    question: How do I map source attributes onto identities with an identity profile?
  - id: getIdentityProfile
    intent: Get an identity profile
    question: How do I view the source and lifecycle settings of one identity profile?
  - id: updateIdentityProfile
    intent: Update an identity profile
    question: How do I change the authoritative source on an existing identity profile?
  - id: deleteIdentityProfile
    intent: Delete an identity profile
    question: How do I remove an identity profile?
  phrasing_ops: 7
  slug: sailpoint-identities-api
- baseURL_template: https://{tenant}.api.identitynow.com/v3
  baseurl_source: spec_template
  description: Use this API to implement and customize role functionality. Roles represent the broadest level of access and group one or more access profiles. When you create a role and configure it with role criter
  name: SailPoint Roles API
  phrasing_intents:
  - id: listRoles
    intent: List roles
    question: What roles exist in Identity Security Cloud?
  - id: createRole
    intent: Create a role
    question: How do I create a role that groups access profiles?
  - id: getRole
    intent: Get a role
    question: What access profiles and entitlements does a role include?
  - id: patchRole
    intent: Update a role
    question: Can I patch a role to change its description?
  - id: deleteRole
    intent: Delete a role
    question: How do I delete a role I no longer need?
  - id: listRoleIdentities
    intent: List identities assigned a role
    question: Which identities currently have a given role?
  - id: bulkDeleteRoles
    intent: Delete several roles at once
    question: Can I delete multiple roles in one request?
  phrasing_ops: 7
  slug: sailpoint-roles-api
artifact_total: 75
collections:
- collection_type: postman
  name: Identity Security Cloud V3 Access Profiles API
  slug: postman-sailpoint-access-profiles-api
- collection_type: postman
  name: Identity Security Cloud V3 Access Profiles Certifications API
  slug: postman-sailpoint-certifications-api
- collection_type: postman
  name: Identity Security Cloud V3 Access Profiles Identities API
  slug: postman-sailpoint-identities-api
- collection_type: postman
  name: Identity Security Cloud V3 Access Profiles Roles API
  slug: postman-sailpoint-roles-api
- collection_type: open
  name: Identity Security Cloud V3 API
  slug: open-identity-security-cloud-v3
- collection_type: open
  name: Identity Security Cloud V3 Access Profiles API
  slug: open-sailpoint-access-profiles-api
- collection_type: open
  name: Identity Security Cloud V3 Access Profiles Certifications API
  slug: open-sailpoint-certifications-api
- collection_type: open
  name: Identity Security Cloud V3 Access Profiles Identities API
  slug: open-sailpoint-identities-api
- collection_type: open
  name: Identity Security Cloud V3 Access Profiles Roles API
  slug: open-sailpoint-roles-api
common:
- group: commercial
  href: https://artifacts.apis.io/sailpoint/plans/sailpoint-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/sailpoint-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/sailpoint/rate-limits/sailpoint-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/sailpoint-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/sailpoint/finops/sailpoint-finops.yml
  title: ''
  type: FinOps
  url: finops/sailpoint-finops.yml
- group: other
  href: https://artifacts.apis.io/sailpoint/capabilities/sailpoint-capability-edges.yml
  title: SailPoint Business Capability Map
  type: CapabilityMap
  url: capabilities/sailpoint-capability-edges.yml
- group: company
  title: ''
  type: Website
  url: https://www.sailpoint.com/
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/sailpoint/overview
- group: agent
  href: https://artifacts.apis.io/sailpoint/agentic-access/sailpoint-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/sailpoint-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/sailpoint/security/sailpoint-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/sailpoint-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/sailpoint/authentication/sailpoint-authentication.yml
  title: ''
  type: Authentication
  url: authentication/sailpoint-authentication.yml
- group: auth
  href: https://artifacts.apis.io/sailpoint/scopes/sailpoint-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/sailpoint-scopes.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/sailpoint-technologies
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.sailpoint.com
- group: start
  title: ''
  type: GettingStarted
  url: https://developer.sailpoint.com/idn/api/getting-started
- group: build
  title: ''
  type: SDKs
  url: https://developer.sailpoint.com/idn/tools/sdk
- group: operate
  title: ''
  type: Community
  url: https://developer.sailpoint.com/discuss
- group: company
  title: ''
  type: Blog
  url: https://www.sailpoint.com/blog
- group: operate
  title: ''
  type: Support
  url: https://www.sailpoint.com/support
- group: operate
  title: ''
  type: StatusPage
  url: https://status.sailpoint.com
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.sailpoint.com/legal/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.sailpoint.com/legal/privacy
- group: auth
  title: ''
  type: Authentication
  url: https://developer.sailpoint.com/docs/api/authentication/
- group: build
  title: ''
  type: PostmanCollection
  url: https://developer.sailpoint.com/docs/api/postman-collections/
- group: start
  title: ''
  type: GettingStarted
  url: https://developer.sailpoint.com/docs/api/getting-started/
- group: design
  title: ''
  type: Versioning
  url: https://developer.sailpoint.com/docs/api/api-versioning-strategy/
- group: docs
  title: ''
  type: OpenAPI Source
  url: https://github.com/sailpoint-oss/api-specs
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/sailpoint-oss
- group: build
  title: ''
  type: Python SDK
  url: https://developer.sailpoint.com/docs/tools/sdk/python/
- group: build
  title: ''
  type: TypeScript SDK
  url: https://developer.sailpoint.com/docs/tools/sdk/typescript/
- group: build
  title: ''
  type: Go SDK
  url: https://developer.sailpoint.com/docs/tools/sdk/go/
- group: build
  title: ''
  type: PowerShell SDK
  url: https://developer.sailpoint.com/docs/tools/sdk/powershell/
- group: build
  title: ''
  type: CLI
  url: https://developer.sailpoint.com/docs/tools/cli/
- group: other
  title: ''
  type: Event Triggers
  url: https://developer.sailpoint.com/docs/extensibility/event-triggers/
- group: other
  title: ''
  type: Transforms
  url: https://developer.sailpoint.com/docs/extensibility/transforms/
- group: design
  title: ''
  type: Rules
  url: https://developer.sailpoint.com/docs/extensibility/rules/
- group: other
  title: ''
  type: SaaS Connectivity
  url: https://developer.sailpoint.com/docs/connectivity/saas-connectivity/
- group: company
  title: ''
  type: Developer Blog
  url: https://developer.sailpoint.com/blog/
- group: company
  title: ''
  type: Product News
  url: https://developer.sailpoint.com/discuss/c/announcements/product-news/65
- group: docs
  title: ''
  type: Product Documentation
  url: https://documentation.sailpoint.com/
- group: operate
  title: ''
  type: Compass Community
  url: https://community.sailpoint.com
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/sailpoint
- group: other
  title: ''
  type: CoLab
  url: https://developer.sailpoint.com/discuss/c/colab/59
- group: docs
  title: ''
  type: API Guidelines
  url: https://sailpoint-oss.github.io/sailpoint-api-guidelines/
- group: build
  title: ''
  type: Tools
  url: https://developer.sailpoint.com/docs/tools/
- group: other
  title: ''
  type: Rule Development Kit
  url: https://developer.sailpoint.com/docs/tools/rule-development-kit/
- group: other
  title: ''
  type: UI Development Kit
  url: https://developer.sailpoint.com/docs/tools/ui-development-kit/
- group: other
  title: ''
  type: Extensibility
  url: https://developer.sailpoint.com/docs/extensibility/
- group: agent
  title: ''
  type: MCP Server
  url: https://developer.sailpoint.com/docs/extensibility/mcp-getting-started/
- group: other
  title: ''
  type: Configuration Management
  url: https://developer.sailpoint.com/docs/extensibility/configuration-management/
- group: other
  title: ''
  type: Connectivity
  url: https://developer.sailpoint.com/docs/connectivity/
- group: docs
  title: ''
  type: Guides
  url: https://developer.sailpoint.com/docs/guides/
- group: docs
  title: ''
  type: Java Docs
  url: https://developer.sailpoint.com/docs/extensibility/rules/java-docs/
- group: docs
  title: ''
  type: Identity Security Cloud Documentation
  url: https://developer.sailpoint.com/docs/
- group: commercial
  href: https://artifacts.apis.io/sailpoint/terms/sailpoint-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/sailpoint-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/sailpoint/privacy/sailpoint-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/sailpoint-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/sailpoint/eligibility/sailpoint-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/sailpoint-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/sailpoint/ai-preferences/sailpoint-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/sailpoint-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/sailpoint/data-license/sailpoint-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/sailpoint-data-license.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/sailpoint-oss/ui-plugin-templates
created: '2025-02-17'
description: Enterprise identity security and governance platform providing identity management, access governance, and compliance solutions for workforce and non-employee identities. SailPoint delivers cloud-native IAM, certification automation, role mining, AI-driven recommendations, and developer-friendly APIs for integrating identity into any workflow.
examples:
- key_count: 6
  name: SailPoint Certification Decision Example
  slug: sailpoint-certification-decision-example
- key_count: 6
  name: SailPoint Create Access Profile Example
  slug: sailpoint-create-access-profile-example
- key_count: 6
  name: SailPoint List Identities Example
  slug: sailpoint-list-identities-example
finops:
- has_sources: true
  method: generated
  name: SailPoint Finops
  primary_unit: ''
  service_category: Identity Security / IGA
  slug: sailpoint-finops
  template: false
image: https://www.sailpoint.com/wp-content/uploads/2021/02/sailpoint-logo.svg
json_schemas:
- name: AccessProfile
  property_count: 13
  slug: sailpoint-accessprofile
- name: AccessProfileBulkDeleteRequest
  property_count: 2
  slug: sailpoint-accessprofilebulkdeleterequest
- name: AccessProfileBulkDeleteResponse
  property_count: 2
  slug: sailpoint-accessprofilebulkdeleteresponse
- name: AccessProfileRef
  property_count: 3
  slug: sailpoint-accessprofileref
- name: AccessProfileSourceRef
  property_count: 3
  slug: sailpoint-accessprofilesourceref
- name: AccessReviewItem
  property_count: 7
  slug: sailpoint-accessreviewitem
- name: AccessSummary
  property_count: 2
  slug: sailpoint-accesssummary
- name: ApprovalScheme
  property_count: 2
  slug: sailpoint-approvalscheme
- name: CampaignReference
  property_count: 7
  slug: sailpoint-campaignreference
- name: CertificationDecision
  property_count: 4
  slug: sailpoint-certificationdecision
- name: CertificationIdentitySummary
  property_count: 4
  slug: sailpoint-certificationidentitysummary
- name: CertificationTask
  property_count: 6
  slug: sailpoint-certificationtask
- name: Entitlement
  property_count: 12
  slug: sailpoint-entitlement
- name: EntitlementRef
  property_count: 3
  slug: sailpoint-entitlementref
- name: EntitlementSourceRef
  property_count: 3
  slug: sailpoint-entitlementsourceref
- name: ErrorResponseDto
  property_count: 4
  slug: sailpoint-errorresponsedto
- name: SailPoint Identity Security Cloud Core Models
  property_count: 0
  slug: sailpoint-identity
- name: IdentityAttribute
  property_count: 3
  slug: sailpoint-identityattribute
- name: IdentityCertification
  property_count: 17
  slug: sailpoint-identitycertification
- name: IdentityCertificationDecisionSummary
  property_count: 3
  slug: sailpoint-identitycertificationdecisionsummary
- name: IdentityProfile
  property_count: 11
  slug: sailpoint-identityprofile
- name: IdentityReference
  property_count: 3
  slug: sailpoint-identityreference
- name: JsonPatchOperation
  property_count: 3
  slug: sailpoint-jsonpatchoperation
- name: OwnerReference
  property_count: 3
  slug: sailpoint-ownerreference
- name: PublicIdentity
  property_count: 8
  slug: sailpoint-publicidentity
- name: Reassignment
  property_count: 2
  slug: sailpoint-reassignment
- name: Requestability
  property_count: 3
  slug: sailpoint-requestability
- name: RequestabilityForRole
  property_count: 3
  slug: sailpoint-requestabilityforrole
- name: Reviewer
  property_count: 6
  slug: sailpoint-reviewer
- name: ReviewReassign
  property_count: 3
  slug: sailpoint-reviewreassign
- name: ReviewRecommendation
  property_count: 3
  slug: sailpoint-reviewrecommendation
- name: Revocability
  property_count: 3
  slug: sailpoint-revocability
- name: RevocabilityForRole
  property_count: 3
  slug: sailpoint-revocabilityforrole
- name: Role
  property_count: 15
  slug: sailpoint-role
- name: RoleBulkDeleteRequest
  property_count: 1
  slug: sailpoint-rolebulkdeleterequest
- name: RoleCriteriaKey
  property_count: 3
  slug: sailpoint-rolecriteriakey
- name: RoleCriteriaLevel1
  property_count: 4
  slug: sailpoint-rolecriterialevel1
- name: RoleCriteriaLevel2
  property_count: 4
  slug: sailpoint-rolecriterialevel2
- name: RoleCriteriaLevel3
  property_count: 3
  slug: sailpoint-rolecriterialevel3
- name: RoleIdentity
  property_count: 5
  slug: sailpoint-roleidentity
- name: RoleMembershipIdentity
  property_count: 4
  slug: sailpoint-rolemembershipidentity
- name: RoleMembershipSelector
  property_count: 3
  slug: sailpoint-rolemembershipselector
- name: SourceReference
  property_count: 3
  slug: sailpoint-sourcereference
- name: TaskResultSimplified
  property_count: 3
  slug: sailpoint-taskresultsimplified
json_structures:
- name: SailPoint Identity Security Cloud Structure
  property_count: 0
  slug: sailpoint-identity-security-cloud-structure
- name: SailPoint Structure
  property_count: 0
  slug: sailpoint-structure
jsonld:
- class_count: 0
  name: Sailpoint Context
  property_count: 19
  slug: sailpoint-context
layout: provider
modified: '2026-05-19'
name: SailPoint
nav: Providers
network: true
overview: 'SailPoint publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 7 APIs, including Access Profiles API, Certifications API, Identities API, and 4 more. Tagged areas include Access Governance, Compliance, Identity and Access Management, Identity Security, and Security.


  The SailPoint catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  SailPoint''s developer surface includes authentication, getting-started guide, engineering blog, support, CLI, tooling, and 52 more developer resources.'
plans:
- name: SailPoint Plans Pricing
  plan_count: 1
  slug: sailpoint-plans-pricing
random_paper: 19
rate_limits:
- limit_count: 1
  name: SailPoint Rate Limits
  slug: sailpoint-rate-limits
rules:
- authorship: generated
  effective_rule_count: 6
  extends: []
  name: SailPoint — jsonschema rules
  rule_count: 6
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 4
  slug: sailpoint-jsonschema-spectral-rules
- authorship: unmarked
  effective_rule_count: 51
  extends:
  - spectral:oas
  name: SailPoint API Rules
  rule_count: 10
  severity_counts:
    error: 3
    hint: 1
    info: 0
    warn: 6
  slug: sailpoint-rules
scopes:
- name: SailPoint Scopes
  scope_count: 11
  slug: sailpoint-scopes
  summary_line: 11 scopes · clientCredentials/authorizationCode
score:
  band: strong
  composite: 58.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.26
      facet: regulatory
      mean: 15.1
      score: 30.2
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 57.31
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 58.87
  coverage:
    artifact_dirs: 32
    catalog_earned: 58.4
    catalog_earned_first_party: 0.0
    catalog_gap: 56.6
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 36.2
    contract_governance: 27.3
    contract_quality: 76.3
    developer_ergonomics: 85.3
    discoverability: 57.1
    operational_transparency: 38.1
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  previous_composite: 58.9
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 4
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 30.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/sailpoint/sailpoint-2026-06-20T193336.png
security:
- kind: authentication
  name: SailPoint Authentication
  slug: sailpoint-authentication
  summary_line: http/oauth2 · 2 schemes
- kind: domain-security
  name: SailPoint Domain Security
  slug: sailpoint-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: sailpoint
tags:
- Access Governance
- Compliance
- Identity and Access Management
- Identity Security
- Security
website: https://www.sailpoint.com/
---
