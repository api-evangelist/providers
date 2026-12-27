---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - scopes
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
    dry_run_mode: false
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
    operation_distinctiveness: false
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
  score: 23.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 18
  human_in_the_loop: 1
  name: Reliance Jio Agentic Access
  operation_count: 29
  slug: reliance-jio-agentic-access
  summary_line: 29 operations · 18 acting · 1 human-in-the-loop
api_count: 3
apis:
- description: In-app purchase and digital content payment API for applications published on the Jio set-top box, distributed by Jio Platforms as a downloadable PDF API specification (v1.1) from the JioDevelopers se
  name: JioPayments Set-Top-Box API
  slug: jiopayments-stb-api
- baseURL: https://jioevents.com
  baseurl_source: contract
  description: The JioEventsCpaasPlatform API from Reliance Jio — 6 operation(s) for jioeventscpaasplatform.
  name: Reliance Jio Events Cpaas Platform API
  phrasing_intents:
  - id: postApiPlatformV1MeetingInvite
    intent: Invite a participant to a meeting
    question: How do I invite a colleague to a scheduled webinar?
  - id: deleteApiPlatformV1SessionsByMeetingIdBySessionId
    intent: Delete a session from a meeting
    question: How do I remove a session from a webinar?
  - id: postApiPlatformV1SessionsByMeetingId
    intent: Add a session to a meeting
    question: How do I add a session to a webinar?
  - id: getApiPlatformV1SessionsByMeetingId
    intent: List a meeting's sessions
    question: What sessions are scheduled for a meeting?
  - id: deleteApiPlatformV1MeetingInviteByMeetingId
    intent: Delete meeting invites
    question: How do I remove specific invitees from a meeting?
  - id: getApiPlatformV1MeetingInviteByMeetingId
    intent: List invites for a meeting
    question: Who has been invited to a meeting?
  - id: deleteApiPlatformV1ScheduleWebinar
    intent: Delete a scheduled webinar
    question: How do I cancel a scheduled webinar?
  - id: putApiPlatformV1ScheduleWebinar
    intent: Update a scheduled webinar
    question: How do I change the start and end time of a scheduled webinar?
  phrasing_ops: 11
  slug: reliance-jio-jioeventscpaasplatform-api
- baseURL: https://jiomeetpro.jio.com
  baseurl_source: declared
  description: The JioMeetCpaasPlatform API from Reliance Jio — 14 operation(s) for jiomeetcpaasplatform.
  name: Reliance Jio Meet Cpaas Platform API
  phrasing_intents:
  - id: getApiMeetingMeetingDetailsByMeetingId
    intent: Get details of a scheduled meeting
    question: How do I fetch the details of a scheduled meeting by its ID?
  - id: putApiMeetingMeetingDetailsByMeetingId
    intent: Update a scheduled meeting
    question: Can I change the start time of a scheduled meeting?
  - id: postApiMeeting
    intent: Create a scheduled meeting
    question: How do I schedule a meeting that lasts a set time?
  - id: postApiOauth2V2Token
    intent: Get access and refresh tokens
    question: How do I exchange an authorization code for an access token?
  - id: getApiMeetingByUserId
    intent: List a user's scheduled meetings
    question: Which meetings are scheduled for a user?
  - id: getApiMyProfile
    intent: Get my user profile
    question: What profile information is stored for the signed-in user?
  - id: postApiMeetingCancelByMeetingId
    intent: Cancel a scheduled meeting
    question: How do I cancel a scheduled meeting?
  - id: postApiPlatformV1RecordingsStart
    intent: Start recording a meeting
    question: How do I start recording a meeting once it has started?
  phrasing_ops: 18
  slug: reliance-jio-jiomeetcpaasplatform-api
artifact_total: 15
collections:
- collection_type: open
  name: JioEvents Platform APIs
  slug: open-reliance-jio-jioevents-platform
- collection_type: open
  name: JioMeet User OAuth APIs
  slug: open-reliance-jio-jiomeet-oauth
