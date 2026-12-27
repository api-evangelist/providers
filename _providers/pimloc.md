---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Paid (free trial) · Self-serve signup
  onboarding: self-serve
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - security
  - sandbox
  trial: true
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
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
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
  score: 29.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 11
  human_in_the_loop: 0
  name: Pimloc Agentic Access
  operation_count: 22
  slug: pimloc-agentic-access
  summary_line: 22 operations · 11 acting
api_count: 1
apis:
- baseURL: https://app.secureredact.co.uk
  baseurl_source: declared
  description: Account information
  name: Pimloc Account API
  phrasing_intents:
  - id: fetchAccount
    intent: Get my account and remaining minutes
    question: How many processing minutes are left on my account?
  phrasing_ops: 1
  slug: pimloc-account-api
- baseURL: https://app.secureredact.co.uk
  baseurl_source: declared
  description: Token exchange and user session
  name: Pimloc Authentication API
  phrasing_intents:
  - id: fetchToken
    intent: Exchange credentials for an access token
    question: How do I get a short-lived JWT to call the rest of the API?
  - id: createUser
    intent: Add a user to the platform
    question: How do I add a new user to Secure Redact?
  - id: loginUser
    intent: Log a user into the platform
    question: How do I log a user into Secure Redact?
  phrasing_ops: 3
  slug: pimloc-authentication-api
- baseURL: https://app.secureredact.co.uk
  baseurl_source: declared
  description: Upload, redact, download and manage media
  name: Pimloc Media API
  phrasing_intents:
  - id: listMedia
    intent: List uploaded media
    question: Which videos and images have I uploaded to Secure Redact?
  - id: uploadMedia
    intent: Upload media for redaction
    question: How do I upload a video so Secure Redact can redact faces and license plates?
  - id: fetchMediaInfo
    intent: Check a media item's status
    question: Is my uploaded video still being detected or has it completed?
  - id: deleteMedia
    intent: Delete uploaded media
    question: How do I permanently remove a video from Secure Redact servers?
  - id: redactMedia
    intent: Trigger redaction of a media item
    question: How do I start redacting a video that's already been detected?
  - id: downloadMedia
    intent: Download completed redacted media
    question: Where do I download the redacted video once it's finished?
  - id: fetchMediaAudit
    intent: Get the audit log for media
    question: Who changed a media item and when?
  - id: downloadMediaTranscript
    intent: Download a media transcript
    question: Can I download the transcript of a video I uploaded?
  phrasing_ops: 9
  slug: pimloc-media-api
- baseURL: https://app.secureredact.co.uk
  baseurl_source: declared
  description: Enterprise project and user management
  name: Pimloc Projects API
  phrasing_intents:
  - id: listProjects
    intent: List redaction projects
    question: Which redaction projects do I have access to?
  - id: createProject
    intent: Create a redaction project
    question: How do I start a new redaction project?
  - id: deleteProject
    intent: Delete a redaction project
    question: Can I delete a redaction project?
  - id: listProjectMedia
    intent: List media in a redaction project
    question: Which videos and images are in a redaction project?
  - id: fetchProjectAudit
    intent: Get a redaction project's audit log
    question: Who changed a redaction project and when?
  - id: listProjectUsers
    intent: List users of a redaction project
    question: Which users have access to a redaction project?
  - id: addUserToProject
    intent: Add a user to a redaction project
    question: How do I invite someone to a redaction project?
  - id: removeUserFromProject
    intent: Remove a user from a redaction project
    question: Can I take away a user's access to a redaction project?
  phrasing_ops: 9
  slug: pimloc-projects-api
- baseURL: https://app.secureredact.co.uk
  baseurl_source: declared
  description: The Secure Redact API API from Pimloc — 0 operation(s) for secure redact api.
  name: Pimloc Secure Redact API
  slug: pimloc-secure-redact-api-api
artifact_total: 19
asyncapis:
- description: Secure Redact processes media asynchronously. When a state_callback and/or export_callback URL is supplied on upload, the platform POSTs event payloads to those URLs as media moves through the redacti
  name: Secure Redact Media Callbacks
  slug: pimloc-secureredact-asyncapi
