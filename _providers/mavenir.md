---
access_model:
  confidence: low
  gated_conflict: 'x-api-posture: private but 4 published API entries'
  label: Unknown
  onboarding: unknown
  pricing: unknown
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
    error_semantics: verified
    event_surface_described: verified
    idempotency: derived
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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 32.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 7
  human_in_the_loop: 1
  name: Mavenir Agentic Access
  operation_count: 8
  slug: mavenir-agentic-access
  summary_line: 8 operations · 7 acting · 1 human-in-the-loop
api_count: 2
apis:
- description: The TM Forum Open APIs implemented in Mavenir's cloud-native Digital Enablement (MDE) BSS, converged charging and digital marketplace platform. Mavenir holds TM Forum Open API Conformance certificatio
  name: Mavenir Digital Enablement (MDE) TM Forum Open APIs
  slug: mavenir-digital-enablement-tm-forum-open-apis
- baseURL_template: '{apiRoot}/vvoip/{apiVersion}/{userId}'
  baseurl_source: spec_template
  description: APIs related to 1-1 voice/video call session
  name: Mavenir One To One Call API
  slug: mavenir-onetoonecall-api
- baseURL_template: '{apiRoot}/racm/{apiVersion}/{userId}'
  baseurl_source: spec_template
  description: The Push Token API from Mavenir — 1 operation(s) for push token.
  name: Mavenir Push Token API
  slug: mavenir-push-token-api
- baseURL_template: '{apiRoot}/racm/{apiVersion}/{userId}'
  baseurl_source: spec_template
  description: The RACM API from Mavenir — 2 operation(s) for racm.
  name: Mavenir RACM API
  slug: mavenir-racm-api
arazzos:
- description: Originate a one-to-one voice/video session on a Mavenir BYON call handling deployment, read it back, drive it to Connected, then terminate it. Every operationId is verified against openapi/mavenir-byo
  name: Place and manage a 1-1 VVoIP call (Mavenir BYON)
  slug: mavenir-byon-place-and-manage-call
artifact_total: 20
asyncapis:
- description: ''
  name: Mavenir Byon Events
  slug: mavenir-byon-events
collections:
- collection_type: open
  name: Bring Your Own Number (BYON) call handling API (VVOIP Service)
  slug: open-mavenir-byon-call-handling
- collection_type: open
  name: Bring Your Own Number (BYON) Registration and Connectivity Management (RACM) Service APIs
  slug: open-mavenir-byon-racm
common:
- group: design
  href: https://artifacts.apis.io/mavenir/rules/mavenir-rules.yml
  title: ''
  type: Spectral
  url: rules/mavenir-rules.yml
- group: design
  href: https://artifacts.apis.io/mavenir/json-ld/mavenir-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/mavenir-context.jsonld
- group: design
  href: https://artifacts.apis.io/mavenir/vocabulary/mavenir-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/mavenir-vocabulary.yml
- group: operate
  href: https://artifacts.apis.io/mavenir/lifecycle/mavenir-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/mavenir-lifecycle.yml
- group: other
  href: https://artifacts.apis.io/mavenir/hosts/mavenir-hosts.yml
  title: ''
  type: Hosts
  url: hosts/mavenir-hosts.yml
- group: build
  href: https://artifacts.apis.io/mavenir/integrations/mavenir-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/mavenir-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/mavenir/vendors/mavenir-vendors.yml
  title: ''
  type: Vendors
  url: vendors/mavenir-vendors.yml
- group: other
  title: ''
  type: Leadership
  url: https://www.mavenir.com/leadership/bg-kumar/
- group: other
  href: https://artifacts.apis.io/mavenir/overlays/mavenir-byon-call-handling-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/mavenir-byon-call-handling-overlay.yaml
- group: other
  href: https://artifacts.apis.io/mavenir/overlays/mavenir-byon-racm-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/mavenir-byon-racm-overlay.yaml
- group: auth
  href: https://artifacts.apis.io/mavenir/security/mavenir-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/mavenir-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/mavenir/agentic-access/mavenir-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/mavenir-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/mavenir/authentication/mavenir-authentication.yml
  title: ''
  type: Authentication
  url: authentication/mavenir-authentication.yml
