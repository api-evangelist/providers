---
access_model:
  confidence: low
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
  public: false
  source:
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
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: verified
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
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 30.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 21
  human_in_the_loop: 1
  name: Xbow Agentic Access
  operation_count: 40
  slug: xbow-agentic-access
  summary_line: 40 operations · 21 acting · 1 human-in-the-loop
api_count: 1
apis:
- baseURL: https://console.xbow.com/api/v1
  baseurl_source: declared
  description: Endpoints related to assessments for assets. All endpoints require an _organization_ API key.
  name: Xbow Assessments API
  phrasing_intents:
  - id: getApiV1AssessmentsByAssessmentId
    intent: Get an assessment
    question: What is the status of a specific assessment?
  - id: postApiV1AssessmentsByAssessmentIdCancel
    intent: Cancel an assessment
    question: How do I stop an assessment that is still running?
  - id: postApiV1AssessmentsByAssessmentIdPause
    intent: Pause an assessment
    question: Can I pause an assessment that is in progress?
  - id: postApiV1AssessmentsByAssessmentIdResume
    intent: Resume a paused assessment
    question: How do I get a paused assessment going again?
  - id: getApiV1AssetsByAssetIdAssessments
    intent: List assessments on an asset
    question: Which assessments have been run on a particular asset?
  - id: postApiV1AssetsByAssetIdAssessments
    intent: Request an assessment on an asset
    question: How do I queue a new assessment on an asset?
  phrasing_ops: 6
  slug: xbow-assessments-api
- baseURL: https://console.xbow.com/api/v1
  baseurl_source: declared
  description: Endpoints related to assets within an organization. All endpoints require an _organization_ API key.
  name: Xbow Assets API
  phrasing_intents:
  - id: getApiV1AssetsByAssetId
    intent: Get an asset
    question: How do I look up one web application asset by its ID?
  - id: putApiV1AssetsByAssetId
    intent: Update an asset
    question: How do I change the start URL or credentials of an existing asset?
  - id: getApiV1OrganizationsByOrganizationIdAssets
    intent: List an organization's assets
    question: Which web applications are in my organization?
  - id: postApiV1OrganizationsByOrganizationIdAssets
    intent: Create an asset
    question: How do I add a new web application to be assessed?
  phrasing_ops: 4
  slug: xbow-assets-api
- baseURL: https://console.xbow.com/api/v1
  baseurl_source: declared
  description: Endpoints for viewing and managing findings. All endpoints require an _organization_ API key.
  name: Xbow Findings API
  phrasing_intents:
  - id: getApiV1AssetsByAssetIdFindings
    intent: List findings for an asset
    question: What vulnerabilities have been found on a particular asset?
  - id: getApiV1FindingsByFindingId
    intent: Get a finding
    question: What are the details of one finding?
  - id: patchApiV1FindingsByFindingId
    intent: Update a finding's workflow metadata
    question: How do I record a ticket reference for a finding?
  - id: postApiV1FindingsByFindingIdVerifyFix
    intent: Request verification of a fix
    question: How do I confirm a vulnerability has been mitigated?
  phrasing_ops: 4
  slug: xbow-findings-api
- baseURL: https://console.xbow.com/api/v1
  baseurl_source: declared
  description: Endpoints related to Lightspeed assessment requests.
  name: Xbow Lightspeed API
  phrasing_intents:
  - id: postApiV1IntegrationsByIntegrationIdLightspeed
    intent: Request a Lightspeed assessment
    question: How do I request a Lightspeed assessment through an XBOW integration?
  phrasing_ops: 1
  slug: xbow-lightspeed-api
- baseURL: https://console.xbow.com/api/v1
  baseurl_source: declared
  description: Instance metadata endpoints.
  name: Xbow Meta API
  phrasing_intents:
  - id: getApiV1MetaAddresses
    intent: List XBOW public IPs to allowlist
    question: Which public IP addresses does XBOW traffic come from?
  - id: getApiV1MetaOpenapiJson
    intent: Get the OpenAPI spec for an API version
    question: Where is the OpenAPI specification for the API version I'm using?
  - id: getApiV1MetaWebhooksSigningKeys
    intent: Get webhook signing public keys
    question: What public keys can I use to verify XBOW webhook signatures?
  phrasing_ops: 3
  slug: xbow-meta-api
