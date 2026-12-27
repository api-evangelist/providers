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
  - scopes
  - rate-limits
  - security
  - sandbox
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: verified
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: true
    oss_license_coverage: na
    pagination_ratio: paginated
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 69.0
  scored_at: '2026-12-26'
api_count: 2
apis:
- baseURL: https://medblocks.com
  baseurl_source: contract
  description: Verify a training certificate issued by Medblocks.
  name: Medblocks Certificates API
  phrasing_intents:
  - id: getCertificate
    intent: Verify a training certificate
    question: Is this certificate genuine?
  phrasing_ops: 1
  slug: medblocks-certificates-api
- baseURL: https://app.medblocks.com
  baseurl_source: declared
  description: The Connections API from Medblocks — 2 operation(s) for connections.
  name: Medblocks Connections API
  phrasing_intents:
  - id: api.getFhirSource
    intent: Look up an EHR connection by ID
    question: Can I look up one EHR connection by its fhirsrc_ id?
  - id: api.listFhirSources
    intent: Search the catalog of EHR connections
    question: Which EHRs are registered in the catalog?
  phrasing_ops: 2
  slug: medblocks-connections-api
- baseURL: https://app.medblocks.com
  baseurl_source: declared
  description: The Events API from Medblocks — 1 operation(s) for events.
  name: Medblocks Events API
  phrasing_intents:
  - id: api.redeliverWebhookEvent
    intent: Redeliver a webhook event
    question: How do I resend a webhook event that failed to deliver?
  phrasing_ops: 1
  slug: medblocks-events-api
- baseURL: https://medblocks.com
  baseurl_source: contract
  description: Machine-readable indexes of site content.
  name: Medblocks Feeds API
  phrasing_intents:
  - id: getBlogFeed
    intent: Read the Medblocks blog RSS feed
    question: Where is the RSS feed of the Medblocks blog?
  - id: getSitemapIndex
    intent: Get the site map index
    question: Where is the sitemap index for medblocks.com?
  phrasing_ops: 2
  slug: medblocks-feeds-api
- baseURL: https://app.medblocks.com
  baseurl_source: declared
  conformant_ops: 1
  description: The Health API from Medblocks — 1 operation(s) for health.
  name: Medblocks Health API
  phrasing_intents:
  - id: api.health
    intent: Check the API is reachable
    question: Is the Medblocks health API up and responding?
  phrasing_ops: 1
  slug: medblocks-health-api
- baseURL: https://app.medblocks.com
  baseurl_source: declared
  description: The Launch Contexts API from Medblocks — 1 operation(s) for launch contexts.
  name: Medblocks Launch Contexts API
  phrasing_intents:
  - id: api.retrieveLaunchContext
    intent: Resolve an EHR launch context handle
    question: How do I turn an mb_launch handle into the patient and EHR a patient session launched in?
  phrasing_ops: 1
  slug: medblocks-launch-contexts-api
- baseURL: https://app.medblocks.com
  baseurl_source: declared
  description: The Patient Sessions API from Medblocks — 2 operation(s) for patient sessions.
  name: Medblocks Patient Sessions API
  phrasing_intents:
  - id: api.initPatientSession
    intent: Start a patient session to connect records
    question: How do I get a patient to connect their EHR records through Medblocks?
  - id: api.retrievePatientSession
    intent: Check a patient session's status
    question: Has the patient finished connecting their records yet?
  phrasing_ops: 2
  slug: medblocks-patient-sessions-api
- baseURL: https://app.medblocks.com
  baseurl_source: declared
  description: The Patients API from Medblocks — 5 operation(s) for patients.
  name: Medblocks Patients API
  phrasing_intents:
  - id: api.createPatient
    intent: Create a patient
    question: How do I add a patient to Medblocks with their own patient_id?
  - id: api.listPatients
    intent: List patients
    question: Which patients have we added to Medblocks?
  - id: api.getPatient
    intent: Retrieve a patient
    question: What details are stored for one patient?
  - id: api.updatePatient
    intent: Update a patient
    question: How do I change a patient's email?
  - id: api.deletePatient
    intent: Delete a patient and their connections
    question: How do I permanently delete a patient and all their connections?
  - id: api.disconnectPatientConnection
    intent: Revoke access to one EHR connection
    question: How do I revoke our access to a patient's connection to an EHR?
  - id: api.listPatientSessionsForPatient
    intent: List a patient's sessions
    question: Which sessions has a patient had?
  - id: api.getPatientRecords
    intent: Get a patient's FHIR records
    question: What FHIR records are stored for a patient?
  phrasing_ops: 8
  slug: medblocks-patients-api