- collection_type: open
  name: JioMeet Platform APIs
  slug: open-reliance-jio-jiomeet-platform
common:
- group: other
  href: https://artifacts.apis.io/reliance-jio/overlays/reliance-jio-jiomeet-platform-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/reliance-jio-jiomeet-platform-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/reliance-jio/skills/reliance-jio-create-and-record-a-meeting.md
  title: ''
  type: AgentSkill
  url: skills/reliance-jio-create-and-record-a-meeting.md
- group: other
  href: https://artifacts.apis.io/reliance-jio/overlays/reliance-jio-jiomeet-oauth-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/reliance-jio-jiomeet-oauth-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/reliance-jio/skills/reliance-jio-manage-user-meetings-with-oauth.md
  title: ''
  type: AgentSkill
  url: skills/reliance-jio-manage-user-meetings-with-oauth.md
- group: other
  href: https://artifacts.apis.io/reliance-jio/overlays/reliance-jio-jioevents-platform-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/reliance-jio-jioevents-platform-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/reliance-jio/skills/reliance-jio-run-a-jioevents-webinar.md
  title: ''
  type: AgentSkill
  url: skills/reliance-jio-run-a-jioevents-webinar.md
- group: agent
  href: https://artifacts.apis.io/reliance-jio/agentic-access/reliance-jio-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/reliance-jio-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/reliance-jio/authentication/reliance-jio-authentication.yml
  title: ''
  type: Authentication
  url: authentication/reliance-jio-authentication.yml
- group: auth
  href: https://artifacts.apis.io/reliance-jio/scopes/reliance-jio-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/reliance-jio-scopes.yml
- group: design
  href: https://artifacts.apis.io/reliance-jio/conventions/reliance-jio-conventions.yml
  title: ''
  type: Conventions
  url: conventions/reliance-jio-conventions.yml
- group: design
  href: https://artifacts.apis.io/reliance-jio/errors/reliance-jio-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/reliance-jio-problem-types.yml
- group: build
  href: https://artifacts.apis.io/reliance-jio/examples/reliance-jio-examples.yml
  title: ''
  type: Examples
  url: examples/reliance-jio-examples.yml
- group: design
  href: https://artifacts.apis.io/reliance-jio/data-model/reliance-jio-data-model.yml
  title: ''
  type: DataModel
  url: data-model/reliance-jio-data-model.yml
- group: design
  href: https://artifacts.apis.io/reliance-jio/lifecycle/reliance-jio-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/reliance-jio-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/reliance-jio/conformance/reliance-jio-conformance.yml
  title: ''
  type: Conformance
  url: conformance/reliance-jio-conformance.yml
- group: auth
  title: ''
  type: Compliance
  url: https://s3.us-east-1.amazonaws.com/tmf-sfdc-public/Conformance/CON-01539/JIO-Certification%20Report-TMF653%20API-Aug2022.pdf
- group: build
  href: https://artifacts.apis.io/reliance-jio/packages/reliance-jio-packages.yml
  title: ''
  type: Packages
  url: packages/reliance-jio-packages.yml
- group: build
  href: https://artifacts.apis.io/reliance-jio/packages/reliance-jio-packages.yml
  title: ''
  type: SDKs
  url: packages/reliance-jio-packages.yml
- group: design
  href: https://artifacts.apis.io/reliance-jio/components/reliance-jio-components.yml
  title: ''
  type: Components
  url: components/reliance-jio-components.yml
- group: agent
  href: https://artifacts.apis.io/reliance-jio/mcp/reliance-jio-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/reliance-jio-mcp.yml
- group: agent
  href: https://artifacts.apis.io/reliance-jio/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/reliance-jio/llms/reliance-jio-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/reliance-jio-llms.txt
- group: agent
  href: https://artifacts.apis.io/reliance-jio/well-known/reliance-jio-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/reliance-jio-well-known.yml
- group: auth
  href: https://artifacts.apis.io/reliance-jio/well-known/reliance-jio-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/reliance-jio-security.txt
