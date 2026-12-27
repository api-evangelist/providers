---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - plans
  - authentication
  - rate-limits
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
    error_semantics: verified
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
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
  score: 35.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 24
  human_in_the_loop: 4
  name: anecdotes Agentic Access
  operation_count: 61
  slug: anecdotes-agentic-access
  summary_line: 61 operations · 24 acting · 4 human-in-the-loop
api_count: 2
apis:
- description: 'A hosted Model Context Protocol proxy that exposes Anecdotes GRC domains - risk, control, evidence, policy, framework, uar, analysis, comments, requirement and semantic search - to any MCP-capable AI '
  name: Anecdotes MCP Proxy
  slug: anecdotes-mcp-proxy
- baseURL: https://api.anecdotes.ai
  baseurl_source: declared
  description: '**Analysis rules** evaluate evidence table rows for **gaps or warnings**; configure query, scoping, and alert levels, and read **execution results** per instance. [Analysis rules (product)](https://he'
  name: anecdotes Analysis Rules API
  phrasing_intents:
  - id: getAnalysisRules
    intent: List analysis rules
    question: What analysis rules are defined on my evidence in Anecdotes?
  - id: createAnalysisRule
    intent: Create a custom analysis rule
    question: How do I add a custom rule that checks my evidence?
  - id: getAnalysisRulesResults
    intent: Get analysis rules with their results
    question: Which of my analysis rules are passing or failing against evidence?
  phrasing_ops: 3
  slug: anecdotes-analysis-rules-api
- baseURL: https://api.anecdotes.ai
  baseurl_source: declared
  description: API key to JWT exchange and token management.
  name: anecdotes Authorization API
  phrasing_intents:
  - id: exchangeApiKeyFedramp
    intent: Exchange an API key for a FedRAMP JWT
    question: How do I turn my static API key into a token for the FedRAMP Trust Center APIs?
  - id: listFedrampTokens
    intent: List active FedRAMP access tokens
    question: Which FedRAMP access tokens are active right now?
  phrasing_ops: 2
  slug: anecdotes-authorization-api
- baseURL: https://api.anecdotes.ai
  baseurl_source: declared
  description: Create one or more **custom controls** in a framework.
  name: anecdotes Create Controls API
  phrasing_intents:
  - id: createCustomControl
    intent: Create a custom control in a framework
    question: How do I add my own control to a compliance framework?
  phrasing_ops: 1
  slug: anecdotes-create-controls-api
- baseURL: https://api.anecdotes.ai
  baseurl_source: declared
  description: 'Create custom **Evidence Collections**, **attach** JSON/CSV files to a collection, and upload **manual** evidence of any type. Customer-pushed evidence can also carry **IPE** (Information Produced by '
  name: anecdotes Create Evidence API
  phrasing_intents:
  - id: uploadManualEvidence
    intent: Upload a file as manual evidence
    question: How do I upload a document as evidence without an evidence collection?
  - id: createEvidenceCollection
    intent: Create an API evidence collection
    question: How do I set up a new evidence collection to push data into?
  - id: attachEvidenceToCollection
    intent: Add evidence data to a collection
    question: How do I push JSON or CSV evidence into an existing collection?
  - id: attachEvidenceIpe
    intent: Add or replace IPE on an evidence instance
    question: How do I record the query that produced an evidence instance (IPE)?
  phrasing_ops: 4
  slug: anecdotes-create-evidence-api
- baseURL: https://api.anecdotes.ai
  baseurl_source: declared
  description: '**Custom fields** extend platform resources (including **requirements**) with your own **dropdown**, **multi-select**, or **free-text** values. These endpoints manage the field **definitions** — creat'
  name: anecdotes Custom Fields API
  phrasing_intents:
  - id: getControlCustomFieldValues
    intent: Get all control custom field values
    question: What custom field values are set on my controls?
  - id: patchControlCustomField
    intent: Set a custom field value on a control
    question: How do I fill in a custom field on a specific control?
  - id: listCustomFields
    intent: List custom field definitions
    question: Which custom fields have been defined in my tenant?
  - id: createCustomField
    intent: Define a new custom field
    question: How do I add a new custom field to requirements?
  - id: getCustomField
    intent: Get one custom field definition
    question: What are the allowed option values for a custom field?
  phrasing_ops: 5
  slug: anecdotes-custom-fields-api