- group: design
  href: https://artifacts.apis.io/mavenir/conventions/mavenir-conventions.yml
  title: ''
  type: Conventions
  url: conventions/mavenir-conventions.yml
- group: design
  href: https://artifacts.apis.io/mavenir/conventions/mavenir-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/mavenir-conventions.yml
- group: design
  href: https://artifacts.apis.io/mavenir/errors/mavenir-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/mavenir-problem-types.yml
- group: design
  href: https://artifacts.apis.io/mavenir/lifecycle/mavenir-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/mavenir-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/mavenir/conformance/mavenir-conformance.yml
  title: ''
  type: Conformance
  url: conformance/mavenir-conformance.yml
- group: design
  href: https://artifacts.apis.io/mavenir/data-model/mavenir-data-model.yml
  title: ''
  type: DataModel
  url: data-model/mavenir-data-model.yml
- group: design
  href: https://artifacts.apis.io/mavenir/asyncapi/mavenir-byon-events.yml
  title: ''
  type: Webhooks
  url: asyncapi/mavenir-byon-events.yml
- group: agent
  href: https://artifacts.apis.io/mavenir/mcp/mavenir-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/mavenir-mcp.yml
- group: agent
  href: https://artifacts.apis.io/mavenir/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/mavenir/arazzo/mavenir-byon-place-and-manage-call.yml
  title: Place and manage a 1-1 VVoIP call (Mavenir BYON)
  type: Arazzo
  url: arazzo/mavenir-byon-place-and-manage-call.yml
- group: company
  title: ''
  type: Website
  url: https://www.mavenir.com/
- group: company
  title: ''
  type: About
  url: https://www.mavenir.com/about/
- group: other
  title: ''
  type: Portfolio
  url: https://www.mavenir.com/portfolio/mavapps/
- group: company
  title: ''
  type: Newsroom
  url: https://www.mavenir.com/newsroom/
- group: operate
  title: ''
  type: PressReleases
  url: https://www.mavenir.com/press-releases/
- group: operate
  title: ''
  type: Contact
  url: https://www.mavenir.com/contact-us/
- group: start
  title: ''
  type: SupportPortal
  url: https://support.mavenir.com/
- group: operate
  title: ''
  type: Support
  url: https://support.mavenir.com/
- group: company
  title: ''
  type: Blog
  url: https://www.mavenir.com/newsroom/blog/
- group: company
  title: ''
  type: BlogRSS
  url: https://www.mavenir.com/newsroom/blog/feed/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/mavenir
- group: commercial
  title: ''
  type: Privacy
  url: https://www.mavenir.com/data-privacy-notice/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.mavenir.com/terms-use/
- group: auth
  title: ''
  type: Compliance
  url: https://www.mavenir.com/regulatory-compliance/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/mavenir
- group: other
  title: ''
  type: Standards
  url: https://github.com/camaraproject/WebRTC
- group: other
  title: ''
  type: Standards
  url: https://github.com/camaraproject/Governance/blob/main/PARTICIPANTS.MD
- group: commercial
  href: https://artifacts.apis.io/mavenir/terms/mavenir-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/mavenir-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/mavenir/privacy/mavenir-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/mavenir-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/mavenir/eligibility/mavenir-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/mavenir-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/mavenir/data-license/mavenir-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/mavenir-data-license.yml
- group: company
  title: ''
  type: Website
  url: https://www.mavenir.com
coverage:
  checked: '2026-12-10'
  detail: The provider's website offers no machine‑readable API documentation or spec files.
  evidence:
  - status: 200
    url: https://www.mavenir.com/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-07-25'