- baseURL: https://console.xbow.com/api/v1
  baseurl_source: declared
  description: Endpoints related to organizations and their management.
  name: Xbow Organizations API
  phrasing_intents:
  - id: getApiV1IntegrationsByIntegrationIdOrganizations
    intent: List an integration's organizations
    question: Which organizations exist for an integration?
  - id: postApiV1IntegrationsByIntegrationIdOrganizations
    intent: Create an organization for an integration
    question: How do I create an organization before setting up an asset?
  - id: deleteApiV1KeysByKeyId
    intent: Revoke an organization's API key
    question: How do I revoke an organization's API key?
  - id: getApiV1OrganizationsByOrganizationId
    intent: Get an organization
    question: What name and external ID does an organization have?
  - id: putApiV1OrganizationsByOrganizationId
    intent: Update an organization
    question: How do I rename an existing organization?
  - id: postApiV1OrganizationsByOrganizationIdKeys
    intent: Create an organization API key
    question: How do I generate a new API key for an organization?
  phrasing_ops: 6
  slug: xbow-organizations-api
- baseURL: https://console.xbow.com/api/v1
  baseurl_source: declared
  description: Endpoints for downloading and viewing reports. All endpoints require an _organization_ API key.
  name: Xbow Reports API
  phrasing_intents:
  - id: getApiV1AssetsByAssetIdReports
    intent: List an asset's report versions
    question: Which report versions exist for an asset?
  - id: getApiV1ReportsByReportId
    intent: Download a report as PDF
    question: How do I download a report as a PDF?
  - id: getApiV1ReportsByReportIdSummary
    intent: Get a report's summary
    question: What does a report contain, without downloading it?
  phrasing_ops: 3
  slug: xbow-reports-api
- baseURL: https://console.xbow.com/api/v1
  baseurl_source: declared
  description: 'Upload and manage files used in assessments, such as source code archives. All endpoints require an _organization_ API key. ## Upload flow Resources use a multipart S3 upload. The full flow is: 1. **C'
  name: Xbow Resources API
  phrasing_intents:
  - id: getApiV1OrganizationsByOrganizationIdResources
    intent: List an organization's resources
    question: Which source files has my organization uploaded for assessment?
  - id: postApiV1OrganizationsByOrganizationIdResources
    intent: Upload a resource file
    question: How do I upload a source file for an assessment?
  - id: deleteApiV1ResourcesByResourceId
    intent: Delete a resource
    question: How do I delete a resource I uploaded?
  - id: getApiV1ResourcesByResourceId
    intent: Get a resource
    question: What type and name does a particular resource have?
  - id: postApiV1ResourcesByResourceIdCommit
    intent: Commit a multipart resource upload
    question: How do I finalize a large file upload that was sent in parts?
  - id: postApiV1ResourcesByResourceIdParts
    intent: Get upload URLs for a multipart resource
    question: How do I upload a large file in parts?
  phrasing_ops: 6
  slug: xbow-resources-api
- baseURL: https://console.xbow.com/api/v1
  baseurl_source: declared
  description: Manage webhook subscriptions and receive event notifications. When creating an organization, you may provide an HTTPS webhook URL to receive events related to the organization's resources. We implemen
  name: Xbow Webhooks API
  phrasing_intents:
  - id: getApiV1OrganizationsByOrganizationIdWebhooks
    intent: List an organization's webhook subscriptions
    question: Which webhooks has my organization subscribed to?
  - id: postApiV1OrganizationsByOrganizationIdWebhooks
    intent: Subscribe an organization to events
    question: How do I send my organization's events to a webhook URL?
  - id: deleteApiV1WebhooksByWebhookId
    intent: Delete a webhook subscription
    question: How do I stop an organization's events from going to a webhook URL?
  - id: getApiV1WebhooksByWebhookId
    intent: Get a webhook subscription
    question: What URL and events does a specific webhook subscription have?
  - id: patchApiV1WebhooksByWebhookId
    intent: Update a webhook subscription
    question: Can I change the URL a webhook delivers to?
  - id: getApiV1WebhooksByWebhookIdDeliveries
    intent: List a webhook's delivery history
    question: Did my webhook receive the events I sent?
  - id: postApiV1WebhooksByWebhookIdPing
    intent: Ping a webhook to test it
    question: How do I test that a webhook URL is reachable?
  phrasing_ops: 7
  slug: xbow-webhooks-api
