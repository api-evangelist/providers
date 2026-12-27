---
access_model:
  confidence: high
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - security
  - sandbox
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
    pagination_ratio: paginated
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
  score: 34.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 13
  human_in_the_loop: 1
  name: Logius Agentic Access
  operation_count: 24
  slug: logius-agentic-access
  summary_line: 24 operations · 13 acting · 1 human-in-the-loop
api_count: 4
apis:
- description: Digipoort is the Logius electronic post office for exchanging messages between businesses and Dutch government bodies (e.g. Belastingdienst, SBR filings). Its WUS 2.0 SOAP interface for businesses off
  name: Digipoort WUS 2.0 voor bedrijven
  slug: digipoort-wus-2-0-bedrijven
- baseURL: https://dgp.procesinfrastructuur.nl/wus/2.0
  baseurl_source: declared
  description: The Announce API from Logius — 1 operation(s) for announce.
  name: Logius Announce API
  phrasing_intents:
  - id: announce
    intent: Announce a Peer's Manager address
    question: How does a Peer tell the Manager its address changed?
  phrasing_ops: 1
  slug: logius-announce-api
- baseURL: https://dgp.procesinfrastructuur.nl/wus/2.0
  baseurl_source: declared
  description: The Contracts API from Logius — 2 operation(s) for contracts.
  name: Logius Contracts API
  phrasing_intents:
  - id: submitContract
    intent: Submit a contract
    question: How do I submit a new contract to the FSC Manager?
  - id: getContracts
    intent: List contracts
    question: Which contracts have been submitted to the FSC Manager?
  - id: acceptContract
    intent: Accept a contract
    question: How do I accept a contract I received?
  phrasing_ops: 3
  slug: logius-contracts-api
- baseURL: https://dgp.procesinfrastructuur.nl/wus/2.0
  baseurl_source: declared
  description: The domains API from Logius — 2 operation(s) for domains.
  name: Logius Domains API
  phrasing_intents:
  - id: domains_list
    intent: List notification domains
    question: Which notification domains are defined in Logius?
  - id: domains_post
    intent: Define a notification domain
    question: How do I define a new domain for notifications?
  - id: domains_get
    intent: Get a notification domain
    question: What are the details of one notification domain?
  phrasing_ops: 3
  slug: logius-domains-api
- baseURL: https://dgp.procesinfrastructuur.nl/wus/2.0
  baseurl_source: declared
  description: The events API from Logius — 1 operation(s) for events.
  name: Logius Events API
  phrasing_intents:
  - id: events_post
    intent: Publish an event to the notification service
    question: How do I publish an event so subscribers get it when their subscription criteria are met?
  phrasing_ops: 1
  slug: logius-events-api
- baseURL: https://dgp.procesinfrastructuur.nl/wus/2.0
  baseurl_source: declared
  description: The manager API from Logius — 3 operation(s) for manager.
  name: Logius Manager API
  phrasing_intents:
  - id: rejectContract
    intent: Reject a contract
    question: How do I reject a contract I signed?
  - id: revokeContract
    intent: Revoke a contract
    question: How do I revoke a contract I no longer want?
  - id: getPeerInfo
    intent: Get the peer providing the manager
    question: Who is the peer that provides the manager?
  phrasing_ops: 3
  slug: logius-manager-api
- baseURL: https://dgp.procesinfrastructuur.nl/wus/2.0
  baseurl_source: declared
  description: The Peers API from Logius — 1 operation(s) for peers.
  name: Logius Peers API
  phrasing_intents:
  - id: getPeers
    intent: List known peers
    question: Which peers are known to the manager?
  phrasing_ops: 1
  slug: logius-peers-api
- baseURL: https://dgp.procesinfrastructuur.nl/wus/2.0
  baseurl_source: declared
  description: The Services API from Logius — 1 operation(s) for services.
  name: Logius Services API
  phrasing_intents:
  - id: getServices
    intent: List services the manager contracts with
    question: Which services does the manager have a contract with?
  phrasing_ops: 1
  slug: logius-services-api
- baseURL: https://dgp.procesinfrastructuur.nl/wus/2.0
  baseurl_source: declared
  description: The subscriptions API from Logius — 2 operation(s) for subscriptions.
  name: Logius Subscriptions API
  phrasing_intents:
  - id: subscriptions_list
    intent: List event delivery subscriptions
    question: Which event delivery subscriptions have I set up?
  - id: subscriptions_post
    intent: Subscribe to events
    question: How do I start receiving events at my own endpoint?
  - id: subscription_get
    intent: Get an event subscription
    question: What protocol and sink does a particular subscription use?
  - id: subscription_put
    intent: Replace an event subscription
    question: How do I overwrite an entire subscription with new settings?
  - id: subscription_patch
    intent: Patch an event subscription
    question: Can I change just the sink of an existing subscription?
  - id: subscription_delete
    intent: Delete an event subscription
    question: How do I stop receiving events by removing a subscription?
  phrasing_ops: 6
  slug: logius-subscriptions-api
