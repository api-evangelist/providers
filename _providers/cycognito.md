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
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: documented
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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 37.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 23
  human_in_the_loop: 0
  name: CyCognito Agentic Access
  operation_count: 43
  slug: cycognito-agentic-access
  summary_line: 43 operations · 23 acting
api_count: 1
apis:
- baseURL: https://api.platform.cycognito.com
  baseurl_source: declared
  description: The Assets API from CyCognito — 6 operation(s) for assets.
  name: CyCognito Assets API
  phrasing_intents:
  - id: postV1Assets
    intent: Search all asset types at once
    question: Can I search IPs, domains and certificates in one unified call?
  - id: deleteV1Assets
    intent: Remove many assets at once
    question: How do I remove several assets from my attack surface in one request?
  - id: postV1AssetsByAssetType
    intent: Search one asset type
    question: Can I search only domains or only IPs?
  - id: getV1AssetsByAssetTypeByAssetId
    intent: Get one asset's details
    question: What details are stored for a single domain or IP?
  - id: deleteV1AssetsByAssetTypeByAssetId
    intent: Remove one asset
    question: How do I remove a single domain from my attack surface?
  - id: putV1AssetsByAssetTypeByAssetIdInvestigationStatus
    intent: Mark an asset as investigated
    question: How do I mark a domain as investigated?
  - id: putV1AssetsActionsAddComment
    intent: Comment on several assets
    question: Can I add the same comment to many assets at once?
  - id: putV1AssetsActionsByActionTags
    intent: Add or remove tags on assets
    question: How do I tag several assets with custom keywords?
  phrasing_ops: 8
  slug: cycognito-assets-api
- baseURL: https://api.platform.cycognito.com
  baseurl_source: declared
  description: The Audit Logs API from CyCognito — 1 operation(s) for audit logs.
  name: CyCognito Audit Logs API
  phrasing_intents:
  - id: postV1AuditLog
    intent: Retrieve audit log events
    question: Can I pull audit log events within a specific time range?
  phrasing_ops: 1
  slug: cycognito-audit-logs-api
- baseURL: https://api.platform.cycognito.com
  baseurl_source: declared
  description: The Cloud Connectors API from CyCognito — 4 operation(s) for cloud connectors.
  name: CyCognito Cloud Connectors API
  phrasing_intents:
  - id: getV1CloudEnvironments
    intent: List cloud environments
    question: Which cloud environments are connected?
  - id: postV1CloudEnvironments
    intent: Add an AWS connector
    question: How do I connect my AWS account?
  - id: postV1CloudEnvironmentsScript
    intent: Get the YAML script for an AWS connector
    question: Where do I get the YAML script to create an AWS connector?
  - id: getV1CloudEnvironmentsByCloudEnvId
    intent: Get a cloud environment
    question: What are the details of one cloud connector?
  - id: putV1CloudEnvironmentsByCloudEnvIdTestConnector
    intent: Test a cloud connector
    question: Is my cloud connector configured correctly?
  phrasing_ops: 5
  slug: cycognito-cloud-connectors-api
- baseURL: https://api.platform.cycognito.com
  baseurl_source: declared
  description: The Export Data API from CyCognito — 6 operation(s) for export data.
  name: CyCognito Export Data API
  phrasing_intents:
  - id: postV1ExportRequestByType
    intent: Export asset data as CSV
    question: How do I export all assets of a given type as CSV?
  - id: getV1ExportGetByReportId
    intent: Get a CSV export download link
    question: Where do I download the CSV file after an asset export?
  - id: postV1ExportIssueToPdfRequest
    intent: Export an issue as a PDF
    question: How do I generate a PDF report for a single issue?
  - id: getV1ExportIssueToPdfGetByReportId
    intent: Get an issue PDF export download link
    question: Where do I download the PDF of an issue export?
  - id: postV1ExportAssetsToPdfRequest
    intent: Export assets as a PDF
    question: How do I generate a PDF report for several assets?
  - id: getV1ExportAssetsToPdfGetByReportId
    intent: Get an asset PDF export download link
    question: Where do I download the PDF of an asset export?
  phrasing_ops: 6
  slug: cycognito-export-data-api
