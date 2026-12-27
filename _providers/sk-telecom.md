---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - rate-limits
  - security
  - sandbox
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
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
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 42.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 20
  human_in_the_loop: 0
  name: SK Telecom Agentic Access
  operation_count: 55
  slug: sk-telecom-agentic-access
  summary_line: 55 operations · 20 acting
api_count: 6
apis:
- description: Geovision is SK Telecom's flagship big-data API service, estimating floating population (footfall) from mobile network signalling. Documented on the SK open API portal; no downloadable OpenAPI was pub
  name: SK Telecom Geovision Floating Population API
  slug: sk-telecom-geovision-api
- description: Congestion data for every station and train on Seoul metropolitan subway lines 1 through 9 and the Shinbundang Line, including a station metadata/search operation. Documented on the SK open API portal
  name: SK Telecom Puzzle Subway Congestion API
  slug: sk-telecom-puzzle-subway-congestion-api
- description: Domestic travel analytics — traveller volume by destination, in-region dwell time, and traveller characteristics (gender, age band, companion type). Documented on the SK open API portal; no downloadab
  name: SK Telecom Puzzle Domestic Travel API
  slug: sk-telecom-puzzle-travel-api
- description: Restaurant rankings and analysis derived from call-volume statistics on SK Telecom's network. Documented on the SK open API portal; no downloadable OpenAPI was published for this product at the time o
  name: SK Telecom Puzzle Restaurant API
  slug: sk-telecom-puzzle-restaurant-api
- description: Private academy (hagwon) rankings and analysis derived from call-volume statistics on SK Telecom's network. Documented on the SK open API portal; no downloadable OpenAPI was published for this product
  name: SK Telecom Puzzle Academy API
  slug: sk-telecom-puzzle-academy-api
- description: SK Telecom's passwordless passkey authentication system for third-party services. The product page links an integration guide at api.passkey-sktelecom.com/docs/api.html; from outside Korea that host a
  name: Passkey by SK Telecom API
  slug: sk-telecom-passkey-api
- description: T ID is SK Telecom's federated identity service, the single sign-on used across SK Telecom and SK affiliate services with roughly 15 million registered users. Third parties integrate T ID login throug
  name: SK Telecom T ID Login API
  slug: sk-telecom-t-id-api
- description: Developer centre for NUGU, SK Telecom's Korean-language voice assistant platform, where third parties build and publish NUGU "plays". The portal is a single-page application; no OpenAPI or machine-rea
  name: NUGU Developers
  slug: sk-telecom-nugu-developers
- description: Quantum random number generation security chip and solution from SK Telecom, listed in the Authentication/Security category of the SK open API portal. Listed as a product rather than a documented REST
  name: SK Telecom QRNG
  slug: sk-telecom-qrng-api
- baseURL: https://apis.openapi.sk.com/puzzle/residence
  baseurl_source: contract
  description: The Apartment API from SK Telecom — 1 operation(s) for apartment.
  name: SK Telecom Apartment API
  slug: sk-telecom-apartment-api
- baseURL: https://apis.openapi.sk.com/puzzle/place
  baseurl_source: contract
  description: The Area Info API from SK Telecom — 1 operation(s) for area info.
  name: SK Telecom Area Info API
  slug: sk-telecom-area-info-api
- baseURL: https://apis.openapi.sk.com/api/ovs
  baseurl_source: contract
  description: The Company API from SK Telecom — 4 operation(s) for company.
  name: SK Telecom Company API
  slug: sk-telecom-company-api
- baseURL: https://apis.openapi.sk.com/puzzle/place
  baseurl_source: contract
  description: The Congestion API from SK Telecom — 6 operation(s) for congestion.
  name: SK Telecom Congestion API
  slug: sk-telecom-congestion-api
- baseURL: https://apis.openapi.sk.com/nugufacecan
  baseurl_source: contract
  description: The Detect API from SK Telecom — 1 operation(s) for detect.
  name: SK Telecom Detect API
  slug: sk-telecom-detect-api
- baseURL: https://apis.openapi.sk.com/api/ovs
  baseurl_source: contract
  description: The Device API from SK Telecom — 2 operation(s) for device.
  name: SK Telecom Device API
  slug: sk-telecom-device-api
- baseURL: https://apis.openapi.sk.com/nugufacecan
  baseurl_source: contract
  description: The Face API from SK Telecom — 2 operation(s) for face.
  name: SK Telecom Face API
  slug: sk-telecom-face-api
