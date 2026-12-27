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
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: negotiable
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
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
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
  score: 29.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 8
  human_in_the_loop: 0
  name: Coviu Agentic Access
  operation_count: 21
  slug: coviu-agentic-access
  summary_line: 21 operations · 8 acting
api_count: 1
apis:
- description: In-call Plugin (Apps) API for building custom experiences inside the Coviu video room — adding UI elements, connecting to third-party systems, and enriching the clinical encounter. Documented as a cli
  name: Coviu Plugin API
  slug: coviu-plugin-api
- baseURL: https://api.coviu.com/v1
  baseurl_source: declared
  description: The Auth API from Coviu — 1 operation(s) for auth.
  name: Coviu Auth API
  phrasing_intents:
  - id: access-token
    intent: Request an OAuth2 access token
    question: How do I get an access token for the Coviu API using my client credentials?
  phrasing_ops: 1
  slug: coviu-auth-api
- baseURL: https://api.coviu.com/v1
  baseurl_source: declared
  description: The Collections API from Coviu — 5 operation(s) for collections.
  name: Coviu Collections API
  phrasing_intents:
  - id: getCollections
    intent: List a team's collections
    question: Which collections exist for a team?
  - id: listSubmissions
    intent: List submissions in a collection
    question: What submissions have been collected in a collection?
  - id: getSubmission
    intent: Get one submission from a collection
    question: How do I fetch a single submission from a collection?
  - id: getSubmissionFile
    intent: Download a file from a submission
    question: How do I download a file attached to a submission?
  - id: getAudioRecording
    intent: Download an audio recording from a submission
    question: How do I download the audio recording of a collected submission?
  phrasing_ops: 5
  slug: coviu-collections-api
- baseURL: https://api.coviu.com/v1
  baseurl_source: declared
  description: The Participants API from Coviu — 2 operation(s) for participants.
  name: Coviu Participants API
  phrasing_intents:
  - id: listParticipants
    intent: List participants in a session
    question: Who is on a scheduled session?
  - id: addParticipant
    intent: Add a participant to a session
    question: Can I add someone to a session after it starts?
  - id: getParticipant
    intent: Get a participant
    question: What role and state does a participant have?
  - id: updateParticipant
    intent: Update a participant's details
    question: Can I change a participant's role or state?
  - id: cancelParticipant
    intent: Cancel a participant's session
    question: Can I cancel a session that has already started?
  phrasing_ops: 5
  slug: coviu-participants-api
- baseURL: https://api.coviu.com/v1
  baseurl_source: declared
  description: The Sessions API from Coviu — 3 operation(s) for sessions.
  name: Coviu Sessions API
  phrasing_intents:
  - id: createSession
    intent: Create a session
    question: How do I schedule a new session?
  - id: listSessions
    intent: List scheduled sessions
    question: Which sessions are scheduled for a given time range?
  - id: getSession
    intent: Get a session
    question: What are the details of a scheduled session?
  - id: updateSession
    intent: Update a session
    question: Can I reschedule an existing session?
  - id: cancelSession
    intent: Cancel a session
    question: How do I cancel a session that is no longer going ahead?
  - id: getSessionSummary
    intent: Get a session's summary
    question: When did a session actually start and end?
  phrasing_ops: 6
  slug: coviu-sessions-api
- baseURL: https://api.coviu.com/v1
  baseurl_source: declared
  description: The Waiting Area API from Coviu — 3 operation(s) for waiting area.
  name: Coviu Waiting Area API
  phrasing_intents:
  - id: getCurrentlyWaitingCalls
    intent: List calls waiting in a team
    question: Which calls are waiting in my team's waiting area?
  - id: getCurrentlyWaitingCallsForQueue
    intent: List calls waiting in a queue
    question: Who is waiting in a specific waiting queue?
  - id: getCall
    intent: Get a waiting call
    question: What are the details of one waiting call?
  phrasing_ops: 3
  slug: coviu-waiting-area-api
- baseURL: https://api.coviu.com/v1
  baseurl_source: declared
  description: The Webhook Requests API from Coviu — 1 operation(s) for webhook requests.
  name: Coviu Webhook Requests API
  phrasing_intents:
  - id: postWebhook
    intent: Receive webhooks from Coviu
    question: How do I get meeting events pushed to my server?
  phrasing_ops: 1
  slug: coviu-webhook-requests-api
