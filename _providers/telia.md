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
  - sandbox
  trial: false
  try_now: false
agent_readiness:
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: quarter
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: na
    dynamic_client_registration: false
    error_semantics: documented
    event_surface_described: verified
    idempotency: na
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 41.4
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Telia Company Agentic Access
  operation_count: 2
  slug: telia-agentic-access
  summary_line: 2 operations
api_count: 1
apis:
- description: 'LSO Sonata Geographic Address API allows a buyer to retrieve a geographic address from the seller database by address id and to validate geographic address data. Designed using TM Forum TMF673 as its '
  name: Telia LSO Sonata Geographic Address Management API
  slug: telia-lso-sonata-geographic-address-management-api
- description: Determines whether it is feasible for the seller to deliver a particular product to a particular geographic location, and manages create POQ, retrieve POQ list and retrieve POQ by identifier operation
  name: Telia LSO Sonata Product Offering Qualification API
  slug: telia-lso-sonata-product-offering-qualification-api
- description: Manages quote request and completion between seller and buyer for Telia operator customers and selected B2O products. Designed using TM Forum TMF648 as its template; firm quotes are handled today with
  name: Telia LSO Sonata Quote Management API
  slug: telia-lso-sonata-quote-management-api
- description: Creates product orders covering new, change, disconnect and suspend scenarios, with the current version focused on new order creation. Designed using TM Forum TMF622 Product Order as its template. Doc
  name: Telia LSO Sonata Order Management API
  slug: telia-lso-sonata-order-management-api
- description: Buyer-registered listener API for quote and order notifications — state change, create quote, attribute change and BAFO quotes — pushed from seller to buyer. This is the event surface of the LSO Sonat
  name: Telia LSO Sonata Notification API
  slug: telia-lso-sonata-notification-api
- description: 'CAMARA Quality on Demand (QoD) API listed on Telia''s CAMARA portal, allowing an application to request a higher-quality network connection. Named and described on the anonymously readable portal home '
  name: Telia CAMARA Quality on Demand API
  slug: telia-camara-quality-on-demand-api
- description: CAMARA Device Location API listed on Telia's CAMARA portal, allowing a caller to request the area in which a user device is located. Named on the public portal home page only; the anonymous API catalo
  name: Telia CAMARA Device Location API
  slug: telia-camara-device-location-api
- description: Ngmlc_Location_ProvideLocation service operation, invoked by a service consumer towards the ENL to request the geodetic location of a single device or to subscribe to tracking of one device. This is a
  name: Telia NGMLC Location API
  slug: telia-ngmlc-location-api
- description: A request mapper proxying requests to Telia Finland's internal Catalogue Service API, deliberately limiting and restricting the functionality present in the underlying catalogue service. Named and des
  name: Telia Finland Public Catalogue Service API
  slug: telia-finland-public-catalogue-service-api
- description: Manages business mobile subscriptions for Telia Finland customers — list subscription, get subscription, update subscription information, deactivate, reactivate and terminate. Named and described on t
  name: Telia Finland Mobile Subscription API
  slug: telia-finland-mobile-subscription-api
- description: Exposes available packages and products and allows ordering them for both new and existing mobile subscriptions at Telia Finland. Named and described on the public portal home page; specification behi
  name: Telia Finland Mobile Subscription Order Service API
  slug: telia-finland-mobile-subscription-order-service-api
- description: JSON REST API for submitting mobile-terminated SMS through the Telia Company Bulk Messaging Platform, with a Submit SMS message operation (POST ~/messages) and a Submit SMS content operation for custo
  name: Telia Bulk Messaging SMS REST API
  slug: telia-bulk-messaging-sms-rest-api
- description: The webhook half of Telia's Bulk Messaging REST surface. Customers must implement a Receive SMS (mobile originated) operation and a Receive delivery report (DLR) operation to accept callbacks pushed b
  name: Telia Bulk Messaging SMS Callback API
  slug: telia-bulk-messaging-sms-callback-api
- description: SMPP v3.4-style binary protocol interface into the Telia Company Bulk Messaging Platform, reached over TLS 1.2 or better at smpp.messaging.teliacompany.com port 3550 with SNI required. Supports bind_t
  name: Telia Bulk Messaging SMPP API
  slug: telia-bulk-messaging-smpp-api