artifact_total: 31
asyncapis:
- description: ''
  name: Xbow Webhooks
  slug: xbow-webhooks
collections:
- collection_type: open
  name: XBOW Assessments API
  slug: open-xbow-assessments-api
- collection_type: open
  name: XBOW Assessments Assets API
  slug: open-xbow-assets-api
- collection_type: open
  name: XBOW Assessments Findings API
  slug: open-xbow-findings-api
- collection_type: open
  name: XBOW Assessments Lightspeed API
  slug: open-xbow-lightspeed-api
- collection_type: open
  name: XBOW Assessments Meta API
  slug: open-xbow-meta-api
- collection_type: open
  name: XBOW Assessments Organizations API
  slug: open-xbow-organizations-api
- collection_type: open
  name: XBOW Assessments Reports API
  slug: open-xbow-reports-api
- collection_type: open
  name: XBOW Assessments Resources API
  slug: open-xbow-resources-api
- collection_type: open
  name: XBOW Assessments Webhooks API
  slug: open-xbow-webhooks-api
common:
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/xbow/overview
- group: commercial
  href: https://artifacts.apis.io/xbow/plans/xbow-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/xbow-plans-pricing.yml
- group: other
  href: https://artifacts.apis.io/xbow/capabilities/xbow-capability-edges.yml
  title: Xbow Business Capability Map
  type: CapabilityMap
  url: capabilities/xbow-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/xbow/overlays/xbow-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/xbow-openapi-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/xbow/agentic-access/xbow-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/xbow-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/xbow/security/xbow-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/xbow-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/xbow/security/xbow-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/xbow-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/xbow/authentication/xbow-authentication.yml
  title: ''
  type: Authentication
  url: authentication/xbow-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://xbow.com
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.xbow.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.xbow.com/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.xbow.com/api/
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.xbow.com/console/get-started/introduction/
- group: operate
  title: ''
  type: Support
  url: mailto:support@xbow.com
- group: company
  title: ''
  type: Blog
  url: https://xbow.com/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/xbow-engineering
- group: commercial
  title: ''
  type: Pricing
  url: https://xbow.com/pricing
- group: start
  title: ''
  type: Login
  url: https://console.xbow.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://xbow.com/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://xbow.com/privacy-policy
- group: operate
  title: ''
  type: StatusPage
  url: https://status.xbow.com
- group: auth
  title: ''
  type: TrustCenter
  url: https://trust.xbow.com/
- group: auth
  title: ''
  type: Compliance
  url: https://docs.xbow.com/console/get-started/trust-and-safety/
- group: auth
  title: ''
  type: Security
  url: https://xbow.com/security-policy
- group: operate
  title: ''
  type: Deprecation
  url: https://docs.xbow.com/api/#description/version-lifecycle
- group: agent
  href: https://artifacts.apis.io/xbow/llms/xbow-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/xbow-llms.txt
- group: agent
  href: https://artifacts.apis.io/xbow/mcp/xbow-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/xbow-mcp.yml
- group: design
  href: https://artifacts.apis.io/xbow/asyncapi/xbow-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/xbow-webhooks.yml
- group: operate
  href: https://artifacts.apis.io/xbow/changelog/xbow-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/xbow-changelog.yml
- group: design
  href: https://artifacts.apis.io/xbow/conventions/xbow-conventions.yml
  title: ''
  type: Conventions
  url: conventions/xbow-conventions.yml
- group: design
  href: https://artifacts.apis.io/xbow/errors/xbow-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/xbow-problem-types.yml
- group: design
  href: https://artifacts.apis.io/xbow/lifecycle/xbow-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/xbow-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/xbow/conformance/xbow-conformance.yml
  title: ''
  type: Conformance
  url: conformance/xbow-conformance.yml
- group: design
  href: https://artifacts.apis.io/xbow/data-model/xbow-data-model.yml
  title: ''
  type: DataModel
  url: data-model/xbow-data-model.yml
- group: agent
  href: https://artifacts.apis.io/xbow/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: commercial
  href: https://artifacts.apis.io/xbow/terms/xbow-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/xbow-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/xbow/privacy/xbow-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/xbow-privacy-policy.yml