artifact_total: 21
asyncapis:
- description: ''
  name: Coviu Webhooks
  slug: coviu-webhooks
collections:
- collection_type: open
  name: Coviu REST API
  slug: open-coviu-rest-api
common:
- group: other
  href: https://artifacts.apis.io/coviu/capabilities/coviu-capability-edges.yml
  title: Coviu Business Capability Map
  type: CapabilityMap
  url: capabilities/coviu-capability-edges.yml
- group: commercial
  href: https://artifacts.apis.io/coviu/plans/coviu-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/coviu-plans-pricing.yml
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/coviu/overview
- group: auth
  href: https://artifacts.apis.io/coviu/security/coviu-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/coviu-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/coviu/scopes/coviu-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/coviu-scopes.yml
- group: agent
  href: https://artifacts.apis.io/coviu/agentic-access/coviu-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/coviu-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/coviu/authentication/coviu-authentication.yml
  title: ''
  type: Authentication
  url: authentication/coviu-authentication.yml
- group: build
  href: https://artifacts.apis.io/coviu/packages/coviu-packages.yml
  title: ''
  type: Packages
  url: packages/coviu-packages.yml
- group: build
  href: https://artifacts.apis.io/coviu/packages/coviu-packages.yml
  title: ''
  type: SDKs
  url: packages/coviu-packages.yml
- group: agent
  href: https://artifacts.apis.io/coviu/llms/coviu-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/coviu-llms.txt
- group: agent
  href: https://artifacts.apis.io/coviu/mcp/coviu-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/coviu-mcp.yml
- group: build
  href: https://artifacts.apis.io/coviu/mcp/coviu-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/coviu-tool-crosswalk.yml
- group: other
  href: https://artifacts.apis.io/coviu/overlays/coviu-rest-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/coviu-rest-api-overlay.yaml
- group: design
  href: https://artifacts.apis.io/coviu/conventions/coviu-conventions.yml
  title: ''
  type: Conventions
  url: conventions/coviu-conventions.yml
- group: design
  href: https://artifacts.apis.io/coviu/errors/coviu-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/coviu-problem-types.yml
- group: design
  href: https://artifacts.apis.io/coviu/lifecycle/coviu-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/coviu-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/coviu/asyncapi/coviu-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/coviu-webhooks.yml
- group: design
  href: https://artifacts.apis.io/coviu/conformance/coviu-conformance.yml
  title: ''
  type: Conformance
  url: conformance/coviu-conformance.yml
- group: auth
  title: ''
  type: Compliance
  url: https://www.coviu.com/en-au/compliance-and-security
- group: auth
  href: https://artifacts.apis.io/coviu/security/coviu-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/coviu-trust-center.yml
- group: agent
  href: https://artifacts.apis.io/coviu/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/coviu/data-model/coviu-data-model.yml
  title: ''
  type: DataModel
  url: data-model/coviu-data-model.yml
- group: company
  title: ''
  type: Website
  url: https://www.coviu.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://coviu.readme.io/
- group: docs
  title: ''
  type: Documentation
  url: https://coviu.readme.io/reference/the-coviu-rest-api
- group: docs
  title: ''
  type: APIReference
  url: https://coviu.readme.io/reference/the-coviu-rest-api
- group: start
  title: ''
  type: GettingStarted
  url: https://coviu.readme.io/reference/getting-started-with-your-api-1
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/coviu
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/coviu
- group: operate
  title: ''
  type: StatusPage
  url: https://status.coviu.com/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.coviu.com/en-au/pricing
- group: start
  title: ''
  type: SignUp
  url: https://signup.coviu.com/
- group: company
  title: ''
  type: Blog
  url: https://www.coviu.com/blog
- group: operate
  title: ''
  type: Support
  url: https://help.coviu.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.coviu.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.coviu.com/en-au/privacy-policy
- group: other
  href: https://artifacts.apis.io/coviu/compliance/coviu-compliance.yml
  title: ''
  type: Attestations
  url: compliance/coviu-compliance.yml
