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
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: quarter
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: documented
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 29.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 31
  human_in_the_loop: 1
  name: Appdome Agentic Access
  operation_count: 53
  slug: appdome-agentic-access
  summary_line: 53 operations · 31 acting · 1 human-in-the-loop
api_count: 3
apis:
- description: The Appdome Build2Secure (DEV-API) REST API automates Appdome's no-code mobile app defense pipeline — upload, build/fuse, add context, sign (standard, private, and Auto-DEV signing), download, publish
  name: Appdome Build2Secure API
  slug: appdome-build2secure-api
- baseURL: https://fusion.appdome.com/api/v1
  baseurl_source: declared
  description: The API Account Maintenance API from Appdome — 8 operation(s) for api account maintenance.
  name: Appdome API Account Maintenance API
  phrasing_intents:
  - id: getEvents
    intent: List team audit events
    question: Who changed what in my team's account last month?
  - id: getFusionSetCompare
    intent: Compare two fusion sets
    question: How do I compare two fusion sets side by side?
  - id: deleteMyLibraryApps
    intent: Delete apps from my library
    question: How do I remove apps from my library?
  - id: getMyLibraryApps
    intent: List apps in my library
    question: Which apps do I have saved in my library?
  - id: getFusionSetByFusionSetIdExportJson
    intent: Export a fusion set as JSON
    question: Can I download a fusion set as JSON?
  - id: getFusionSetHistory
    intent: List a fusion set's version history
    question: How far back does fusion set version history go?
  - id: getSessionsLimit
    intent: Check active sessions and limit
    question: How many active sessions do I have and what is my limit?
  - id: postRefreshApiToken
    intent: Generate a new Build2Secure API token
    question: How do I rotate my Build2Secure API token?
  phrasing_ops: 9
  slug: appdome-api-account-maintenance-api
- baseURL: https://fusion.appdome.com/api/v1
  baseurl_source: declared
  description: The API Team Management API from Appdome — 4 operation(s) for api team management.
  name: Appdome API Team Management API
  phrasing_intents:
  - id: putMyCompanyTeamsByTeamIdUpdateUserEntitlements
    intent: Add or update users on a team
    question: How do I add new members to a team?
  - id: postMyCompanyTeams
    intent: Create a company team
    question: How do I create a new team for my company?
  - id: getMyCompanyTeams
    intent: List my company teams
    question: Which teams exist in my company and who leads each?
  - id: deleteMyCompanyTeamsByTeamId
    intent: Delete a company team
    question: How do I delete a team I no longer use?
  - id: getMyCompanyTeamsByTeamId
    intent: Get a company team and its members
    question: Who are the members of a particular team?
  - id: putMyCompanyTeamsByTeamId
    intent: Rename or redescribe a team
    question: Can I rename an existing team?
  - id: putMyCompanyTeamsByTeamIdRemoveUserFromTeam
    intent: Remove a user from a team
    question: How do I take a user off a team?
  phrasing_ops: 7
  slug: appdome-api-team-management-api
- baseURL: https://fusion.appdome.com/api/v1
  baseurl_source: declared
  description: The API User Management API from Appdome — 5 operation(s) for api user management.
  name: Appdome API User Management API
  phrasing_intents:
  - id: putMyCompanyUsersByUserIdBlockUser
    intent: Block a company user account
    question: How do I lock out a company user who is compromised?
  - id: postMyCompanyUsers
    intent: Create a company user account
    question: How do I add a new user to my company?
  - id: getMyCompanyUsers
    intent: List company users and their status
    question: Which users are in my company and what are their permissions?
  - id: deleteMyCompanyUsersByUserId
    intent: Delete a company user
    question: How do I remove a company user account?
  - id: getMyCompanyUsersByUserId
    intent: Get one company user's account
    question: What are the status and permissions of a specific company user?
  - id: putMyCompanyUsersByUserId
    intent: Update a company user account
    question: How do I change a company user's permissions or status?
  - id: getMyCompanyEvents
    intent: List login and logout events for my company
    question: Who logged in or out of our company account recently?
  - id: postMyCompanyUsersByUserIdRefreshToken
    intent: Reset a company user's API token
    question: How do I rotate a company user's Build2Secure API token?
  phrasing_ops: 8
  slug: appdome-api-user-management-api
- baseURL: https://fusion.appdome.com/api/v1
  baseurl_source: declared
  description: The App Validation API from Appdome — 2 operation(s) for app validation.
  name: Appdome App Validation API
  phrasing_intents:
  - id: getValidationByAppIdStatus
    intent: Check an app's validation status
    question: Has my app passed integrity validation?
  - id: postValidationUpload
    intent: Upload an app for integrity validation
    question: How do I check an app's integrity before releasing it?
  phrasing_ops: 2
  slug: appdome-app-validation-api
- baseURL: https://mobilerisk.appdome.com
  baseurl_source: contract
  description: The Device Match API from Appdome — 2 operation(s) for device match.
  name: Appdome Device Match API
  phrasing_intents:
  - id: postV1DevicematchCompare
    intent: Compare two device IDs for similarity
    question: How similar are two device IDs?
  - id: postV1DevicematchDiscover
    intent: Find similar devices to one
    question: Which devices in my dataset are most similar to a given device?
  phrasing_ops: 2
  slug: appdome-device-match-api