- baseURL: https://api.platform.cycognito.com
  baseurl_source: declared
  description: The Issues API from CyCognito — 9 operation(s) for issues.
  name: CyCognito Issues API
  phrasing_intents:
  - id: postV1Issues
    intent: Search issues
    question: How do I find issues matching a keyword?
  - id: getV1IssuesIssueByIssueInstanceId
    intent: Get an issue's details
    question: What details are stored for one issue?
  - id: putV1IssuesIssueByIssueInstanceIdInvestigationStatus
    intent: Set an issue's investigation status
    question: How do I mark an issue as investigated?
  - id: putV1IssuesActionsAddComment
    intent: Comment on issues
    question: How do I add a comment to several issues at once?
  - id: putV1IssuesActionsByActionTags
    intent: Add or remove custom tags on issues
    question: How do I tag a list of issues with custom tags?
  - id: putV1IssuesActionsArchive
    intent: Archive issues
    question: How do I archive issues as false positives?
  - id: putV1IssuesActionsSnooze
    intent: Snooze issues
    question: How do I hide issues for a number of days?
  - id: postV1ArchivedIssues
    intent: Search archived issues
    question: How do I find issues that were archived?
  phrasing_ops: 9
  slug: cycognito-issues-api
- baseURL: https://api.platform.cycognito.com
  baseurl_source: declared
  description: The Organizations API from CyCognito — 2 operation(s) for organizations.
  name: CyCognito Organizations API
  phrasing_intents:
  - id: postV1Orgs
    intent: Search organizations
    question: How do I find organizations by name or ID?
  - id: postV1OrgsOrgMgmt
    intent: Attribute assets to organizations
    question: How do I attribute assets to an organization?
  phrasing_ops: 2
  slug: cycognito-organizations-api
- baseURL: https://api.platform.cycognito.com
  baseurl_source: declared
  description: The Realm API from CyCognito — 2 operation(s) for realm.
  name: CyCognito Realm API
  phrasing_intents:
  - id: getV1Realm
    intent: Check when the realm data was last updated
    question: When was the realm data last updated?
  - id: getV1RealmAssetSummary
    intent: Summarize assets and rescans in the realm
    question: How many active assets and performed rescans does my realm have?
  phrasing_ops: 2
  slug: cycognito-realm-api
- baseURL: https://api.platform.cycognito.com
  baseurl_source: declared
  description: The Reports API from CyCognito — 2 operation(s) for reports.
  name: CyCognito Reports API
  phrasing_intents:
  - id: postV1ReportsExecutiveReportRequest
    intent: Request an executive report
    question: How do I generate an executive summary report for a date range?
  - id: getV1ReportsExecutiveReportGetByReportId
    intent: Get an executive report download link
    question: Where do I download my executive report once it's ready?
  phrasing_ops: 2
  slug: cycognito-reports-api
- baseURL: https://api.platform.cycognito.com
  baseurl_source: declared
  description: The Revalidation API from CyCognito — 1 operation(s) for revalidation.
  name: CyCognito Revalidation API
  phrasing_intents:
  - id: postV1Revalidate
    intent: Revalidate assets or issues
    question: How do I trigger a revalidation on a set of assets?
  phrasing_ops: 1
  slug: cycognito-revalidation-api
- baseURL: https://api.platform.cycognito.com
  baseurl_source: declared
  description: The Scope Management API from CyCognito — 1 operation(s) for scope management.
  name: CyCognito Scope Management API
  phrasing_intents:
  - id: postV1IncludeAssets
    intent: Add new assets to the attack surface
    question: How do I add new assets to my attack surface?
  phrasing_ops: 1
  slug: cycognito-scope-management-api
- baseURL: https://api.platform.cycognito.com
  baseurl_source: declared
  description: The Users API from CyCognito — 2 operation(s) for users.
  name: CyCognito Users API
  phrasing_intents:
  - id: getV1Users
    intent: List all users in my account
    question: Who are all the users registered in my CyCognito account?
  - id: postV1Users
    intent: Create a new user
    question: How do I add a new user to my account?
  - id: getV1UsersByEmail
    intent: Get one user's data
    question: What roles does a specific user have?
  - id: putV1UsersByEmail
    intent: Change a user's roles
    question: How do I change which teams a user belongs to?
  - id: deleteV1UsersByEmail
    intent: Remove a user from my team
    question: How do I remove a user from the team my API key belongs to?
  phrasing_ops: 5
  slug: cycognito-users-api
- baseURL: https://api.platform.cycognito.com
  baseurl_source: declared
  description: The Verify IPs API from CyCognito — 1 operation(s) for verify ips.
  name: CyCognito Verify IPs API
  phrasing_intents:
  - id: postV1IsScannerIps
    intent: Check whether IPs are scanner IPs
    question: Is a given IP address associated with CyCognito?
  phrasing_ops: 1
  slug: cycognito-verify-ips-api