- baseURL: https://apis.openapi.sk.com/sigmeta
  baseurl_source: contract
  description: The Golf Swing Analyzer API from SK Telecom — 3 operation(s) for golf swing analyzer.
  name: SK Telecom Golf Swing Analyzer API
  slug: sk-telecom-golf-swing-analyzer-api
- baseURL: https://apis.openapi.sk.com/nugufacecan
  baseurl_source: contract
  description: The Group API from SK Telecom — 2 operation(s) for group.
  name: SK Telecom Group API
  slug: sk-telecom-group-api
- baseURL: https://apis.openapi.sk.com/nugufacecan
  baseurl_source: contract
  description: The Landmark API from SK Telecom — 1 operation(s) for landmark.
  name: SK Telecom Landmark API
  slug: sk-telecom-landmark-api
- baseURL: https://apis.openapi.sk.com/sigmeta
  baseurl_source: contract
  description: The License Plate Recognizer API from SK Telecom — 1 operation(s) for license plate recognizer.
  name: SK Telecom License Plate Recognizer API
  slug: sk-telecom-license-plate-recognizer-api
- baseURL: https://apis.openapi.sk.com/puzzle/residence
  baseurl_source: contract
  description: The Life style API from SK Telecom — 1 operation(s) for life style.
  name: SK Telecom Life style API
  slug: sk-telecom-life-style-api
- baseURL: https://apis.openapi.sk.com/api/ovs
  baseurl_source: contract
  description: The Message API from SK Telecom — 1 operation(s) for message.
  name: SK Telecom Message API
  slug: sk-telecom-message-api
- baseURL: https://apis.openapi.sk.com/puzzle/place
  baseurl_source: contract
  description: The Place API from SK Telecom — 2 operation(s) for place.
  name: SK Telecom Place API
  slug: sk-telecom-place-api
- baseURL: https://apis.openapi.sk.com/sigmeta
  baseurl_source: contract
  description: The Pose Estimation API from SK Telecom — 3 operation(s) for pose estimation.
  name: SK Telecom Pose Estimation API
  slug: sk-telecom-pose-estimation-api
- baseURL: https://apis.openapi.sk.com/nugufacecan
  baseurl_source: contract
  description: The Recognize API from SK Telecom — 1 operation(s) for recognize.
  name: SK Telecom Recognize API
  slug: sk-telecom-recognize-api
- baseURL: https://apis.openapi.sk.com/puzzle/residence
  baseurl_source: contract
  description: The Resident API from SK Telecom — 3 operation(s) for resident.
  name: SK Telecom Resident API
  slug: sk-telecom-resident-api
- baseURL: https://apis.openapi.sk.com/axtts
  baseurl_source: declared
  description: The Segmentation API from SK Telecom — 1 operation(s) for segmentation.
  name: SK Telecom Segmentation API
  slug: sk-telecom-segmentation-api
- baseURL: https://apis.openapi.sk.com/api/ovs
  baseurl_source: contract
  description: The Statistics API from SK Telecom — 3 operation(s) for statistics.
  name: SK Telecom Statistics API
  slug: sk-telecom-statistics-api
- baseURL: https://apis.openapi.sk.com/nugufacecan
  baseurl_source: contract
  description: The Subject API from SK Telecom — 2 operation(s) for subject.
  name: SK Telecom Subject API
  slug: sk-telecom-subject-api
- baseURL: https://apis.openapi.sk.com/axtts
  baseurl_source: declared
  description: The Tts API from SK Telecom — 1 operation(s) for tts.
  name: SK Telecom Tts API
  slug: sk-telecom-tts-api
- baseURL: https://apis.openapi.sk.com/puzzle/place
  baseurl_source: contract
  description: The Visit API from SK Telecom — 7 operation(s) for visit.
  name: SK Telecom Visit API
  slug: sk-telecom-visit-api
- baseURL: https://apis.openapi.sk.com/axtts
  baseurl_source: declared
  description: The Voice API from SK Telecom — 1 operation(s) for voice.
  name: SK Telecom Voice API
  slug: sk-telecom-voice-api
artifact_total: 74
collections:
- collection_type: open
  name: A.X tts
  slug: open-sk-telecom-ax-tts
- collection_type: open
  name: NUGU facecan
  slug: open-sk-telecom-facecan
- collection_type: open
  name: META
  slug: open-sk-telecom-meta
- collection_type: open
  name: OVS
  slug: open-sk-telecom-ovs