- baseURL: https://fusion.appdome.com/api/v1
  baseurl_source: declared
  description: The Secure Certificate API from Appdome — 3 operation(s) for secure certificate.
  name: Appdome Secure Certificate API
  phrasing_intents:
  - id: getTasksByTaskIdCertificateJson
    intent: Download the Certified Secure JSON
    question: Can I download the Certified Secure certificate as JSON?
  - id: getTasksByTaskIdCertificate
    intent: Download the Certified Secure PDF
    question: How do I download the Certified Secure PDF for my secured app?
  - id: postVerifyCertificate
    intent: Verify a Certified Secure certificate
    question: How do I validate the Certified Secure certificate for my secured app?
  phrasing_ops: 3
  slug: appdome-secure-certificate-api
- baseURL: https://fusion.appdome.com/api/v1
  baseurl_source: declared
  description: The Tasks API from Appdome — 22 operation(s) for tasks.
  name: Appdome Tasks API
  phrasing_intents:
  - id: getUploadLink
    intent: Get a secure AWS upload link
    question: How do I get a secure link to upload an app to AWS?
  - id: postUploadUsingLink
    intent: Upload an app from an AWS link
    question: How do I import a previously uploaded app or SDK from an AWS server?
  - id: getUploadByAppIdStatus
    intent: Check an app upload's status
    question: Has my app upload finished processing?
  - id: postTasks#build
    intent: Build an app or SDK
    question: How do I build an app after uploading it?
  - id: postBuildToTest#build
    intent: Build an app or SDK for testing
    question: How do I build an app for testing with a fusion set?
  - id: postPwappload
    intent: Build a secure PWA
    question: How do I turn a website into a secure PWA?
  - id: getTasksByTaskIdStatus
    intent: Check a task's status
    question: Is my build or signing task finished?
  - id: postTasks#context
    intent: Add branding context to an app
    question: How do I add a favicon to an app before signing it?
  phrasing_ops: 22
  slug: appdome-tasks-api
artifact_total: 21
common:
- group: other
  href: https://artifacts.apis.io/appdome/capabilities/appdome-capability-edges.yml
  title: Appdome Business Capability Map
  type: CapabilityMap
  url: capabilities/appdome-capability-edges.yml
- group: commercial
  href: https://artifacts.apis.io/appdome/plans/appdome-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/appdome-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/appdome/agentic-access/appdome-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/appdome-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/appdome/rules/appdome-rules.yml
  title: ''
  type: Spectral
  url: rules/appdome-rules.yml
- group: design
  href: https://artifacts.apis.io/appdome/json-ld/appdome-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/appdome-context.jsonld
- group: design
  href: https://artifacts.apis.io/appdome/vocabulary/appdome-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/appdome-vocabulary.yml
- group: other
  href: https://artifacts.apis.io/appdome/hosts/appdome-hosts.yml
  title: ''
  type: Hosts
  url: hosts/appdome-hosts.yml
- group: other
  href: https://artifacts.apis.io/appdome/vendors/appdome-vendors.yml
  title: ''
  type: Vendors
  url: vendors/appdome-vendors.yml
- group: auth
  href: https://artifacts.apis.io/appdome/security/appdome-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/appdome-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://appdome.com
- group: start
  title: ''
  type: DeveloperPortal
  url: https://apis.appdome.com/docs/introduction
- group: docs
  title: ''
  type: Documentation
  url: https://apis.appdome.com/docs/introduction
- group: docs
  title: ''
  type: APIReference
  url: https://apis.appdome.com/reference
- group: start
  title: ''
  type: GettingStarted
  url: https://apis.appdome.com/docs/getting-started
- group: start
  title: ''
  type: SignUp
  url: https://fusion.appdome.com/#/signup
- group: start
  title: ''
  type: Login
  url: https://fusion.appdome.com/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.appdome.com/pricing/
- group: company
  title: ''
  type: Blog
  url: https://www.appdome.com/dev-sec-blog/
- group: operate
  title: ''
  type: Support
  url: https://www.appdome.com/contact-us/
- group: operate
  title: ''
  type: HelpCenter
  url: https://www.appdome.com/how-to/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.appdome.com/legal/terms-of-use/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.appdome.com/legal/privacy-policy/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Appdome
- group: build
  href: https://artifacts.apis.io/appdome/packages/appdome-packages.yml
  title: ''
  type: Packages
  url: packages/appdome-packages.yml
- group: build
  href: https://artifacts.apis.io/appdome/packages/appdome-packages.yml
  title: ''
  type: SDKs
  url: packages/appdome-packages.yml
- group: build
  href: https://artifacts.apis.io/appdome/cli/appdome-cli.yml
  title: ''
  type: CLI
  url: cli/appdome-cli.yml
- group: auth
  href: https://artifacts.apis.io/appdome/authentication/appdome-authentication.yml
  title: ''
  type: Authentication
  url: authentication/appdome-authentication.yml