description: 'Mavenir is a US-headquartered (Richardson, Texas) cloud-native telecom network software vendor that builds the software operators run rather than a network or a developer platform of its own. Its portfolio spans Open RAN and vRAN (MAVair), converged packet core and cloud-native IMS (MAVcore), messaging, fraud and security applications, the Mavenir Digital Enablement (MDE) BSS and converged charging stack (MAVapps), private networks, MEC and an Intelligent IoT Platform (MAVedge). In the telecom value chain Mavenir sits upstream of the carrier — it supplies the Combo NEF/SCEF network-exposure function and the BSS that a mobile operator uses to expose and monetize CAMARA and GSMA Open Gateway network APIs, but it does not expose those APIs to developers itself. Its API posture is accordingly partner-gated and sales-led: there is no developer portal at any developer/docs/api subdomain, no self-serve signup, no sandbox, and no downloadable specification on mavenir.com; the only
  login-bearing surface, support.mavenir.com, is an ADFS-protected customer support wall. What Mavenir does publish is standards work — it is an active CAMARA participant with eleven named individuals in CAMARA governance, is listed in the CAMARA landscape as a Network Capability Solution Provider, co-maintains the camaraproject/WebRTC sandbox API repository (two of the four CODEOWNERS are Mavenir engineers), contributed its own Bring Your Own Number (BYON) OpenAPI definitions to the CAMARA API Backlog, and holds TM Forum Open API Platinum conformance with 20+ certified Open APIs on the MDE BSS platform. Developers reach Mavenir-powered capability only through a carrier or through a channel partner such as Spry Fox Networks, never directly.'
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/apis-json-logo.jpg
json_schemas:
- name: PushInformation
  property_count: 6
  slug: mavenir-push-information
- name: RacmRequest
  property_count: 1
  slug: mavenir-racm-request
- name: RacmResponse
  property_count: 3
  slug: mavenir-racm-response
- name: ReceiverSessionStatus
  property_count: 6
  slug: mavenir-receiver-session-status
- name: VvoipSessionInformation
  property_count: 9
  slug: mavenir-vvoip-session-information
jsonld:
- class_count: 11
  name: Mavenir Context
  property_count: 24
  slug: mavenir-context
layout: provider
modified: '2026-07-25'
name: Mavenir
nav: Providers
network: true
overview: 'Mavenir publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 4 APIs, including One To One Call API, Push Token API, RACM API, and 1 more. Tagged areas include Telecommunications, United States, Network Vendor, Network APIs, and CAMARA.


  The Mavenir catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Mavenir''s developer surface includes authentication, support, engineering blog, privacy policy, and 41 more developer resources.'
random_paper: 34
rules:
- authorship: generated
  effective_rule_count: 98
  extends:
  - spectral:oas
  name: Mavenir API Rules
  rule_count: 57
  severity_counts:
    error: 50
    hint: 0
    info: 6
    warn: 1
  slug: mavenir-rules
score:
  band: developing
  composite: 45.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.04
      facet: regulatory
      mean: 20.4
      score: 34.0
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 44.1
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 45.43
  coverage:
    artifact_dirs: 35
    catalog_earned: 57.8
    catalog_earned_first_party: 0.0
    catalog_gap: 57.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 36.2
    contract_governance: 35.6
    contract_quality: 67.7
    developer_ergonomics: 32.0
    discoverability: 67.9
    operational_transparency: 19.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 45.4
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 3
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Telecommunications
    regime_id: telecommunications
    score: 34.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/mavenir/mavenir-2026-08-07T172126.png
security:
- kind: authentication
  name: Mavenir Authentication
  slug: mavenir-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Mavenir Domain Security
  slug: mavenir-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
skill_count: 2
skills:
- name: place-and-manage-a-1-1-vvoip-call-mavenir-byon
  slug: mavenir-place-vvoip-call
  url: https://artifacts.apis.io/mavenir/skills/mavenir-place-vvoip-call.md
- name: register-a-byon-client-and-keep-it-connected-mavenir-racm
  slug: mavenir-register-byon-client
  url: https://artifacts.apis.io/mavenir/skills/mavenir-register-byon-client.md
slug: mavenir
tags:
- Telecommunications
- United States
- Network Vendor
- Network APIs
- CAMARA
- Open Gateway
- BSS
- OSS
- TM Forum
- Open RAN
- 5G
- IMS
- Messaging
- Network Exposure Function
- Standards
website: https://www.mavenir.com/
---