- collection_type: open
  name: 장소 혼잡도
  slug: open-sk-telecom-puzzle-place-congestion
- collection_type: open
  name: 주거 생활
  slug: open-sk-telecom-puzzle-residence
common:
- group: design
  href: https://artifacts.apis.io/sk-telecom/rules/sk-telecom-rules.yml
  title: ''
  type: Spectral
  url: rules/sk-telecom-rules.yml
- group: design
  href: https://artifacts.apis.io/sk-telecom/json-ld/sk-telecom-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/sk-telecom-context.jsonld
- group: design
  href: https://artifacts.apis.io/sk-telecom/vocabulary/sk-telecom-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/sk-telecom-vocabulary.yml
- group: other
  href: https://artifacts.apis.io/sk-telecom/hosts/sk-telecom-hosts.yml
  title: ''
  type: Hosts
  url: hosts/sk-telecom-hosts.yml
- group: build
  href: https://artifacts.apis.io/sk-telecom/integrations/sk-telecom-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/sk-telecom-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/sk-telecom/vendors/sk-telecom-vendors.yml
  title: ''
  type: Vendors
  url: vendors/sk-telecom-vendors.yml
- group: other
  href: https://artifacts.apis.io/sk-telecom/capabilities/sk-telecom-capability-edges.yml
  title: SK Telecom Business Capability Map
  type: CapabilityMap
  url: capabilities/sk-telecom-capability-edges.yml
- group: company
  title: ''
  type: BlogRSS
  url: https://news.sktelecom.com/feed
- group: other
  href: https://artifacts.apis.io/sk-telecom/overlays/sk-telecom-ax-tts-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/sk-telecom-ax-tts-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/sk-telecom/skills/sk-telecom-synthesize-korean-speech.md
  title: ''
  type: AgentSkill
  url: skills/sk-telecom-synthesize-korean-speech.md
- group: other
  href: https://artifacts.apis.io/sk-telecom/overlays/sk-telecom-facecan-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/sk-telecom-facecan-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/sk-telecom/skills/sk-telecom-enroll-and-recognize-a-face.md
  title: ''
  type: AgentSkill
  url: skills/sk-telecom-enroll-and-recognize-a-face.md
- group: other
  href: https://artifacts.apis.io/sk-telecom/overlays/sk-telecom-puzzle-place-congestion-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/sk-telecom-puzzle-place-congestion-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/sk-telecom/skills/sk-telecom-read-place-congestion.md
  title: ''
  type: AgentSkill
  url: skills/sk-telecom-read-place-congestion.md
- group: other
  href: https://artifacts.apis.io/sk-telecom/overlays/sk-telecom-puzzle-residence-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/sk-telecom-puzzle-residence-overlay.yaml
- group: other
  href: https://artifacts.apis.io/sk-telecom/overlays/sk-telecom-meta-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/sk-telecom-meta-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/sk-telecom/skills/sk-telecom-analyze-video-with-meta.md
  title: ''
  type: AgentSkill
  url: skills/sk-telecom-analyze-video-with-meta.md
- group: other
  href: https://artifacts.apis.io/sk-telecom/overlays/sk-telecom-ovs-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/sk-telecom-ovs-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/sk-telecom/agentic-access/sk-telecom-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/sk-telecom-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/sk-telecom/security/sk-telecom-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/sk-telecom-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/sk-telecom/authentication/sk-telecom-authentication.yml
  title: ''
  type: Authentication
  url: authentication/sk-telecom-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://www.sktelecom.com/
- group: start
  title: SK open API — operated by SK Telecom Co., Ltd.
  type: DeveloperPortal
  url: https://openapi.sk.com/
- group: start
  title: ''
  type: SignUp
  url: https://openapi.sk.com/user/signUp
- group: other
  title: ''
  type: SignIn
  url: https://openapi.sk.com/user/login
- group: operate
  title: ''
  type: Support
  url: https://openapi.sk.com/support/qna/qnaListView
- group: operate
  title: ''
  type: FAQ
  url: https://openapi.sk.com/faq
- group: commercial
  title: ''
  type: TermsOfService
  url: https://openapi.sk.com/stplat/usage/indexView
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://privacy.sktelecom.com/view.do?ctg=policy&name=policy
- group: company
  title: ''
  type: Blog
  url: https://news.sktelecom.com/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/sktelecom
- group: other
  title: ''
  type: OpenSource
  url: https://sktelecom.github.io/en/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/sk-telecom
- group: other
  title: ''
  type: Email
  url: mailto:skopenapi@sktelecom.com