- baseURL: https://app.medblocks.com
  baseurl_source: declared
  description: The Webhooks API from Medblocks — 4 operation(s) for webhooks.
  name: Medblocks Webhooks API
  phrasing_intents:
  - id: api.createWebhook
    intent: Register a webhook endpoint
    question: How do I receive signed event deliveries at my own HTTPS endpoint?
  - id: api.listWebhooks
    intent: List webhook endpoints
    question: Which webhook endpoints are registered for my organization?
  - id: api.getWebhook
    intent: Retrieve a webhook endpoint
    question: What URL and events does a particular webhook endpoint subscribe to?
  - id: api.updateWebhook
    intent: Update a webhook endpoint
    question: Can I change the URL a webhook endpoint delivers to?
  - id: api.deleteWebhook
    intent: Delete a webhook endpoint
    question: How do I permanently remove a webhook endpoint and its delivery history?
  - id: api.rotateWebhookSecret
    intent: Rotate a webhook endpoint's signing secret
    question: How do I invalidate an old webhook signing secret and get a new one?
  - id: api.listWebhookEvents
    intent: List recent deliveries to a webhook
    question: Which events has a webhook endpoint received recently?
  phrasing_ops: 7
  slug: medblocks-webhooks-api
artifact_total: 20
asyncapis:
- description: ''
  name: Medblocks Webhooks
  slug: medblocks-webhooks
common:
- group: company
  title: ''
  type: BlogRSS
  url: https://medblocks.com/rss.xml
- group: other
  href: https://artifacts.apis.io/medblocks/capabilities/medblocks-capability-edges.yml
  title: Medblocks Business Capability Map
  type: CapabilityMap
  url: capabilities/medblocks-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/medblocks/overlays/medblocks-platform-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/medblocks-platform-overlay.yaml
- group: other
  href: https://artifacts.apis.io/medblocks/overlays/medblocks-public-site-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/medblocks-public-site-overlay.yaml
- group: auth
  href: https://artifacts.apis.io/medblocks/security/medblocks-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/medblocks-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/medblocks/authentication/medblocks-authentication.yml
  title: ''
  type: Authentication
  url: authentication/medblocks-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://medblocks.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://medblocks.com/docs
- group: docs
  title: ''
  type: Documentation
  url: https://medblocks.com/docs
- group: docs
  title: ''
  type: APIReference
  url: https://medblocks.com/docs/reference/api
- group: start
  title: ''
  type: GettingStarted
  url: https://medblocks.com/docs/quickstarts
- group: operate
  title: ''
  type: Support
  url: https://medblocks.com/contact
- group: operate
  title: ''
  type: Community
  url: https://medblocks.com/community
- group: company
  title: ''
  type: Blog
  url: https://medblocks.com/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/medblocks
- group: commercial
  title: ''
  type: Pricing
  url: https://medblocks.com/docs/billing
- group: start
  title: ''
  type: SignUp
  url: https://app.medblocks.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://medblocks.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://medblocks.com/privacy-policy
- group: build
  href: https://artifacts.apis.io/medblocks/packages/medblocks-packages.yml
  title: ''
  type: Packages
  url: packages/medblocks-packages.yml
- group: build
  href: https://artifacts.apis.io/medblocks/packages/medblocks-packages.yml
  title: ''
  type: SDKs
  url: packages/medblocks-packages.yml
- group: agent
  href: https://artifacts.apis.io/medblocks/well-known/medblocks-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/medblocks-well-known.yml
- group: other
  href: https://artifacts.apis.io/medblocks/well-known/medblocks-api-catalog.json
  title: ''
  type: APICatalog
  url: well-known/medblocks-api-catalog.json
- group: agent
  href: https://artifacts.apis.io/medblocks/mcp/medblocks-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/medblocks-mcp.yml
- group: build
  href: https://artifacts.apis.io/medblocks/mcp/medblocks-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/medblocks-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/medblocks/llms/medblocks-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/medblocks-llms.txt
- group: agent
  href: https://artifacts.apis.io/medblocks/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/medblocks/conformance/medblocks-conformance.yml
  title: ''
  type: Conformance
  url: conformance/medblocks-conformance.yml
- group: auth
  href: https://artifacts.apis.io/medblocks/conformance/medblocks-conformance.yml
  title: ''
  type: Compliance
  url: conformance/medblocks-conformance.yml
- group: design
  href: https://artifacts.apis.io/medblocks/errors/medblocks-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/medblocks-problem-types.yml
- group: design
  href: https://artifacts.apis.io/medblocks/lifecycle/medblocks-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/medblocks-lifecycle.yml
- group: auth
  href: https://artifacts.apis.io/medblocks/scopes/medblocks-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/medblocks-scopes.yml
- group: design
  href: https://artifacts.apis.io/medblocks/conventions/medblocks-conventions.yml
  title: ''
  type: Conventions
  url: conventions/medblocks-conventions.yml
- group: operate
  href: https://artifacts.apis.io/medblocks/changelog/medblocks-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/medblocks-changelog.yml
- group: start
  href: https://artifacts.apis.io/medblocks/sandbox/medblocks-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/medblocks-sandbox.yml
- group: design
  href: https://artifacts.apis.io/medblocks/components/medblocks-components.yml
  title: ''
  type: Components
  url: components/medblocks-components.yml