- baseURL: https://dgp.procesinfrastructuur.nl/wus/2.0
  baseurl_source: declared
  description: The Terugmelding API from Logius — 1 operation(s) for terugmelding.
  name: Logius Terugmelding API
  phrasing_intents:
  - id: getTerugmelding
    intent: List back-meldingen
    question: Which back-meldingen have been submitted?
  - id: postTerugmelding
    intent: Submit a back-melding
    question: How do I report a back-melding on a registry record?
  phrasing_ops: 2
  slug: logius-terugmelding-api
- baseURL: https://dgp.procesinfrastructuur.nl/wus/2.0
  baseurl_source: declared
  description: The TerugmeldingStatus API from Logius — 1 operation(s) for terugmeldingstatus.
  name: Logius Terugmelding Status API
  phrasing_intents:
  - id: getTerugmeldingStatus
    intent: Get the status of a back-report
    question: Has my back-report been processed yet?
  phrasing_ops: 1
  slug: logius-terugmeldingstatus-api
- baseURL: https://dgp.procesinfrastructuur.nl/wus/2.0
  baseurl_source: declared
  description: The Token API from Logius — 1 operation(s) for token.
  name: Logius Token API
  phrasing_intents:
  - id: getToken
    intent: Get a JWT to connect to a service
    question: How do I get a JWT to authorize a connection to a service?
  phrasing_ops: 1
  slug: logius-token-api
- baseURL: https://dgp.procesinfrastructuur.nl/wus/2.0
  baseurl_source: declared
  description: The .well Known API from Logius — 1 operation(s) for .well known.
  name: Logius .well Known API
  phrasing_intents:
  - id: getJSONWebKeySet
    intent: Get the JWKS for verifying tokens
    question: Where do I get the public keys to verify JWTs issued by the service?
  phrasing_ops: 1
  slug: logius-well-known-api
- baseURL: https://oinregister.logius.nl/api/v1
  baseurl_source: declared
  description: The Heartbeat API from Logius — 1 operation(s) for heartbeat.
  name: Logius Heartbeat API
  slug: logius-heartbeat-api
- baseURL: https://oinregister.logius.nl/api/v1
  baseurl_source: declared
  description: The LaatsteWijziging API from Logius — 1 operation(s) for laatstewijziging.
  name: Logius Laatste Wijziging API
  slug: logius-laatstewijziging-api
- baseURL: https://oinregister.logius.nl/api/v1
  baseurl_source: declared
  description: The Openapi API from Logius — 1 operation(s) for openapi.
  name: Logius OpenAPI API
  slug: logius-openapi-api
- baseURL: https://oinregister.logius.nl/api/v1
  baseurl_source: declared
  description: The Openapi.json API from Logius — 1 operation(s) for openapi.json.
  name: Logius Openapi.json API
  slug: logius-openapi-json-api
- baseURL: https://oinregister.logius.nl/api/v1
  baseurl_source: declared
  description: The Organisaties API from Logius — 2 operation(s) for organisaties.
  name: Logius Organisaties API
  slug: logius-organisaties-api
artifact_total: 45
common:
- group: other
  href: https://artifacts.apis.io/logius/capabilities/logius-capability-edges.yml
  title: Logius Business Capability Map
  type: CapabilityMap
  url: capabilities/logius-capability-edges.yml
- group: auth
  href: https://artifacts.apis.io/logius/well-known/logius-www-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/logius-www-security.txt
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.logius.nl/domeinen/gegevensuitwisseling/digipoort/documentatie/gebruiksvoorwaarden-digipoort-wus-bedrijven
- group: start
  title: ''
  type: SignUp
  url: https://www.logius.nl/onze-dienstverlening/publicatie/register-van-overheidsorganisaties
- group: commercial
  href: https://artifacts.apis.io/logius/finops/logius-finops.yml
  title: ''
  type: FinOps
  url: finops/logius-finops.yml
- group: agent
  href: https://artifacts.apis.io/logius/agentic-access/logius-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/logius-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/logius/plans/logius-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/logius-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/logius/rules/logius-rules.yml
  title: ''
  type: Spectral
  url: rules/logius-rules.yml