collections:
- collection_type: open
  name: Secure Redact Account API
  slug: open-pimloc-account-api
- collection_type: open
  name: Secure Redact Account Authentication API
  slug: open-pimloc-authentication-api
- collection_type: open
  name: Secure Redact Account Media API
  slug: open-pimloc-media-api
- collection_type: open
  name: Secure Redact Account Projects API
  slug: open-pimloc-projects-api
common:
- group: commercial
  href: https://artifacts.apis.io/pimloc/plans/pimloc-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/pimloc-plans-pricing.yml
- group: other
  href: https://artifacts.apis.io/pimloc/capabilities/pimloc-capability-edges.yml
  title: Pimloc Business Capability Map
  type: CapabilityMap
  url: capabilities/pimloc-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/pimloc/agentic-access/pimloc-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/pimloc-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/pimloc/security/pimloc-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/pimloc-domain-security.yml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.secureredact.co.uk
- group: docs
  title: ''
  type: Documentation
  url: https://www.secureredact.ai/documentation
- group: docs
  title: ''
  type: APIReference
  url: https://docs.secureredact.co.uk
- group: start
  title: ''
  type: GettingStarted
  url: https://www.secureredact.ai/apis
- group: company
  title: ''
  type: Website
  url: https://www.secureredact.ai
- group: operate
  title: ''
  type: Support
  url: https://www.secureredact.ai/contact-us
- group: company
  title: ''
  type: Blog
  url: https://www.secureredact.ai/articles
- group: commercial
  title: ''
  type: Pricing
  url: https://www.secureredact.ai/pricing
- group: start
  title: ''
  type: SignUp
  url: https://app.secureredact.co.uk/signup
- group: start
  title: ''
  type: Login
  url: https://app.secureredact.co.uk/app
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.secureredact.ai/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.secureredact.ai/privacy-policy
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/pimloc
- group: build
  title: ''
  type: Integrations
  url: https://www.secureredact.ai/integrations
- group: auth
  href: https://artifacts.apis.io/pimloc/authentication/pimloc-authentication.yml
  title: ''
  type: Authentication
  url: authentication/pimloc-authentication.yml
- group: design
  href: https://artifacts.apis.io/pimloc/conventions/pimloc-conventions.yml
  title: ''
  type: Conventions
  url: conventions/pimloc-conventions.yml
- group: design
  href: https://artifacts.apis.io/pimloc/errors/pimloc-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/pimloc-problem-types.yml
- group: design
  href: https://artifacts.apis.io/pimloc/lifecycle/pimloc-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/pimloc-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/pimloc/conformance/pimloc-conformance.yml
  title: ''
  type: Conformance
  url: conformance/pimloc-conformance.yml
- group: auth
  title: ''
  type: Compliance
  url: https://www.secureredact.ai/
- group: build
  href: https://artifacts.apis.io/pimloc/packages/pimloc-packages.yml
  title: ''
  type: Packages
  url: packages/pimloc-packages.yml
- group: build
  href: https://artifacts.apis.io/pimloc/packages/pimloc-packages.yml
  title: ''
  type: SDKs
  url: packages/pimloc-packages.yml
- group: agent
  href: https://artifacts.apis.io/pimloc/mcp/pimloc-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/pimloc-mcp.yml
- group: agent
  href: https://artifacts.apis.io/pimloc/llms/pimloc-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/pimloc-llms.txt
- group: other
  href: https://artifacts.apis.io/pimloc/overlays/pimloc-secureredact-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/pimloc-secureredact-overlay.yaml
- group: design
  href: https://artifacts.apis.io/pimloc/data-model/pimloc-data-model.yml
  title: ''
  type: DataModel
  url: data-model/pimloc-data-model.yml
- group: start
  href: https://artifacts.apis.io/pimloc/sandbox/pimloc-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/pimloc-sandbox.yml
- group: docs
  href: https://artifacts.apis.io/pimloc/asyncapi/pimloc-secureredact-asyncapi.yml
  title: ''
  type: AsyncAPI
  url: asyncapi/pimloc-secureredact-asyncapi.yml