- group: commercial
  href: https://artifacts.apis.io/coviu/terms/coviu-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/coviu-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/coviu/privacy/coviu-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/coviu-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/coviu/eligibility/coviu-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/coviu-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/coviu/data-license/coviu-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/coviu-data-license.yml
created: '2026-07-24'
description: Coviu is an Australian telehealth company, headquartered in Sydney and spun out of CSIRO's Data61, that provides a purpose-built video consultation platform for healthcare providers, allied health, and enterprise clinical networks. Its browser-based, WebRTC video calling supports virtual care workflows including waiting rooms, in-call clinical tools, screen and file sharing, medical device integrations, and payments. For developers, Coviu ships a secure OAuth2-protected REST API (base https://api.coviu.com) that lets applications create and manage video consultation Sessions and Participants, monitor Waiting Area queues in real time, retrieve Collections (submissions, files, and audio recordings), and receive event Webhooks, plus an in-call Plugin API and embedded iframe mode. Coviu is a telehealth video/interoperability layer rather than an EHR or FHIR data platform, so its documented public surface is REST + webhooks, not HL7 FHIR.
finops:
- has_sources: true
  method: derived
  name: Coviu Finops
  primary_unit: clinician/month*
  service_category: ''
  slug: coviu-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/apis-json-logo.jpg
layout: provider
modified: '2026-07-24'
name: Coviu
nav: Providers
network: true
overview: 'Coviu publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 7 APIs, including Auth API, Collections API, Participants API, and 4 more. Tagged areas include Healthcare, Telehealth, Australia, Virtual Care, and Video.


  The Coviu catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Coviu''s developer surface includes authentication, documentation, API reference, getting-started guide, pricing, signup flow, engineering blog, and 34 more developer resources.'
plans:
- name: Coviu Plans Pricing
  plan_count: 9
  slug: coviu-plans-pricing
- name: Coviu Price Estimates
  plan_count: 0
  slug: coviu-price-estimates
random_paper: 30
rules:
- authorship: generated
  effective_rule_count: 81
  extends:
  - spectral:oas
  name: Coviu API Rules
  rule_count: 40
  severity_counts:
    error: 34
    hint: 0
    info: 2
    warn: 4
  slug: coviu-rules
scopes:
- name: Coviu Scopes
  scope_count: 0
  slug: coviu-scopes
  summary_line: OAuth 2.0 · no documented scopes
score:
  band: strong
  composite: 60.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.13
      facet: regulatory
      mean: 12.1
      score: 26.3
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 58.86
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 60.28
  coverage:
    artifact_dirs: 39
    catalog_earned: 51.5
    catalog_earned_first_party: 12.0
    catalog_gap: 63.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 97.9
    contract_governance: 31.8
    contract_quality: 51.2
    developer_ergonomics: 65.7
    discoverability: 64.3
    operational_transparency: 23.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - australia
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - anz
  previous_composite: 60.3
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 6
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: US
      standard: ferpa
    - jurisdiction: US
      standard: hipaa
    jurisdictions_satisfied: 1
    matched_via: tags
    regime: Health
    regime_id: health
    score: 26.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/coviu/coviu-2026-07-25T210604.png
security:
- kind: authentication
  name: Coviu Authentication
  slug: coviu-authentication
  summary_line: http/oauth2 · 2 schemes
- kind: domain-security
  name: Coviu Domain Security
  slug: coviu-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Coviu Trust Center
  slug: coviu-trust-center
  summary_line: ISO 27001, HIPAA, FERPA
skill_count: 3
skills:
- name: Create a Coviu session and invite a participant
  slug: coviu-create-session-and-invite
  url: https://artifacts.apis.io/coviu/skills/coviu-create-session-and-invite.md
- name: Monitor the Coviu waiting area
  slug: coviu-monitor-waiting-area
  url: https://artifacts.apis.io/coviu/skills/coviu-monitor-waiting-area.md
- name: Retrieve Coviu collection submissions and recordings
  slug: coviu-retrieve-collection-recordings
  url: https://artifacts.apis.io/coviu/skills/coviu-retrieve-collection-recordings.md
slug: coviu
tags:
- Healthcare
- Telehealth
- Australia
- Virtual Care
- Video
- WebRTC
- Appointments
- Remote Monitoring
- REST
website: https://www.coviu.com/
---