- baseURL: https://api.anecdotes.ai
  baseurl_source: declared
  description: Download **raw** evidence payloads, processed **evidence tables**, combined full-or-raw streams, and latest binary payloads.
  name: anecdotes Download Evidence API
  phrasing_intents:
  - id: getLatestRawData
    intent: Get raw data of the latest evidence run
    question: How do I get the most recent raw data collected for an evidence item?
  - id: downloadRawData
    intent: Download an evidence instance's raw file
    question: How do I download the raw evidence payload as a file?
  - id: getEvidenceFullData
    intent: Get the processed evidence preview table
    question: How do I see the processed preview table for an evidence instance?
  - id: getEvidenceFullDataOrRaw
    intent: Get full data, falling back to raw
    question: What if an evidence instance has no processed table, can I still get its data?
  - id: getEvidenceRaw
    intent: Get an evidence instance's raw data file
    question: Where do I get the raw data file returned for one evidence instance?
  phrasing_ops: 5
  slug: anecdotes-download-evidence-api
- baseURL: https://api.anecdotes.ai
  baseurl_source: declared
  description: '**Findings** record compliance gaps and issues, including links to controls, evidence, and policies.'
  name: anecdotes Findings API
  phrasing_intents:
  - id: listFindings
    intent: List compliance findings
    question: What compliance findings are open in my account?
  - id: createFinding
    intent: Create a compliance finding
    question: How do I log a new finding from an audit?
  - id: deleteFindings
    intent: Delete findings
    question: How do I remove several findings at once?
  - id: getFindingById
    intent: Get a finding
    question: How do I look up the details of one finding?
  - id: patchFinding
    intent: Update a finding's status
    question: How do I mark a finding as resolved?
  phrasing_ops: 5
  slug: anecdotes-findings-api
- baseURL: https://api.anecdotes.ai
  baseurl_source: declared
  description: 'A **framework** in anecdotes is a compliance program built from a formally written standard or regulation (e.g. ISO/IEC 27001, SOC 2, HIPAA, CSA STAR). It is organized into **control categories** and '
  name: anecdotes Framework API
  phrasing_intents:
  - id: getFrameworks
    intent: List compliance frameworks
    question: Which compliance frameworks are set up in my Anecdotes environment?
  - id: exportFramework
    intent: Export a framework with its controls
    question: How do I export a framework and all its controls?
  phrasing_ops: 2
  slug: anecdotes-framework-api
- baseURL: https://api.anecdotes.ai
  baseurl_source: declared
  description: Authorization package, KSI and evidence endpoints. Require an approved FedRAMP user JWT.
  name: anecdotes Gated API
  phrasing_intents:
  - id: getAuthorizationPackage
    intent: Get the FedRAMP authorization package
    question: How do I see the overall FedRAMP compliance posture with all KSIs?
  - id: getKsi
    intent: Get a Key Security Indicator
    question: How do I look up one Key Security Indicator by its code?
  - id: getFedrampEvidence
    intent: Get a FedRAMP evidence artifact
    question: How do I retrieve a specific FedRAMP evidence artifact?
  - id: getFedrampEvidenceHistory
    intent: List a FedRAMP evidence artifact's history
    question: When was a FedRAMP evidence artifact collected over time?
  phrasing_ops: 4
  slug: anecdotes-gated-api