artifact_total: 34
collections:
- collection_type: open
  name: CyCognito API V1 Reference Assets API
  slug: open-cycognito-assets-api
- collection_type: open
  name: CyCognito API V1 Reference Assets Audit Logs API
  slug: open-cycognito-audit-logs-api
- collection_type: open
  name: CyCognito API V1 Reference Assets Cloud Connectors API
  slug: open-cycognito-cloud-connectors-api
- collection_type: open
  name: CyCognito API V1 Reference Assets Export Data API
  slug: open-cycognito-export-data-api
- collection_type: open
  name: CyCognito API V1 Reference Assets Issues API
  slug: open-cycognito-issues-api
- collection_type: open
  name: CyCognito API V1 Reference Assets Organizations API
  slug: open-cycognito-organizations-api
- collection_type: open
  name: CyCognito API V1 Reference Assets Realm API
  slug: open-cycognito-realm-api
- collection_type: open
  name: CyCognito API V1 Reference Assets Reports API
  slug: open-cycognito-reports-api
- collection_type: open
  name: CyCognito API V1 Reference Assets Revalidation API
  slug: open-cycognito-revalidation-api
- collection_type: open
  name: CyCognito API V1 Reference Assets Scope Management API
  slug: open-cycognito-scope-management-api
- collection_type: open
  name: CyCognito API V1 Reference Assets Users API
  slug: open-cycognito-users-api
- collection_type: open
  name: CyCognito API V1 Reference Assets Verify IPs API
  slug: open-cycognito-verify-ips-api
common:
- group: commercial
  href: https://artifacts.apis.io/cycognito/plans/cycognito-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/cycognito-plans-pricing.yml
- group: company
  title: ''
  type: BlogRSS
  url: https://www.cycognito.com/blog/feed/
- group: other
  href: https://artifacts.apis.io/cycognito/capabilities/cycognito-capability-edges.yml
  title: CyCognito Business Capability Map
  type: CapabilityMap
  url: capabilities/cycognito-capability-edges.yml
- group: company
  title: ''
  type: Website
  url: https://www.cycognito.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://api.platform.cycognito.com/v1/docs/index.html
- group: docs
  title: ''
  type: Documentation
  url: https://api.platform.cycognito.com/v1/docs/index.html
- group: docs
  title: ''
  type: APIReference
  url: https://api.platform.cycognito.com/v1/docs/index.html
- group: start
  title: ''
  type: SignUp
  url: https://www.cycognito.com/demo
- group: commercial
  title: ''
  type: Pricing
  url: https://www.cycognito.com/platform/pricing.php
- group: company
  title: ''
  type: Blog
  url: https://www.cycognito.com/blog/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.cycognito.com/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.cycognito.com/privacy-policy
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/CyCognito
- group: build
  title: ''
  type: Postman
  url: https://www.postman.com/joint-operations-participant-24342014/workspace/cycognito
- group: docs
  href: https://artifacts.apis.io/cycognito/openapi/_original/cycognito-v1-openapi-original.json
  title: ''
  type: OpenAPI
  url: openapi/_original/cycognito-v1-openapi-original.json
- group: auth
  href: https://artifacts.apis.io/cycognito/authentication/cycognito-authentication.yml
  title: ''
  type: Authentication
  url: authentication/cycognito-authentication.yml
- group: agent
  href: https://artifacts.apis.io/cycognito/well-known/cycognito-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/cycognito-well-known.yml
- group: agent
  href: https://artifacts.apis.io/cycognito/mcp/cycognito-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/cycognito-mcp.yml
- group: agent
  href: https://artifacts.apis.io/cycognito/llms/cycognito-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/cycognito-llms.txt
- group: other
  href: https://artifacts.apis.io/cycognito/overlays/cycognito-v1-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/cycognito-v1-overlay.yaml
- group: design
  href: https://artifacts.apis.io/cycognito/conformance/cycognito-conformance.yml
  title: ''
  type: Conformance
  url: conformance/cycognito-conformance.yml
- group: auth
  title: ''
  type: Compliance
  url: https://www.cycognito.com/company/trust.php
- group: design
  href: https://artifacts.apis.io/cycognito/errors/cycognito-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/cycognito-problem-types.yml
- group: design
  href: https://artifacts.apis.io/cycognito/lifecycle/cycognito-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/cycognito-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/cycognito/lifecycle/cycognito-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/cycognito-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/cycognito/conventions/cycognito-conventions.yml
  title: ''
  type: Conventions
  url: conventions/cycognito-conventions.yml