- description: Bidirectional streaming gRPC service over HTTP/2 that forwards copies of the audio streams in Telia ACE contact-centre voice calls to a customer-implemented receiver, for transcription, summarisation,
  name: Telia ACE Audio Stream Forwarding API
  slug: telia-ace-audio-stream-forwarding-api
- description: Telia Tunnistus is Telia Finland's identification broker service — an OpenID Connect and OAuth 2.0 identity provider that brokers Finnish strong electronic identification. The OpenID discovery documen
  name: Telia Tunnistus Identification Broker
  slug: telia-tunnistus-identification-broker
- description: The REST API behind Telia ACE Knowledge (formerly Humany), the self-service knowledge and contact-deflection product inside the Telia ACE contact-centre suite. Telia documents it openly on GitHub — no
  name: Telia ACE Knowledge REST API
  slug: telia-ace-knowledge-rest-api
- description: The outbound webhook surface of Telia ACE Knowledge. A contact method of type Web service forwards an end user's form submission and the current ACE Knowledge parameter context to an external HTTP end
  name: Telia ACE Knowledge Contact Method WebHook
  slug: telia-ace-knowledge-contact-method-webhook
- description: Client-side and server-side REST interface that lets an end user communicate with a Telia ACE contact centre from the customer's own website. Telia publishes it in two versions — a Client version call
  name: Telia ACE Web API
  slug: telia-ace-web-api
- description: Integration API between the Telia ACE contact-centre platform and a customer's CRM system, used to drive agent-side integration such as surfacing and updating customer records against live interaction
  name: Telia ACE Agent API
  slug: telia-ace-agent-api
- description: Work-item management API for the Telia ACE contact centre, covering prioritisation, queue management and forwarding of tasks across the platform. Named and described on Telia's ACE marketplace; no spe
  name: Telia ACE Workitem API
  slug: telia-ace-workitem-api
- description: Screen-pop integration API for Telia ACE that automatically opens the matching customer profile in the agent's business system when an interaction arrives, which Telia states saves 10 to 20 seconds pe
  name: Telia ACE Screen Pop API
  slug: telia-ace-screen-pop-api
- description: 'Export API against Telia ACE Interaction View that allows content and data from recorded contact-centre interactions to be exported to external systems for analytics, quality management or archiving. '
  name: Telia ACE Interaction View API
  slug: telia-ace-interaction-view-api
- baseURL: https://api-garden.teliacompany.com/v1/api/mef/geographicSiteManagement
  baseurl_source: declared
  description: Retrieves a list of geographic sites based on the provided site id or other fields.
  name: Telia Company List Geographic Site API
  phrasing_intents:
  - id: listGeographicSite
    intent: List geographic sites
    question: Which geographic sites exist in a country?
  phrasing_ops: 1
  slug: telia-listgeographicsite-api
- baseURL: https://api-garden.teliacompany.com/v1/api/mef/geographicSiteManagement
  baseurl_source: declared
  description: Retrieves detailed information for a specific geographic site using its ID.
  name: Telia Company Retrieve Geographic Site API
  phrasing_intents:
  - id: retrieveGeographicSite
    intent: Get a geographic site by ID
    question: How do I look up a geographic site by its ID?
  phrasing_ops: 1
  slug: telia-retrievegeographicsite-api
artifact_total: 38
asyncapis:
- description: ''
  name: Telia Webhooks
  slug: telia-webhooks
collections:
- collection_type: open
  name: B2X-Global-SiteManagement-API-v1
  slug: open-telia-lso-sonata-site-management
common:
- group: design
  href: https://artifacts.apis.io/telia/rules/telia-rules.yml
  title: ''
  type: Spectral
  url: rules/telia-rules.yml
- group: design
  href: https://artifacts.apis.io/telia/json-ld/telia-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/telia-context.jsonld
- group: design
  href: https://artifacts.apis.io/telia/vocabulary/telia-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/telia-vocabulary.yml
- group: operate
  href: https://artifacts.apis.io/telia/lifecycle/telia-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/telia-lifecycle.yml
- group: other
  href: https://artifacts.apis.io/telia/hosts/telia-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/telia-hosts.yml
- group: build
  href: https://artifacts.apis.io/telia/integrations/telia-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/telia-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/telia/vendors/telia-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/telia-vendors.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.teliacompany.com/en/category/privacy-and-security