- group: design
  href: https://artifacts.apis.io/logius/rules/logius-api-design-rules-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/logius-api-design-rules-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/logius/json-ld/logius-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/logius-context.jsonld
- group: design
  href: https://artifacts.apis.io/logius/vocabulary/logius-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/logius-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/logius/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/logius/data-model/logius-data-model.yml
  title: ''
  type: DataModel
  url: data-model/logius-data-model.yml
- group: design
  href: https://artifacts.apis.io/logius/components/logius-components.yml
  title: ''
  type: Components
  url: components/logius-components.yml
- group: operate
  href: https://artifacts.apis.io/logius/changelog/logius-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/logius-changelog.yml
- group: design
  href: https://artifacts.apis.io/logius/conventions/logius-conventions.yml
  title: ''
  type: Conventions
  url: conventions/logius-conventions.yml
- group: start
  href: https://artifacts.apis.io/logius/sandbox/logius-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/logius-sandbox.yml
- group: operate
  href: https://artifacts.apis.io/logius/lifecycle/logius-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/logius-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/logius/lifecycle/logius-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/logius-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/logius/errors/logius-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/logius-error-codes.yml
- group: design
  href: https://artifacts.apis.io/logius/errors/logius-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/logius-problem-types.yml
- group: design
  href: https://artifacts.apis.io/logius/conformance/logius-conformance.yml
  title: ''
  type: Conformance
  url: conformance/logius-conformance.yml
- group: other
  href: https://artifacts.apis.io/logius/overlays/logius-fsc-manager-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/logius-fsc-manager-overlay.yaml
- group: auth
  href: https://artifacts.apis.io/logius/well-known/logius-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/logius-security.txt
- group: auth
  href: https://artifacts.apis.io/logius/well-known/logius-logius-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/logius-logius-security.txt
- group: agent
  href: https://artifacts.apis.io/logius/well-known/logius-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/logius-well-known.yml
- group: other
  href: https://artifacts.apis.io/logius/hosts/logius-hosts.yml
  title: ''
  type: Hosts
  url: hosts/logius-hosts.yml
- group: other
  href: https://artifacts.apis.io/logius/vendors/logius-vendors.yml
  title: ''
  type: Vendors
  url: vendors/logius-vendors.yml
- group: build
  href: https://artifacts.apis.io/logius/packages/logius-packages.yml
  title: ''
  type: Packages
  url: packages/logius-packages.yml
- group: auth
  href: https://artifacts.apis.io/logius/authentication/logius-authentication.yml
  title: ''
  type: Authentication
  url: authentication/logius-authentication.yml
- group: auth
  href: https://artifacts.apis.io/logius/security/logius-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/logius-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/logius/security/logius-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/logius-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.logius.nl/
- group: docs
  title: NLgov REST API Design Rules
  type: Documentation
  url: https://logius-standaarden.github.io/API-Design-Rules/
- group: other
  title: ''
  type: APIStandards
  url: https://www.logius.nl/onze-dienstverlening/gegevensuitwisseling/api-standaarden
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Logius-standaarden
- group: company
  title: Actueel (news)
  type: Blog
  url: https://www.logius.nl/actueel
- group: operate
  title: ''
  type: Support
  url: https://www.logius.nl/contact
- group: operate
  title: Storingen en onderhoud (outages and maintenance)
  type: StatusPage
  url: https://www.logius.nl/storingen-en-onderhoud
- group: commercial
  title: Tarieven (service fees)
  type: Pricing
  url: https://www.logius.nl/zakendoen-met-logius/tarieven
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.logius.nl/privacyverklaring
- group: auth
  title: Kwetsbaarheden of problemen melden (vulnerability reporting)
  type: Security
  url: https://www.logius.nl/kwetsbaarheden-problemen-melden
- group: company
  title: ''
  type: About
  url: https://www.logius.nl/about-logius
- group: company
  title: ''
  type: LinkedIn
  url: https://nl.linkedin.com/company/logius
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/@Logius_minbzk
- group: design
  title: ''
  type: SpectralRules
  url: https://github.com/Logius-standaarden/API-Design-Rules/blob/27297e8e45282aeeddb31c011965b5e377b02d6f/media/linter.yaml
- group: other
  href: https://artifacts.apis.io/logius/privacy/logius-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/logius-privacy-policy.yml