- group: auth
  href: https://artifacts.apis.io/reliance-jio/security/reliance-jio-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/reliance-jio-vulnerability-disclosure.yml
- group: auth
  title: ''
  type: Security
  url: https://jiomeetpro.jio.com/.well-known/security.txt
- group: auth
  href: https://artifacts.apis.io/reliance-jio/security/reliance-jio-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/reliance-jio-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.jio.com/
- group: docs
  title: ''
  type: Documentation
  url: https://dev.jiomeet.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.jio.com/
- group: start
  title: ''
  type: SignUp
  url: https://platform.jiomeet.com/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/JioMeet
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/jio/
- group: operate
  title: ''
  type: Support
  url: https://stackoverflow.com/questions/tagged/jiomeet
- group: docs
  title: ''
  type: Documentation
  url: https://publish.jiogames.com/documents/
- group: docs
  title: ''
  type: Documentation
  url: https://developer.jiogames.com/
- group: docs
  title: ''
  type: Documentation
  url: https://www.jio.com/business/services/jiocx/
- group: docs
  title: ''
  type: Documentation
  url: https://www.jio.com/business/services/iot/
- group: auth
  title: ''
  type: Certification
  url: https://s3.us-east-1.amazonaws.com/tmf-sfdc-public/Conformance/CON-01539/JIO-Certification%20Report-TMF653%20API-Aug2022.pdf
- group: operate
  title: ''
  type: PressRelease
  url: https://www.gsma.com/newsroom/press-release/indian-mobile-operators-help-online-businesses-combat-scams-and-identity-theft-through-new-federated-network-services-supported-by-gsma-open-gateway/
- group: company
  title: ''
  type: Partner
  url: https://adunaglobal.com/
- group: start
  title: ''
  type: GettingStarted
  url: https://dev.jiomeet.com/docs/quick-start/introduction
- group: docs
  title: ''
  type: APIReference
  url: https://dev.jiomeet.com/docs/JioMeet%20Platform%20Server%20APIs/jiomeet-platform-apis
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.jio.com/jcms/en-in/general-terms-and-conditions/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.jio.com/jcms/en-in/jio-privacy-policy/
- group: operate
  title: ''
  type: HelpCenter
  url: https://www.jio.com/help/
- group: commercial
  href: https://artifacts.apis.io/reliance-jio/terms/reliance-jio-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/reliance-jio-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/reliance-jio/compliance/reliance-jio-compliance.yml
  title: ''
  type: Attestations
  url: compliance/reliance-jio-compliance.yml
- group: other
  href: https://artifacts.apis.io/reliance-jio/eligibility/reliance-jio-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/reliance-jio-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/reliance-jio/data-license/reliance-jio-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/reliance-jio-data-license.yml
created: '2026-07-25'
description: Reliance Jio Infocomm, the telecom arm of Jio Platforms Limited and Reliance Industries, is India's largest mobile network operator, serving roughly half a billion subscribers on an all-IP 4G/5G network from its home market of India, alongside JioFiber broadband, JioAirFiber fixed wireless, IoT connectivity, and an enterprise CPaaS business branded JioCX. Jio sits at the network-operator layer of the telecom value chain and its API posture is split in two. Its BSS/OSS side is unusually standards-forward - Jio was the first communications service provider to reach TM Forum Open API Platinum conformance, with more than twenty certified Open APIs - but those interfaces are internal supplier-integration contracts, not a public developer product. Its network APIs are genuinely live, since Jio launched the CAMARA SIM Swap API alongside Bharti Airtel and Vodafone Idea under GSMA Open Gateway, and Jio is one of the twelve carrier equity owners of Aduna, the Ericsson-led network-API
  joint venture. There is, however, no first-party Open Gateway developer portal - opengateway.jio.com and developers.opengateway.jio.com do not resolve - so those network APIs are partner-gated and reachable only through the Aduna aggregation channel, the GSMA federated hub, and CPaaS partners rather than directly from Jio. What Jio does publish self-serve is a real developer portal for its SaaS products at dev.jiomeet.com, covering the JioMeet and JioEvents platform REST APIs with JWT and OAuth 2.0 auth and thirty-four public client SDK repositories, plus a set-top-box app developer programme at developer.jio.com. Jio serves no downloadable OpenAPI or Swagger document anywhere across those surfaces, but the dev.jiomeet.com reference is generated by the docusaurus-openapi-docs plugin and its build embeds the real OpenAPI operation objects - method, path, servers, parameters, request bodies, responses and security schemes - which API Evangelist harvested into three OpenAPI 3.0.3 documents
  covering 29 operations on two previously undocumented hosts, jiomeetpro.jio.com and jioevents.com.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/apis-json-logo.jpg