- group: design
  href: https://artifacts.apis.io/medblocks/data-model/medblocks-data-model.yml
  title: ''
  type: DataModel
  url: data-model/medblocks-data-model.yml
- group: design
  href: https://artifacts.apis.io/medblocks/asyncapi/medblocks-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/medblocks-webhooks.yml
- group: commercial
  href: https://artifacts.apis.io/medblocks/plans/medblocks-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/medblocks-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/medblocks/rate-limits/medblocks-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/medblocks-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/medblocks/terms/medblocks-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/medblocks-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/medblocks/privacy/medblocks-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/medblocks-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/medblocks/eligibility/medblocks-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/medblocks-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/medblocks/ai-preferences/medblocks-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/medblocks-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/medblocks/data-license/medblocks-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/medblocks-data-license.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/medblocks/skills
created: '2026-09-02'
description: Medblocks is a health-data integration platform that gives applications a single API for a patient's longitudinal health record. Its Medblocks Platform API brokers patient-mediated connections to EHRs, payers and health information networks (Epic, Cerner/Oracle Health, athenahealth, eClinicalWorks, Meditech, CMS Blue Button, UnitedHealthcare and wearables), normalizes what comes back into FHIR R4, and delivers it through cursor-paginated record reads, signed webhooks, and export destinations such as a customer FHIR server or S3. It also ships clinician-workflow surfaces (SMART App Launch, CDS Hooks), backend/bulk services, a hosted Model Context Protocol server for AI assistants, a TypeScript SDK, and the open-source medblocks-ui web-component library and openFHIR openEHR-to-FHIR mapping engine. Founded by Sidharth Ramesh, Medblocks also runs FHIR and openEHR training bootcamps.
finops:
- has_sources: true
  method: derived
  name: Medblocks Finops
  primary_unit: workspace
  service_category: ''
  slug: medblocks-finops
  template: false
image: https://medblocks.com/_astro/f266b99b-2c21-44ba-b819-c3911c15a61b.CZlakJ61_1CWv2n.jpeg
layout: provider
mcp_servers:
- description: 'Hosted, remote MCP server that gives an AI assistant access to a Medblocks Platform workspace: orient in the workspace, search health systems, start a patient-portal connection session, read the FHIR '
  name: Medblocks MCP Server
  slug: medblocks-platform
modified: '2026-10-06'
name: Medblocks
nav: Providers
network: true
overview: 'Medblocks publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 9 APIs, including Certificates API, Connections API, Events API, and 6 more. Tagged areas include Health, Healthcare, FHIR, openEHR, and Interoperability.


  The Medblocks catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Medblocks'' developer surface includes authentication, documentation, API reference, getting-started guide, support, engineering blog, pricing, and 39 more developer resources.'
plans:
- name: Medblocks Plans Pricing
  plan_count: 2
  slug: medblocks-plans-pricing
- name: Medblocks Price Estimates
  plan_count: 0
  slug: medblocks-price-estimates
random_paper: 28
rate_limits:
- limit_count: 1
  name: Medblocks Rate Limits
  slug: medblocks-rate-limits
rules:
- authorship: generated
  effective_rule_count: 101
  extends:
  - spectral:oas
  name: Medblocks API Rules
  rule_count: 60
  severity_counts:
    error: 50
    hint: 0
    info: 4
    warn: 6
  slug: medblocks-rules
scopes:
- name: Medblocks Scopes
  scope_count: 10
  slug: medblocks-scopes
  summary_line: 10 scopes
score:
  band: exemplar
  composite: 66.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.92
      facet: regulatory
      mean: 12.1
      score: 38.2
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 63.65
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 66.86
  coverage:
    artifact_dirs: 41
    catalog_earned: 60.5
    catalog_earned_first_party: 16.0
    catalog_gap: 54.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 70.2
    contract_governance: 31.8
    contract_quality: 64.3
    developer_ergonomics: 76.7
    discoverability: 85.0
    operational_transparency: 45.2
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 66.9
  provenance:
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 22.2
      total: 9
    mcp: first-party
    skills: first-party
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    - jurisdiction: US
      standard: carin-blue-button
    - jurisdiction: US
      standard: hipaa
    jurisdictions_satisfied: 2
    matched_via: tags
    regime: Health
    regime_id: health
    score: 38.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/medblocks/medblocks-2026-10-11T110907.png
security:
- kind: authentication
  name: Medblocks Authentication
  slug: medblocks-authentication
  summary_line: http/oauth2/openIdConnect · 3 schemes
- kind: domain-security
  name: Medblocks Domain Security
  slug: medblocks-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 1
skills:
- name: medblocks
  slug: medblocks-skill
  url: https://artifacts.apis.io/medblocks/skills/medblocks-skill.md
slug: medblocks
tags:
- Health
- Healthcare
- FHIR
- openEHR
- Interoperability
- Electronic Health Records
- Patient Access
- Health Data
- SMART on FHIR
- Webhook
- MCP
- Company
website: https://medblocks.com/
---