- group: company
  title: T Open API via SK Telecom Open2U partner programme
  type: PartnerProgram
  url: https://open2u.sktelecom.com/web/WWO01N051X01.do
- group: other
  title: ''
  type: Enterprise
  url: https://www.sktenterprise.com/
- group: other
  title: SK Telecom listed as a CAMARA Project participant
  type: Standards
  url: https://github.com/camaraproject/Governance/blob/main/PARTICIPANTS.MD
- group: other
  title: GSMA Open Gateway organisation page for SK Telecom (HTTP 403 to anonymous probe)
  type: Standards
  url: https://www.gsma.com/solutions-and-impact/gsma-open-gateway/gsma_orgs/sk-telecom/
- group: other
  title: Bridge Alliance API Exchange — SK Telecom is an endorsing operator
  type: Aggregator
  url: https://www.bridgealliance.com/baex/
- group: other
  title: Aduna / SK telink MoU, 8 September 2025
  type: Aggregator
  url: https://adunaglobal.com/resources/news-aduna-and-sk-telink-announce-collaboration-to-bring-korea-into-the-global-network-api-ecosystem/
- group: docs
  title: SK open API product catalog and documentation
  type: Documentation
  url: https://openapi.sk.com/products/detail?linkMenuSeq=61
- group: operate
  title: SK open API 공지사항 — dated notice board where API changes are announced
  type: ChangeLog
  url: https://openapi.sk.com/support/notice/listView
- group: operate
  href: https://artifacts.apis.io/sk-telecom/changelog/sk-telecom-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/sk-telecom-changelog.yml
- group: design
  href: https://artifacts.apis.io/sk-telecom/lifecycle/sk-telecom-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/sk-telecom-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/sk-telecom/lifecycle/sk-telecom-lifecycle.yml
  title: Deprecations are announced on the portal notice board with no written policy and, on the 2026 evidence, roughly one day of notice; captured with the sunset events.
  type: Deprecation
  url: lifecycle/sk-telecom-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/sk-telecom/conventions/sk-telecom-conventions.yml
  title: ''
  type: Conventions
  url: conventions/sk-telecom-conventions.yml
- group: design
  href: https://artifacts.apis.io/sk-telecom/errors/sk-telecom-error-codes.yml
  title: SK open API gateway common error codes plus per-product error registries
  type: ErrorCatalog
  url: errors/sk-telecom-error-codes.yml
- group: design
  href: https://artifacts.apis.io/sk-telecom/errors/sk-telecom-problem-types.yml
  title: Error responses derived from the six OpenAPI documents
  type: ErrorCatalog
  url: errors/sk-telecom-problem-types.yml
- group: operate
  href: https://artifacts.apis.io/sk-telecom/rate-limits/sk-telecom-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/sk-telecom-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/sk-telecom/conformance/sk-telecom-conformance.yml
  title: ''
  type: Conformance
  url: conformance/sk-telecom-conformance.yml
- group: design
  href: https://artifacts.apis.io/sk-telecom/data-model/sk-telecom-data-model.yml
  title: No first-party SDK is published for any SK Telecom API (registries probed 2026-07-25)
  type: DataModel
  url: data-model/sk-telecom-data-model.yml
- group: start
  href: https://artifacts.apis.io/sk-telecom/sandbox/sk-telecom-sandbox.yml
  title: Try-it consoles only — no sandbox environment and no test credentials
  type: Sandbox
  url: sandbox/sk-telecom-sandbox.yml
- group: agent
  href: https://artifacts.apis.io/sk-telecom/well-known/sk-telecom-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/sk-telecom-well-known.yml
- group: agent
  href: https://artifacts.apis.io/sk-telecom/mcp/sk-telecom-mcp.yml
  title: Five live MCP endpoints on the SK Telecom documentation hubs (ReadMe-provided, tools/list auth-gated); no MCP server for the SK open API gateway itself
  type: MCPServer
  url: mcp/sk-telecom-mcp.yml
- group: agent
  href: https://artifacts.apis.io/sk-telecom/skills/_index.yml
  title: Four packaged Agent Skills grounded in verified operationIds
  type: AgentSkill
  url: skills/_index.yml
- group: other
  href: https://artifacts.apis.io/sk-telecom/privacy/sk-telecom-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/sk-telecom-privacy-policy.yml