- baseURL: https://api.anecdotes.ai
  baseurl_source: declared
  description: '**Policy Manager** allows you to create, edit, and manage policies for your organization. List customer-owned policies, library templates, policy versions, and configure approval cycles.'
  name: anecdotes Policy Manager API
  phrasing_intents:
  - id: listPolicyCustomerPolicies
    intent: List my organization's policies
    question: Which custom policies has my organization created?
  - id: listPolicyLibraryPolicies
    intent: Browse the policy template library
    question: What ready-made policy templates are available to adopt?
  - id: deletePolicies
    intent: Delete customer policies
    question: How do I delete several of my policies at once?
  - id: updatePolicySettings
    intent: Set a policy approval cycle
    question: How do I set reviewers and approvers for policies?
  - id: patchPolicyRelatedEvidence
    intent: Replace a policy's document
    question: How do I swap in a new document for an existing policy?
  - id: createPolicies
    intent: Create policies from evidence
    question: How do I create new policies from uploaded documents?
  - id: listPolicyVersions
    intent: List a policy's version history
    question: How do I see earlier versions of a policy?
  phrasing_ops: 7
  slug: anecdotes-policy-manager-api
- baseURL: https://api.anecdotes.ai
  baseurl_source: declared
  description: Public Trust Center information. No authentication required.
  name: anecdotes Public API
  phrasing_intents:
  - id: requestFedrampAccess
    intent: Request access to the FedRAMP Trust Center
    question: How do I request access to a FedRAMP Trust Center?
  - id: getPublicInfo
    intent: Get public Trust Center information
    question: What public information does a Trust Center share without access?
  phrasing_ops: 2
  slug: anecdotes-public-api
- baseURL: https://api.anecdotes.ai
  baseurl_source: declared
  description: List all controls or fetch by framework or id.
  name: anecdotes Read Controls API
  phrasing_intents:
  - id: listControls
    intent: List all controls
    question: What controls apply across my whole tenant?
  - id: getControlsByFramework
    intent: List controls in a framework
    question: Which controls belong to a given framework?
  - id: getControlsByIds
    intent: Look up several controls by id
    question: How do I fetch a handful of controls by id without listing everything?
  - id: getControlById
    intent: Get a control
    question: How do I view the details of one control?
  phrasing_ops: 4
  slug: anecdotes-read-controls-api
- baseURL: https://api.anecdotes.ai
  baseurl_source: declared
  description: List and retrieve **evidence definitions**, **instance metadata**, and multi-instance **run history**.
  name: anecdotes Read Evidence Metadata API
  phrasing_intents:
  - id: getEvidence
    intent: List all evidence metadata
    question: What evidence items exist in my Anecdotes account?
  - id: getAnEvidence
    intent: Get one evidence item's metadata
    question: How do I see the metadata for a specific evidence item?
  - id: getCollectionMultiHistory
    intent: List an evidence item's collection runs
    question: How often has an evidence item been collected?
  phrasing_ops: 3
  slug: anecdotes-read-evidence-metadata-api
- baseURL: https://api.anecdotes.ai
  baseurl_source: declared
  description: '**Requirements** tie **controls** to expected **evidence** and framework scoping. These endpoints cover listing customer requirements, simple **create / read / update / delete** for a single requireme'
  name: anecdotes Requirements API
  phrasing_intents:
  - id: listRequirements
    intent: List requirements
    question: What requirements are defined in my tenant?
  - id: createRequirement
    intent: Create a custom requirement
    question: How do I add my own requirement and link it to frameworks?
  - id: getRequirementById
    intent: Get a requirement
    question: How do I see one requirement's details?
  - id: deleteRequirement
    intent: Delete a requirement
    question: How do I remove a requirement I no longer need?
  - id: updateRequirement
    intent: Update a requirement
    question: How do I edit an existing requirement's description or category?
  - id: setRequirementCustomFieldValue
    intent: Set a custom field on a requirement
    question: How do I fill in a custom field on a requirement?
  - id: listRequirementCustomFieldValues
    intent: Get all requirement custom field values
    question: What custom field values are set across my requirements?
  phrasing_ops: 7
  slug: anecdotes-requirements-api