layout: provider
modified: '2026-09-16'
name: Reliance Jio
nav: Providers
network: true
overview: 'Reliance Jio publishes 3 API contracts indexed on the [APIs.io](https://apis.io/) network, including Events Cpaas Platform API, Meet Cpaas Platform API, and 1 more. Tagged areas include Telecommunications, India, Mobile Network Operator, Network APIs, and CAMARA.


  The Reliance Jio catalog on APIs.io includes 1 Spectral governance ruleset.


  Reliance Jio''s developer surface includes authentication, code examples, documentation, signup flow, support, getting-started guide, API reference, and 43 more developer resources.'
random_paper: 2
rules:
- authorship: generated
  effective_rule_count: 89
  extends:
  - spectral:oas
  name: Reliance Jio API Rules
  rule_count: 48
  severity_counts:
    error: 43
    hint: 0
    info: 1
    warn: 4
  slug: reliance-jio-rules
scopes:
- name: Reliance Jio Scopes
  scope_count: 6
  slug: reliance-jio-scopes
  summary_line: 6 scopes · authorizationCode
score:
  band: developing
  composite: 52.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 4.37
      facet: regulatory
      mean: 20.4
      score: 49.5
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 48.81
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 52.47
  coverage:
    artifact_dirs: 33
    catalog_earned: 39.5
    catalog_earned_first_party: 0.0
    catalog_gap: 75.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 46.8
    contract_governance: 31.8
    contract_quality: 57.5
    developer_ergonomics: 62.2
    discoverability: 69.6
    operational_transparency: 14.3
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - india
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - india-south-asia
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 52.5
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 2
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Telecommunications
    regime_id: telecommunications
    score: 49.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/reliance-jio/reliance-jio-2026-08-17T081508.png
security:
- kind: authentication
  name: Reliance Jio Authentication
  slug: reliance-jio-authentication
  summary_line: http/jwt-bearer/oauth2 · 3 schemes
- kind: domain-security
  name: Reliance Jio Domain Security
  slug: reliance-jio-domain-security
  summary_line: TLSv1.2 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Reliance Jio Vulnerability Disclosure
  slug: reliance-jio-vulnerability-disclosure
  summary_line: Hackerone · security.txt · contact published
skill_count: 3
skills:
- name: Create and record a JioMeet meeting
  slug: reliance-jio-create-and-record-a-meeting
  url: https://artifacts.apis.io/reliance-jio/skills/reliance-jio-create-and-record-a-meeting.md
- name: Manage a JioMeet user's meetings with OAuth
  slug: reliance-jio-manage-user-meetings-with-oauth
  url: https://artifacts.apis.io/reliance-jio/skills/reliance-jio-manage-user-meetings-with-oauth.md
- name: Run a JioEvents webinar end to end
  slug: reliance-jio-run-a-jioevents-webinar
  url: https://artifacts.apis.io/reliance-jio/skills/reliance-jio-run-a-jioevents-webinar.md
slug: reliance-jio
tags:
- Telecommunications
- India
- Mobile Network Operator
- Network APIs
- CAMARA
- Open Gateway
- SIM Swap
- Identity Verification
- CPaaS
- Messaging
- Voice
- IoT
- Broadband
- 5G
- BSS
- OSS
- Standards
- Video Conferencing
website: https://www.jio.com/
---