- group: design
  href: https://artifacts.apis.io/pimloc/asyncapi/pimloc-secureredact-asyncapi.yml
  title: ''
  type: Webhooks
  url: asyncapi/pimloc-secureredact-asyncapi.yml
- group: agent
  href: https://artifacts.apis.io/pimloc/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: commercial
  href: https://artifacts.apis.io/pimloc/terms/pimloc-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/pimloc-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/pimloc/privacy/pimloc-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/pimloc-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/pimloc/compliance/pimloc-compliance.yml
  title: ''
  type: Attestations
  url: compliance/pimloc-compliance.yml
- group: other
  href: https://artifacts.apis.io/pimloc/eligibility/pimloc-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/pimloc-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/pimloc/data-license/pimloc-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/pimloc-data-license.yml
created: '2026-07-17'
description: Pimloc is a UK-based AI company whose Secure Redact platform automates the redaction and anonymization of personally identifiable information (PII) in video, audio, images and documents — blurring faces, license plates, screens, on-screen text and full bodies with high accuracy. Used across law enforcement, local government, transport, insurance, healthcare, education and retail to meet GDPR, CCPA, HIPAA, FOIA and DSAR obligations, Secure Redact offers a browser SaaS and a v3 REST API. The API supports a fully automated Standard Flow (upload by URL, process, download) and an Enterprise Flow (review and edit in the UI, with projects, users and audit/chain-of-custody trails), plus audio transcription, video search and webhook callbacks. Pimloc is backed by Speedinvest.
finops:
- has_sources: true
  method: derived
  name: Pimloc Finops
  primary_unit: credit
  service_category: ''
  slug: pimloc-finops
  template: false
image: https://www.secureredact.ai/favicon.ico
layout: provider
modified: '2026-07-20'
name: Pimloc
nav: Providers
network: true
overview: 'Pimloc publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 5 APIs, including Account API, Authentication API, Media API, and 2 more. Tagged areas include Company, Privacy, Video Redaction, Anonymization, and PII.


  The Pimloc catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Pimloc''s developer surface includes documentation, API reference, getting-started guide, support, engineering blog, pricing, signup flow, and 32 more developer resources.'
plans:
- name: Pimloc Plans Pricing
  plan_count: 5
  slug: pimloc-plans-pricing
- name: Pimloc Price Estimates
  plan_count: 0
  slug: pimloc-price-estimates
random_paper: 4
rules:
- authorship: generated
  effective_rule_count: 103
  extends:
  - spectral:oas
  name: Pimloc API Rules
  rule_count: 62
  severity_counts:
    error: 58
    hint: 0
    info: 2
    warn: 2
  slug: pimloc-rules
score:
  band: strong
  composite: 59.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.31
      facet: regulatory
      mean: 15.1
      score: 23.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 59.16
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 59.76
  coverage:
    artifact_dirs: 37
    catalog_earned: 56.5
    catalog_earned_first_party: 12.0
    catalog_gap: 58.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 80.9
    contract_governance: 31.8
    contract_quality: 64.0
    developer_ergonomics: 71.5
    discoverability: 73.2
    operational_transparency: 11.9
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-kingdom
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  previous_composite: 59.8
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 5
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 23.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/pimloc/pimloc-2026-08-17T081234.png
security:
- kind: authentication
  name: Pimloc Authentication
  slug: pimloc-authentication
  summary_line: http-basic/http-bearer · 2 schemes
- kind: domain-security
  name: Pimloc Domain Security
  slug: pimloc-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 2
skills:
- name: Redact a video with Secure Redact (Standard Flow)
  slug: pimloc-standard-flow-redact
  url: https://artifacts.apis.io/pimloc/skills/pimloc-standard-flow-redact.md
- name: Transcribe audio and download a Secure Redact transcript
  slug: pimloc-transcribe-and-download
  url: https://artifacts.apis.io/pimloc/skills/pimloc-transcribe-and-download.md
slug: pimloc
tags:
- Company
- Privacy
- Video Redaction
- Anonymization
- PII
- Data Protection
- Artificial Intelligence
- Compliance
- Video Analytics
website: https://www.secureredact.ai
---