- group: operate
  title: ''
  type: IssueTracker
  url: https://github.com/telia-oss/ace-audio-stream-forwarding-api/issues
- group: operate
  title: ''
  type: Releases
  url: https://github.com/telia-oss/ace-audio-stream-forwarding-api/releases
- group: docs
  title: ''
  type: ContributionGuide
  url: https://github.com/telia-oss/ace-audio-stream-forwarding-api/blob/main/CONTRIBUTING.md
- group: agent
  href: https://artifacts.apis.io/telia/skills/telia-lso-site-lookup.md
  title: ''
  type: AgentSkill
  url: skills/telia-lso-site-lookup.md
- group: agent
  href: https://artifacts.apis.io/telia/agentic-access/telia-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/telia-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/telia/security/telia-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/telia-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/telia/security/telia-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/telia-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/telia/security/telia-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/telia-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/telia/authentication/telia-authentication.yml
  title: ''
  type: Authentication
  url: authentication/telia-authentication.yml
- group: auth
  href: https://artifacts.apis.io/telia/scopes/telia-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/telia-scopes.yml
- group: build
  href: https://artifacts.apis.io/telia/cli/telia-cli.yml
  title: ''
  type: CLI
  url: cli/telia-cli.yml
- group: design
  href: https://artifacts.apis.io/telia/components/telia-components.yml
  title: ''
  type: Components
  url: components/telia-components.yml
- group: agent
  href: https://artifacts.apis.io/telia/well-known/telia-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/telia-well-known.yml
- group: agent
  href: https://artifacts.apis.io/telia/mcp/telia-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/telia-mcp.yml
- group: other
  href: https://artifacts.apis.io/telia/overlays/telia-lso-sonata-site-management-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/telia-lso-sonata-site-management-overlay.yaml
- group: design
  href: https://artifacts.apis.io/telia/conformance/telia-conformance.yml
  title: ''
  type: Conformance
  url: conformance/telia-conformance.yml
- group: design
  href: https://artifacts.apis.io/telia/errors/telia-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/telia-problem-types.yml
- group: design
  href: https://artifacts.apis.io/telia/lifecycle/telia-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/telia-lifecycle.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://www.telia.se/support/driftinformation-mobilt
- group: operate
  href: https://artifacts.apis.io/telia/changelog/telia-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/telia-changelog.yml
- group: design
  href: https://artifacts.apis.io/telia/conventions/telia-conventions.yml
  title: ''
  type: Conventions
  url: conventions/telia-conventions.yml
- group: design
  href: https://artifacts.apis.io/telia/data-model/telia-data-model.yml
  title: ''
  type: DataModel
  url: data-model/telia-data-model.yml
- group: start
  href: https://artifacts.apis.io/telia/sandbox/telia-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/telia-sandbox.yml
- group: design
  href: https://artifacts.apis.io/telia/asyncapi/telia-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/telia-webhooks.yml
- group: agent
  href: https://artifacts.apis.io/telia/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: other
  href: https://artifacts.apis.io/telia/proto/telia-ace-audio-stream-forwarding-v1.proto
  title: ''
  type: Protobuf
  url: proto/telia-ace-audio-stream-forwarding-v1.proto
- group: company
  title: ''
  type: Website
  url: https://www.teliacompany.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.teliacompany.io/
- group: docs
  title: ''
  type: Documentation
  url: https://developer.teliacompany.io/
- group: start
  title: ''
  type: APIPortal
  url: https://camara.teliacompany.com/
- group: start
  title: ''
  type: APIPortal
  url: https://lso.teliacompany.com/
- group: start
  title: ''
  type: APIPortal
  url: https://developer.telia.fi/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/telia-oss
- group: operate
  title: ''
  type: Support
  url: mailto:camara@teliacompany.com
- group: operate
  title: ''
  type: Support
  url: mailto:mef-lso.team@teliacompanyspace.onmicrosoft.com
- group: start
  title: ''
  type: GettingStarted
  url: https://lso.teliacompany.com/get-started
- group: start
  title: ''
  type: SignUp
  url: https://lso.teliacompany.com/register
- group: company
  title: ''
  type: Blog
  url: https://ace-showcase.com/blog/
- group: docs
  title: ''
  type: APIReference
  url: https://cdn.messaging.teliacompany.com/documents/developer/index.html