- group: operate
  href: https://artifacts.apis.io/xbow/deprecation/xbow-deprecation-policy.yml
  title: ''
  type: DeprecationSchedule
  url: deprecation/xbow-deprecation-policy.yml
- group: other
  href: https://artifacts.apis.io/xbow/compliance/xbow-compliance.yml
  title: ''
  type: Attestations
  url: compliance/xbow-compliance.yml
- group: other
  href: https://artifacts.apis.io/xbow/eligibility/xbow-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/xbow-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/xbow/ai-preferences/xbow-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/xbow-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/xbow/data-license/xbow-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/xbow-data-license.yml
created: '2026-07-17'
description: 'XBOW is an autonomous offensive security platform that uses AI to perform penetration testing with real exploit validation — it identifies vulnerabilities, chains them into attack paths, and proves exploitability before findings reach security teams. The XBOW API (public preview) exposes the full platform workflow: register assets, launch and manage assessments, fetch validated findings and reports, upload source-code resources for gray-box testing, and subscribe webhooks with Ed25519-signed deliveries. XBOW has ranked #1 on the HackerOne and Microsoft MSRC leaderboards and is used by 150+ security teams.'
finops:
- has_sources: true
  method: derived
  name: Xbow Finops
  primary_unit: ''
  service_category: ''
  slug: xbow-finops
  template: true
image: https://docs.xbow.com/xbow-logomark.svg
layout: provider
modified: '2026-07-21'
name: Xbow
nav: Providers
network: true
overview: 'Xbow publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 9 APIs, including Assessments API, Assets API, Findings API, and 6 more. Tagged areas include Security, Penetration Testing, Offensive Security, Artificial Intelligence, and Vulnerability Management.


  The Xbow catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Xbow''s developer surface includes authentication, documentation, API reference, getting-started guide, support, engineering blog, pricing, and 35 more developer resources.'
plans:
- name: Xbow Plans Pricing
  plan_count: 0
  slug: xbow-plans-pricing
random_paper: 8
rules:
- authorship: generated
  effective_rule_count: 98
  extends:
  - spectral:oas
  name: Xbow API Rules
  rule_count: 57
  severity_counts:
    error: 51
    hint: 0
    info: 1
    warn: 5
  slug: xbow-rules
score:
  band: strong
  composite: 61.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.7
      facet: regulatory
      mean: 15.1
      score: 33.1
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 59.41
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 61.4
  coverage:
    artifact_dirs: 41
    catalog_earned: 41.5
    catalog_earned_first_party: 0.0
    catalog_gap: 73.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 68.1
    contract_governance: 18.2
    contract_quality: 63.5
    developer_ergonomics: 58.7
    discoverability: 73.2
    operational_transparency: 66.7
  previous_composite: 61.4
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 9
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 33.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/xbow/xbow-2026-08-17T083001.png
security:
- kind: authentication
  name: Xbow Authentication
  slug: xbow-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Xbow Domain Security
  slug: xbow-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Xbow Vulnerability Disclosure
  slug: xbow-vulnerability-disclosure
  summary_line: contact published
- kind: trust-center
  name: Xbow Trust Center
  slug: xbow-trust-center
  summary_line: SOC 2 Type 1, SOC 2 Type 2, GDPR, HIPAA
skill_count: 4
skills:
- name: Sync XBOW findings into an external ticketing workflow
  slug: xbow-findings-workflow
  url: https://artifacts.apis.io/xbow/skills/xbow-findings-workflow.md
- name: Run an XBOW assessment and collect validated findings
  slug: xbow-run-assessment
  url: https://artifacts.apis.io/xbow/skills/xbow-run-assessment.md
- name: Upload source code to guide gray-box testing
  slug: xbow-upload-source-resource
  url: https://artifacts.apis.io/xbow/skills/xbow-upload-source-resource.md
- name: Subscribe to XBOW webhooks with verified signatures
  slug: xbow-webhook-subscription
  url: https://artifacts.apis.io/xbow/skills/xbow-webhook-subscription.md
slug: xbow
tags:
- Security
- Penetration Testing
- Offensive Security
- Artificial Intelligence
- Vulnerability Management
- Cybersecurity
- Application Security
website: https://xbow.com
---