- baseURL: https://api.anecdotes.ai
  baseurl_source: declared
  description: '**Risks** live in **risk registers** in Risk Manager: inherent/residual dimensions, treatment, custom fields, and links to evidence. **API:** create, list (full), get, update. [Risk Manager](https://h'
  name: anecdotes Risk API
  phrasing_intents:
  - id: createRisk
    intent: Create a risk
    question: How do I add a new risk to my risk register?
  - id: getRisks
    intent: List risks
    question: What risks are in my risk register?
  - id: getRisk
    intent: Get a risk
    question: How do I look up a single risk?
  - id: updateRisk
    intent: Update a risk
    question: How do I change a risk's residual level or owners?
  phrasing_ops: 4
  slug: anecdotes-risk-api
- baseURL: https://api.anecdotes.ai
  baseurl_source: declared
  description: 'Exchange your **API key** for a **short-lived JWT** (1 hour). Send the JWT as `Authorization: Bearer <token>` on all subsequent requests.'
  name: anecdotes Token API
  phrasing_intents:
  - id: exchangeApiKey
    intent: Exchange an API key for a JWT
    question: How do I get a JWT to call the Anecdotes API?
  phrasing_ops: 1
  slug: anecdotes-token-api
- baseURL: https://api.anecdotes.ai
  baseurl_source: declared
  description: Update or delete a **custom control**'s name, description, category, and implementation.
  name: anecdotes Update Control Metadata API
  phrasing_intents:
  - id: updateCustomControl
    intent: Update a custom control
    question: How do I rename or re-describe a custom control?
  - id: deleteCustomControl
    intent: Delete a custom control
    question: How do I permanently remove a custom control?
  phrasing_ops: 2
  slug: anecdotes-update-control-metadata-api
artifact_total: 39
asyncapis:
- description: ''
  name: Anecdotes Playbooks Webhooks
  slug: anecdotes-playbooks-webhooks
collections:
- collection_type: postman
  name: FedRAMP 20x API
  slug: postman-anecdotes-fedramp-20x
- collection_type: open
  name: Anecdotes FedRAMP 20x Trust Center API
  slug: open-anecdotes-fedramp-20x
- collection_type: open
  name: Anecdotes API
  slug: open-anecdotes-grc-openapi-original
- collection_type: open
  name: Anecdotes API
  slug: open-anecdotes-grc
common:
- group: commercial
  href: https://artifacts.apis.io/anecdotes/plans/anecdotes-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/anecdotes-plans-pricing.yml
- group: other
  href: https://artifacts.apis.io/anecdotes/capabilities/anecdotes-capability-edges.yml
  title: anecdotes Business Capability Map
  type: CapabilityMap
  url: capabilities/anecdotes-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/anecdotes/agentic-access/anecdotes-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/anecdotes-agentic-access.yml
- group: company
  title: ''
  type: Website
  url: https://www.anecdotes.ai/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://help.anecdotes.ai/technical-setup/api
- group: docs
  title: ''
  type: Documentation
  url: https://help.anecdotes.ai/
- group: docs
  title: ''
  type: APIReference
  url: https://help.anecdotes.ai/api/overview
- group: start
  title: ''
  type: GettingStarted
  url: https://help.anecdotes.ai/technical-setup/api/using-the-anecdotes-api
- group: operate
  title: ''
  type: Support
  url: https://help.anecdotes.ai/
- group: company
  title: ''
  type: Blog
  url: https://www.anecdotes.ai/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/anecdotes-ai
- group: commercial
  title: ''
  type: Pricing
  url: https://www.anecdotes.ai/pricing
- group: start
  title: ''
  type: SignUp
  url: https://www.anecdotes.ai/get-started
- group: start
  title: ''
  type: Login
  url: https://platform.anecdotes.ai/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.anecdotes.ai/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.anecdotes.ai/privacy-policy
- group: build
  href: https://artifacts.apis.io/anecdotes/postman/anecdotes-fedramp-20x.postman_collection.json
  title: ''
  type: Postman
  url: postman/anecdotes-fedramp-20x.postman_collection.json
- group: agent
  href: https://artifacts.apis.io/anecdotes/llms/anecdotes-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/anecdotes-llms.txt
- group: build
  href: https://artifacts.apis.io/anecdotes/packages/anecdotes-packages.yml
  title: ''
  type: Packages
  url: packages/anecdotes-packages.yml