- group: agent
  href: https://artifacts.apis.io/appdome/llms/appdome-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/appdome-llms.txt
- group: design
  href: https://artifacts.apis.io/appdome/conventions/appdome-conventions.yml
  title: ''
  type: Conventions
  url: conventions/appdome-conventions.yml
- group: design
  href: https://artifacts.apis.io/appdome/errors/appdome-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/appdome-problem-types.yml
- group: design
  href: https://artifacts.apis.io/appdome/lifecycle/appdome-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/appdome-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/appdome/data-model/appdome-data-model.yml
  title: ''
  type: DataModel
  url: data-model/appdome-data-model.yml
- group: agent
  href: https://artifacts.apis.io/appdome/mcp/appdome-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/appdome-mcp.yml
- group: design
  href: https://artifacts.apis.io/appdome/conformance/appdome-conformance.yml
  title: ''
  type: Conformance
  url: conformance/appdome-conformance.yml
- group: agent
  href: https://artifacts.apis.io/appdome/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: commercial
  href: https://artifacts.apis.io/appdome/terms/appdome-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/appdome-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/appdome/privacy/appdome-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/appdome-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/appdome/eligibility/appdome-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/appdome-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/appdome/ai-preferences/appdome-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/appdome-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/appdome/data-license/appdome-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/appdome-data-license.yml
created: '2026-07-17'
description: Appdome is a mobile app defense and DevSecOps platform that lets development and security teams add cyber-defense, anti-fraud, anti-malware, anti-cheat, and runtime protections to Android and iOS apps with no code and no SDK. Its Build2Secure ("DEV-API") REST API connects the no-code build, fuse, context, sign, and publish steps to CI/CD systems such as GitHub, GitLab, Jenkins, Azure DevOps, Bitrise, CircleCI, and TeamCity, enabling teams to protect, sign, certify, and release mobile apps automatically at scale. The platform also covers app validation, Certified Secure certificates, team and user management, DEV-Logs audit events, and device-matching services. Appdome is backed by Menlo Ventures.
finops:
- has_sources: true
  method: derived
  name: Appdome Finops
  primary_unit: ''
  service_category: ''
  slug: appdome-finops
  template: true
image: https://www.appdome.com/wp-content/uploads/2025/10/cropped-AppdomeShield-270x270.png
json_schemas:
- name: CompareRequest
  property_count: 2
  slug: appdome-compare-request
- name: CompareResponse
  property_count: 3
  slug: appdome-compare-response
- name: DiscoverRequest
  property_count: 4
  slug: appdome-discover-request
- name: DiscoverResult
  property_count: 2
  slug: appdome-discover-result
jsonld:
- class_count: 5
  name: Appdome Context
  property_count: 9
  slug: appdome-context
layout: provider
modified: '2026-07-17'
name: Appdome
nav: Providers
network: true
overview: 'Appdome publishes 3 API contracts, indexed on the [APIs.io](https://apis.io/) network as 8 APIs, including API Account Maintenance API, API Team Management API, API User Management API, and 5 more. Tagged areas include Company, Mobile App Security, Mobile App Defense, DevSecOps, and Application Security.


  The Appdome catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Appdome''s developer surface includes documentation, API reference, getting-started guide, signup flow, pricing, engineering blog, support, and 33 more developer resources.'
plans:
- name: Appdome Plans Pricing
  plan_count: 1
  slug: appdome-plans-pricing
random_paper: 22
rules:
- authorship: generated
  effective_rule_count: 51
  extends:
  - spectral:oas
  name: Appdome API Rules
  rule_count: 10
  severity_counts:
    error: 7
    hint: 0
    info: 1
    warn: 2
  slug: appdome-rules
score:
  band: developing
  composite: 50.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.87
      facet: regulatory
      mean: 15.1
      score: 20.9
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 50.7
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 50.87
  coverage:
    artifact_dirs: 40
    catalog_earned: 70.8
    catalog_earned_first_party: 8.0
    catalog_gap: 44.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 48.9
    contract_governance: 22.0
    contract_quality: 67.6
    developer_ergonomics: 64.5
    discoverability: 78.6
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 50.9
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 14.3
      total: 7
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 20.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/appdome/appdome-2026-07-25T200727.png
security:
- kind: authentication
  name: Appdome Authentication
  slug: appdome-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Appdome Domain Security
  slug: appdome-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 2
skills:
- name: Generate and verify a Certified Secure certificate
  slug: appdome-certify-and-verify
  url: https://artifacts.apis.io/appdome/skills/appdome-certify-and-verify.md
- name: Protect, sign, and download a mobile app
  slug: appdome-protect-and-sign
  url: https://artifacts.apis.io/appdome/skills/appdome-protect-and-sign.md
slug: appdome
tags:
- Company
- Mobile App Security
- Mobile App Defense
- DevSecOps
- Application Security
- Mobile
- CI/CD
- App Signing
- Fraud Prevention
- Code Signing
- Developer Tools
website: https://appdome.com
---