coverage:
  checked: '2026-12-11'
  detail: SK open API portal returns HTML error pages and no machine‑readable OpenAPI spec.
  evidence:
  - status: 404
    url: https://openapi.sk.com/openapi.json
  - status: 403
    url: https://apis.openapi.sk.com/openapi.json
  reason: js-rendered-docs
  state: unreadable
created: '2026-07-25'
description: 'SK Telecom Co., Ltd. is South Korea''s largest mobile network operator, headquartered at SK T-Tower in Jung-gu, Seoul, and the telecom arm of SK Group. It runs the country''s largest 5G and LTE network, sells fixed broadband and IPTV through subsidiary SK Broadband, operates the T world retail and care channel, and has repositioned itself as an "AI company" around its A.X sovereign Korean LLM family, the NUGU voice assistant, and the A. (A dot) assistant. Its position in the telecom value chain is that of a facilities-based incumbent carrier: it owns the radio access network, spectrum, SIM base, and identity rails that the rest of the Korean digital economy authenticates against. Its API posture is split in an unusual way. SK Telecom does run a genuine, self-serve public developer portal — SK open API at openapi.sk.com, operated by SK Telecom Co., Ltd. — but what it publishes there is AI, big-data and mobility product APIs (speech synthesis, face recognition, congestion and
  floating-population analytics, video analysis), not network APIs. The legacy T developers subdomains developer.sktelecom.com and developers.sktelecom.com both resolve in DNS to 211.188.149.18 and refuse connections on port 443 — a dead developer programme with dangling hostnames. On the network-API side SK Telecom is a named CAMARA participant and appears in the CAMARA landscape as an operator, has an organisation page in GSMA''s Open Gateway directory, signed a domestic MoU with KT and LG Uplus in October 2024 to standardise six network APIs through Korea''s TTA, endorsed the Bridge Alliance API Exchange, and signed an MoU with Aduna through subsidiary SK telink in September 2025 — but no CAMARA endpoint (Number Verification, SIM Swap, KYC Match, Quality on Demand) is callable from any SK Telecom-operated developer portal. Developers who want SK Telecom network capability reach it through aggregators — Bridge Alliance BAEx on Singtel''s Paragon platform, surfaced through Nokia''s Network
  as Code developer portal, or Aduna — not from SK Telecom directly.'
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/apis-json-logo.jpg
json_schemas:
- name: AptMoveStatMonthly
  property_count: 6
  slug: sk-telecom-apt-move-stat-monthly
- name: AptPoiRateStatMonthly
  property_count: 6
  slug: sk-telecom-apt-poi-rate-stat-monthly
- name: AptResidentDemoStatMonthly
  property_count: 6
  slug: sk-telecom-apt-resident-demo-stat-monthly
- name: AptResidentFeatureStatMonthly
  property_count: 6
  slug: sk-telecom-apt-resident-feature-stat-monthly
- name: Apt
  property_count: 2
  slug: sk-telecom-apt
- name: AptSchoolStatMonthly
  property_count: 7
  slug: sk-telecom-apt-school-stat-monthly
- name: AptSubwayStationStatMonthly
  property_count: 8
  slug: sk-telecom-apt-subway-station-stat-monthly
- name: AptSubwayUseRateStatMonthly
  property_count: 6
  slug: sk-telecom-apt-subway-use-rate-stat-monthly
- name: AptWorkplaceStatMonthly
  property_count: 6
  slug: sk-telecom-apt-workplace-stat-monthly
- name: AptYpRateStatMonthly
  property_count: 6
  slug: sk-telecom-apt-yp-rate-stat-monthly
- name: AreaBizCategory
  property_count: 6
  slug: sk-telecom-area-biz-category
- name: AreaCongestionRawHourly
  property_count: 3
  slug: sk-telecom-area-congestion-raw-hourly
- name: AreaCongestionRltm
  property_count: 3
  slug: sk-telecom-area-congestion-rltm
- name: AreaCongestionStatHourly
  property_count: 5
  slug: sk-telecom-area-congestion-stat-hourly
- name: Area
  property_count: 2
  slug: sk-telecom-area
- name: AreaVisitorCountRawDaily
  property_count: 5
  slug: sk-telecom-area-visitor-count-raw-daily
- name: AreaVisitorDistance
  property_count: 5
  slug: sk-telecom-area-visitor-distance
- name: AreaVisitorSeg
  property_count: 5
  slug: sk-telecom-area-visitor-seg
- name: AreaVisitorType
  property_count: 5
  slug: sk-telecom-area-visitor-type