created: '2026-10-09'
description: Logius is the digital government service organisation of the Dutch Ministry of the Interior and Kingdom Relations (Ministerie van Binnenlandse Zaken en Koninkrijksrelaties). It provides the shared ICT infrastructure and standards used by Dutch public service providers, including DigiD, eHerkenning, MijnOverheid, Digipoort, Digikoppeling, PKIoverheid and Standard Business Reporting, and it maintains the NL GOV REST API Design Rules and related API standards (with a Spectral linter ruleset) for the Dutch public sector.
finops:
- has_sources: true
  method: derived
  name: Logius Finops
  primary_unit: ''
  service_category: ''
  slug: logius-finops
  template: true
image: https://www.logius.nl/themes/custom/logius/logo.svg
json_schemas:
- name: contractContent
  property_count: 7
  slug: logius-contract-content
- name: contract
  property_count: 2
  slug: logius-contract
- name: Domain
  property_count: 5
  slug: logius-domain
- name: enabledExtensions
  property_count: 2
  slug: logius-enabled-extensions
- name: Event
  property_count: 16
  slug: logius-event
- name: jwks
  property_count: 1
  slug: logius-jwks
- name: oAuthGrantType
  property_count: 0
  slug: logius-o-auth-grant-type
- name: oAuthTokenType
  property_count: 0
  slug: logius-o-auth-token-type
- name: Ontvangen
  property_count: 4
  slug: logius-ontvangen
- name: peerID
  property_count: 0
  slug: logius-peer-id
- name: peer
  property_count: 3
  slug: logius-peer
- name: serviceListing
  property_count: 1
  slug: logius-service-listing
- name: SubscriptionRequest
  property_count: 10
  slug: logius-subscription-request
- name: Subscription
  property_count: 12
  slug: logius-subscription
- name: TerugMelding
  property_count: 2
  slug: logius-terug-melding
jsonld:
- class_count: 56
  name: Logius Context
  property_count: 101
  slug: logius-context
layout: provider
modified: '2026-10-09'
name: Logius
nav: Providers
network: true
overview: 'Logius publishes 4 API contracts, indexed on the [APIs.io](https://apis.io/) network as 18 APIs, including Announce API, Contracts API, Domains API, and 15 more. Tagged areas include Company, Government, Netherlands, API Standards, and API Design Rules.


  The Logius catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  Logius'' developer surface includes signup flow, changelog, sandbox, authentication, documentation, engineering blog, support, and 40 more developer resources.'
plans:
- name: Logius Plans Pricing
  plan_count: 4
  slug: logius-plans-pricing
random_paper: 19
rate_limits:
- limit_count: 0
  name: Logius Rate Limits
  slug: logius-rate-limits
rules:
- authorship: provider
  effective_rule_count: 65
  extends:
  - spectral:oas
  name: Logius — api design rules rules
  rule_count: 24
  severity_counts:
    error: 32
    hint: 0
    info: 0
    warn: 0
  slug: logius-api-design-rules-spectral-rules
- authorship: generated
  effective_rule_count: 94
  extends:
  - spectral:oas
  name: Logius API Rules
  rule_count: 53
  severity_counts:
    error: 38
    hint: 0
    info: 6
    warn: 9
  slug: logius-rules
score:
  band: strong
  composite: 57.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.97
      facet: regulatory
      mean: 13.3
      score: 33.1
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 54.98
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 57.25
  coverage:
    artifact_dirs: 40
    catalog_earned: 77.8
    catalog_earned_first_party: 12.0
    catalog_gap: 37.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 66.0
    contract_governance: 35.6
    contract_quality: 66.2
    developer_ergonomics: 36.6
    discoverability: 71.4
    operational_transparency: 50.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - netherlands
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - benelux
    - europe
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 57.2
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 50.0
      derived: 0
      marker_coverage: 29.4
      total: 17
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Government & Public Sector
    regime_id: government
    score: 33.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/logius/logius-2026-10-11T110547.png
security:
- kind: authentication
  name: Logius Authentication
  slug: logius-authentication
  summary_line: http/mutualTLS · 3 schemes
- kind: domain-security
  name: Logius Domain Security
  slug: logius-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Logius Vulnerability Disclosure
  slug: logius-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 2
skills:
- name: logius-fsc-contract-lifecycle
  slug: logius-fsc-contract-lifecycle
  url: https://artifacts.apis.io/logius/skills/logius-fsc-contract-lifecycle.md
- name: logius-notification-subscriptions
  slug: logius-notification-subscriptions
  url: https://artifacts.apis.io/logius/skills/logius-notification-subscriptions.md
slug: logius
tags:
- Company
- Government
- Netherlands
- API Standards
- API Design Rules
- Digital Identity
- Data Exchange
- Public Sector
website: https://www.logius.nl/
---