created: '2026-07-25'
description: Telia Company is the Nordic and Baltic telecommunications group headquartered in Solna, Sweden, operating mobile and fixed networks in Sweden, Finland, Norway, Denmark, Lithuania, Latvia and Estonia, plus a global carrier and IoT business. As a mobile network operator it sits on the connectivity side of the telecom value chain rather than the developer-facing side, and its API posture reflects that split. Telia runs a real first-party developer hub at developer.teliacompany.io that fronts exactly two programmes — LSO Sonata (MEF/Mplify and TM Forum derived wholesale ordering APIs) and CAMARA (GSMA Open Gateway network APIs) — but both catalogs sit on Apigee portals that require an existing commercial agreement with Telia, a whitelisted corporate email domain and manual support approval before any specification or credential is issued. Only one OpenAPI definition is downloadable anonymously across the whole estate. Its CAMARA portal names Quality on Demand and Device Location
  but publishes nothing callable without login, and Telia reaches network-API developers mainly through Nokia's Network as Code aggregator platform rather than directly. The genuinely open surface is a public Bulk Messaging implementation guide covering an SMPP endpoint and an SMS REST API, and a gRPC audio-forwarding contract for its Telia ACE contact-centre product.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/apis-json-logo.jpg
json_schemas:
- name: GeographicSite
  property_count: 7
  slug: telia-geographic-site
- name: GeographicSiteSummary
  property_count: 4
  slug: telia-geographic-site-summary
jsonld:
- class_count: 14
  name: Telia Context
  property_count: 27
  slug: telia-context
layout: provider
modified: '2026-07-25'
name: Telia Company
nav: Providers
network: true
overview: 'Telia Company publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 25 APIs, including List Geographic Site API, Retrieve Geographic Site API, and 23 more. Tagged areas include Telecommunications, Sweden, Nordic, Baltics, and Mobile Network Operator.


  The Telia Company catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Telia Company''s developer surface includes authentication, CLI, changelog, sandbox, documentation, support, getting-started guide, and 40 more developer resources.'
random_paper: 7
rules:
- authorship: generated
  effective_rule_count: 102
  extends:
  - spectral:oas
  name: Telia Company API Rules
  rule_count: 61
  severity_counts:
    error: 59
    hint: 0
    info: 1
    warn: 1
  slug: telia-rules
scopes:
- name: Telia Company Scopes
  scope_count: 2
  slug: telia-scopes
  summary_line: 2 scopes · clientCredentials/authorizationCode
score:
  band: developing
  composite: 52.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.3
      facet: regulatory
      mean: 20.4
      score: 42.4
      weight: 0.15
    base: 48.77
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 52.07
  coverage:
    artifact_dirs: 40
    catalog_earned: 54.2
    catalog_earned_first_party: 0.0
    catalog_gap: 60.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 7.3
  facets:
    access_clarity: 8.5
    contract_governance: 35.6
    contract_quality: 68.0
    developer_ergonomics: 63.3
    discoverability: 57.1
    operational_transparency: 57.1
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - sweden
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - nordics
  previous_composite: 44.8
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 2
    mcp: derived
    skills: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Telecommunications
    regime_id: telecommunications
    score: 42.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: rising
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/telia/telia-2026-08-17T082306.png
security:
- kind: authentication
  name: Telia Company Authentication
  slug: telia-authentication
  summary_line: oauth2/http-basic/mutualTLS/openIdConnect/ip-allowlist/smpp-bind · 8 schemes
- kind: domain-security
  name: Telia Company Domain Security
  slug: telia-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Telia Company Vulnerability Disclosure
  slug: telia-vulnerability-disclosure
  summary_line: no policy recorded
skill_count: 2
skills:
- name: telia-lso-site-lookup
  slug: telia-lso-site-lookup
  url: https://artifacts.apis.io/telia/skills/telia-lso-site-lookup.md
- name: telia-send-bulk-sms
  slug: telia-send-bulk-sms
  url: https://artifacts.apis.io/telia/skills/telia-send-bulk-sms.md
slug: telia
tags:
- Telecommunications
- Sweden
- Nordic
- Baltics
- Mobile Network Operator
- Network APIs
- CAMARA
- Open Gateway
- Messaging
- SMS
- SMPP
- IoT
- 5G
- Broadband
- Identity Verification
- BSS
- OSS
- TM Forum
- MEF
- Standards
website: https://www.teliacompany.com/
---