- name: PoiCongestionRltm
  property_count: 3
  slug: sk-telecom-poi-congestion-rltm
- name: PoiCongestionStatHourly
  property_count: 5
  slug: sk-telecom-poi-congestion-stat-hourly
- name: Poi
  property_count: 2
  slug: sk-telecom-poi
- name: PoiVisitorCountRawDaily
  property_count: 5
  slug: sk-telecom-poi-visitor-count-raw-daily
- name: PoiVisitorDistance
  property_count: 5
  slug: sk-telecom-poi-visitor-distance
- name: ResponseStatus
  property_count: 3
  slug: sk-telecom-response-status
jsonld:
- class_count: 42
  name: Sk Telecom Context
  property_count: 43
  slug: sk-telecom-context
layout: provider
mcp_servers:
- description: SK Telecom does not author or operate an MCP server for its APIs. It does, however, publish every API reference on the ReadMe documentation platform, and each of the five SK open API documentation hub
  name: Five live MCP endpoints on the SK Telecom documentation hubs (ReadMe-provided, tools/list auth-gated); no MCP server for the SK open API gateway itself
  slug: five-live-mcp-endpoints-on-the-sk-telecom-documentation-hubs-readme-provided-tools-list-auth-gated-no-mcp-server-for-the-sk-open-api-gateway-itself
modified: '2026-10-06'
name: SK Telecom
nav: Providers
network: true
overview: 'SK Telecom publishes 6 API contracts, indexed on the [APIs.io](https://apis.io/) network as 32 APIs, including Apartment API, Area Info API, Company API, and 29 more. Tagged areas include Telecommunications, South Korea, Mobile Network Operator, Network APIs, and CAMARA.


  The SK Telecom catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  SK Telecom''s developer surface includes authentication, signup flow, support, FAQ, engineering blog, documentation, changelog, and 49 more developer resources.'
random_paper: 12
rate_limits:
- limit_count: 0
  name: SK Telecom Rate Limits
  slug: sk-telecom-rate-limits
rules:
- authorship: generated
  effective_rule_count: 90
  extends:
  - spectral:oas
  name: SK Telecom API Rules
  rule_count: 49
  severity_counts:
    error: 35
    hint: 0
    info: 2
    warn: 12
  slug: sk-telecom-rules
score:
  band: developing
  composite: 49.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.76
      facet: regulatory
      mean: 20.4
      score: 15.3
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 51.04
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 49.57
  coverage:
    artifact_dirs: 37
    catalog_earned: 60.8
    catalog_earned_first_party: 0.0
    catalog_gap: 54.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 31.9
    contract_governance: 22.0
    contract_quality: 70.5
    developer_ergonomics: 69.1
    discoverability: 71.7
    operational_transparency: 26.2
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - south-korea
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - japan-korea
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 49.6
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 23
    mcp: first-party
    skills: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Telecommunications
    regime_id: telecommunications
    score: 15.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/sk-telecom/sk-telecom-2026-08-17T081910.png
security:
- kind: authentication
  name: SK Telecom Authentication
  slug: sk-telecom-authentication
  summary_line: apiKey · 2 schemes
- kind: domain-security
  name: SK Telecom Domain Security
  slug: sk-telecom-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 4
skills:
- name: analyze-video-and-images-with-sk-telecom-meta
  slug: sk-telecom-analyze-video-with-meta
  url: https://artifacts.apis.io/sk-telecom/skills/sk-telecom-analyze-video-with-meta.md
- name: enroll-and-recognize-a-face-with-sk-telecom-a-facecan
  slug: sk-telecom-enroll-and-recognize-a-face
  url: https://artifacts.apis.io/sk-telecom/skills/sk-telecom-enroll-and-recognize-a-face.md
- name: read-place-and-commercial-area-congestion-from-sk-telecom-geovis
  slug: sk-telecom-read-place-congestion
  url: https://artifacts.apis.io/sk-telecom/skills/sk-telecom-read-place-congestion.md
- name: synthesize-korean-speech-with-sk-telecom-a-x-tts
  slug: sk-telecom-synthesize-korean-speech
  url: https://artifacts.apis.io/sk-telecom/skills/sk-telecom-synthesize-korean-speech.md
slug: sk-telecom
tags:
- Telecommunications
- South Korea
- Mobile Network Operator
- Network APIs
- CAMARA
- Open Gateway
- 5G
- Identity Verification
- SIM Swap
- Artificial Intelligence
- Location
- Big Data
website: https://www.sktelecom.com/
---