- group: build
  href: https://artifacts.apis.io/anecdotes/packages/anecdotes-packages.yml
  title: ''
  type: SDKs
  url: packages/anecdotes-packages.yml
- group: auth
  href: https://artifacts.apis.io/anecdotes/authentication/anecdotes-authentication.yml
  title: ''
  type: Authentication
  url: authentication/anecdotes-authentication.yml
- group: design
  href: https://artifacts.apis.io/anecdotes/conventions/anecdotes-conventions.yml
  title: ''
  type: Conventions
  url: conventions/anecdotes-conventions.yml
- group: operate
  href: https://artifacts.apis.io/anecdotes/rate-limits/anecdotes-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/anecdotes-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/anecdotes/errors/anecdotes-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/anecdotes-problem-types.yml
- group: design
  href: https://artifacts.apis.io/anecdotes/lifecycle/anecdotes-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/anecdotes-lifecycle.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.anecdotes.ai/
- group: operate
  href: https://artifacts.apis.io/anecdotes/changelog/anecdotes-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/anecdotes-changelog.yml
- group: design
  href: https://artifacts.apis.io/anecdotes/data-model/anecdotes-data-model.yml
  title: ''
  type: DataModel
  url: data-model/anecdotes-data-model.yml
- group: design
  href: https://artifacts.apis.io/anecdotes/conformance/anecdotes-conformance.yml
  title: ''
  type: Conformance
  url: conformance/anecdotes-conformance.yml
- group: auth
  title: ''
  type: Compliance
  url: https://www.anecdotes.ai/trust
- group: auth
  href: https://artifacts.apis.io/anecdotes/security/anecdotes-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/anecdotes-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/anecdotes/security/anecdotes-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/anecdotes-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/anecdotes/security/anecdotes-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/anecdotes-vulnerability-disclosure.yml
- group: auth
  title: ''
  type: Security
  url: https://www.anecdotes.ai/trust
- group: design
  href: https://artifacts.apis.io/anecdotes/asyncapi/anecdotes-playbooks-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/anecdotes-playbooks-webhooks.yml
- group: agent
  href: https://artifacts.apis.io/anecdotes/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: other
  href: https://artifacts.apis.io/anecdotes/overlays/anecdotes-grc-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/anecdotes-grc-overlay.yaml
- group: build
  href: https://artifacts.apis.io/anecdotes/examples/anecdotes-examples.yml
  title: ''
  type: Examples
  url: examples/anecdotes-examples.yml
- group: commercial
  href: https://artifacts.apis.io/anecdotes/terms/anecdotes-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/anecdotes-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/anecdotes/privacy/anecdotes-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/anecdotes-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/anecdotes/compliance/anecdotes-compliance.yml
  title: ''
  type: Attestations
  url: compliance/anecdotes-compliance.yml
- group: other
  href: https://artifacts.apis.io/anecdotes/eligibility/anecdotes-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/anecdotes-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/anecdotes/ai-preferences/anecdotes-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/anecdotes-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/anecdotes/data-license/anecdotes-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/anecdotes-data-license.yml
created: '2026-07-31'
description: anecdotes is an enterprise Governance, Risk and Compliance (GRC) platform, founded in 2020 and headquartered in Tel Aviv, that pairs a GRC data engine with AI agents to replace point-in-time audit cycles with continuous, evidence-backed compliance. Its Compliance OS collects evidence automatically from 230+ pre-built plugins into 1,000+ predefined artifacts, maps that evidence across 60+ frameworks at once, and drives core applications for controls, requirements, risk, policy management, findings and user access review. Developers reach the platform through a documented REST API at api.anecdotes.ai (API key exchanged for a short-lived JWT), a hosted MCP Proxy at mcp.anecdotes.ai that exposes GRC domains as agent tools, a FedRAMP 20x Trust Center API with genuinely public endpoints, SAML SSO and SCIM provisioning, and outbound event webhooks driven by Playbooks.
finops:
- has_sources: true
  method: derived
  name: anecdotes Finops
  primary_unit: ''
  service_category: ''
  slug: anecdotes-finops
  template: true