- group: design
  href: https://artifacts.apis.io/cycognito/data-model/cycognito-data-model.yml
  title: ''
  type: DataModel
  url: data-model/cycognito-data-model.yml
- group: auth
  href: https://artifacts.apis.io/cycognito/security/cycognito-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/cycognito-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/cycognito/security/cycognito-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/cycognito-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/cycognito/security/cycognito-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/cycognito-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/cycognito/security/cycognito-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/cycognito-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/cycognito/agentic-access/cycognito-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/cycognito-agentic-access.yml
- group: agent
  href: https://artifacts.apis.io/cycognito/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: commercial
  href: https://artifacts.apis.io/cycognito/terms/cycognito-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/cycognito-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/cycognito/privacy/cycognito-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/cycognito-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/cycognito/compliance/cycognito-compliance.yml
  title: ''
  type: Attestations
  url: compliance/cycognito-compliance.yml
- group: other
  href: https://artifacts.apis.io/cycognito/eligibility/cycognito-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/cycognito-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/cycognito/ai-preferences/cycognito-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/cycognito-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/cycognito/data-license/cycognito-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/cycognito-data-license.yml
created: '2026-07-17'
description: CyCognito is a cybersecurity company providing an external attack surface management (EASM) and exposure management platform. Its cloud-native platform continuously discovers, maps, and tests an organization's internet-exposed assets—domains, IPs, web apps, APIs, and cloud environments—to surface and validate critical exposures before attackers exploit them. The CyCognito API V1 is a REST API (API-key authenticated) that lets you query assets and issues, manage attack-surface scope, attribute assets to organizations, manage users and cloud connectors, run exports and executive reports, and verify the identity of scanner IPs. CyCognito is backed by Accel and Lightspeed Venture Partners.
finops:
- has_sources: true
  method: derived
  name: CyCognito Finops
  primary_unit: ''
  service_category: ''
  slug: cycognito-finops
  template: true
image: https://www.cycognito.com/images/social/banner-homepage-2400x1256-email.png
layout: provider
modified: '2026-10-06'
name: CyCognito
nav: Providers
network: true
overview: 'CyCognito publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 12 APIs, including Assets API, Audit Logs API, Cloud Connectors API, and 9 more. Tagged areas include Company, Cybersecurity, Attack Surface Management, Exposure Management, and Security.


  The CyCognito catalog on APIs.io includes 1 Spectral governance ruleset.


  CyCognito''s developer surface includes documentation, API reference, signup flow, pricing, engineering blog, authentication, and 33 more developer resources.'
plans:
- name: CyCognito Plans Pricing
  plan_count: 1
  slug: cycognito-plans-pricing
random_paper: 15
rules:
- authorship: generated
  effective_rule_count: 87
  extends:
  - spectral:oas
  name: CyCognito API Rules
  rule_count: 46
  severity_counts:
    error: 41
    hint: 0
    info: 1
    warn: 4
  slug: cycognito-rules
score:
  band: developing
  composite: 52.6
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
    base: 49.93
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 52.63
  coverage:
    artifact_dirs: 37
    catalog_earned: 49.5
    catalog_earned_first_party: 8.0
    catalog_gap: 65.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 76.6
    contract_governance: 31.8
    contract_quality: 47.9
    developer_ergonomics: 43.6
    discoverability: 73.2
    operational_transparency: 21.4
  previous_composite: 52.6
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 12
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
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
screenshot: https://apis.io/screenshots/cycognito/cycognito-2026-07-25T211040.png
security:
- kind: authentication
  name: CyCognito Authentication
  slug: cycognito-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: CyCognito Domain Security
  slug: cycognito-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: CyCognito Vulnerability Disclosure
  slug: cycognito-vulnerability-disclosure
  summary_line: Hackerone · contact published
- kind: trust-center
  name: CyCognito Trust Center
  slug: cycognito-trust-center
  summary_line: SOC 2 Type II, ISO/IEC 27001, GDPR
skill_count: 2
skills:
- name: Inventory and scope the CyCognito attack surface
  slug: cycognito-inventory-attack-surface
  url: https://artifacts.apis.io/cycognito/skills/cycognito-inventory-attack-surface.md
- name: Triage validated exposures with CyCognito
  slug: cycognito-triage-exposures
  url: https://artifacts.apis.io/cycognito/skills/cycognito-triage-exposures.md
slug: cycognito
tags:
- Company
- Cybersecurity
- Attack Surface Management
- Exposure Management
- Security
- Vulnerability Management
- Cloud Security
- API Security
website: https://www.cycognito.com/
---