image: https://kinlane-productions2.s3.amazonaws.com/api-evangelist-site/companies/anecdotes.jpg
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.anecdotes.ai over HTTP.
  name: anecdotes MCP Server
  slug: anecdotes
modified: '2026-07-31'
name: anecdotes
nav: Providers
network: true
overview: 'anecdotes publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 18 APIs, including Analysis Rules API, Authorization API, Create Controls API, and 15 more. Tagged areas include Company, Compliance, Governance, Risk Management, and Security.


  The anecdotes catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  anecdotes'' developer surface includes documentation, API reference, getting-started guide, support, engineering blog, pricing, signup flow, and 37 more developer resources.'
plans:
- name: anecdotes Plans Pricing
  plan_count: 1
  slug: anecdotes-plans-pricing
random_paper: 30
rate_limits:
- limit_count: 1
  name: anecdotes Rate Limits
  slug: anecdotes-rate-limits
rules:
- authorship: generated
  effective_rule_count: 109
  extends:
  - spectral:oas
  name: anecdotes API Rules
  rule_count: 68
  severity_counts:
    error: 52
    hint: 0
    info: 2
    warn: 14
  slug: anecdotes-rules
score:
  band: strong
  composite: 63.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.85
      facet: regulatory
      mean: 15.1
      score: 34.1
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 61.8
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 63.95
  coverage:
    artifact_dirs: 42
    catalog_earned: 57.5
    catalog_earned_first_party: 16.0
    catalog_gap: 57.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 76.6
    contract_governance: 31.8
    contract_quality: 64.7
    developer_ergonomics: 50.1
    discoverability: 75.0
    operational_transparency: 69.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - israel
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - mena
    - middle-east
  previous_composite: 63.9
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 17
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 34.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/anecdotes/anecdotes-2026-08-07T161404.png
security:
- kind: authentication
  name: anecdotes Authentication
  slug: anecdotes-authentication
  summary_line: apiKey/http · 2 schemes
- kind: domain-security
  name: anecdotes Domain Security
  slug: anecdotes-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: anecdotes Vulnerability Disclosure
  slug: anecdotes-vulnerability-disclosure
  summary_line: Hackerone · contact published
- kind: trust-center
  name: anecdotes Trust Center
  slug: anecdotes-trust-center
  summary_line: SOC 1, SOC 2, ISO 27001, ISO 27701, ISO 27032, ISO 42001, GDPR
skill_count: 6
skills:
- name: Authenticate against the Anecdotes API
  slug: anecdotes-authenticate
  url: https://artifacts.apis.io/anecdotes/skills/anecdotes-authenticate.md
- name: Triage compliance gaps from evidence analysis
  slug: anecdotes-evidence-analysis-triage
  url: https://artifacts.apis.io/anecdotes/skills/anecdotes-evidence-analysis-triage.md
- name: Export framework and control posture
  slug: anecdotes-export-framework-posture
  url: https://artifacts.apis.io/anecdotes/skills/anecdotes-export-framework-posture.md
- name: Read the Anecdotes FedRAMP 20x trust package
  slug: anecdotes-fedramp-trust-package
  url: https://artifacts.apis.io/anecdotes/skills/anecdotes-fedramp-trust-package.md
- name: Push custom evidence into Anecdotes
  slug: anecdotes-push-custom-evidence
  url: https://artifacts.apis.io/anecdotes/skills/anecdotes-push-custom-evidence.md
- name: Sync a risk register with Anecdotes
  slug: anecdotes-risk-register-sync
  url: https://artifacts.apis.io/anecdotes/skills/anecdotes-risk-register-sync.md
slug: anecdotes
tags:
- Company
- Compliance
- Governance
- Risk Management
- Security
- GRC
- Audit
- Evidence
- Continuous Compliance
- FedRAMP
- Artificial Intelligence
- Agents
website: https://www.anecdotes.ai/
---
