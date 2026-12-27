---
access_model:
  confidence: low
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
    pagination_ratio: false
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
  score: 28.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 12
  human_in_the_loop: 0
  name: Tradeverifyd Agentic Access
  operation_count: 56
  slug: tradeverifyd-agentic-access
  summary_line: 56 operations · 12 acting
api_count: 2
apis:
- baseURL: https://api.tradeverifyd.com
  baseurl_source: declared
  description: Operations involving documents
  name: Tradeverifyd Documents API
  slug: tradeverifyd-documents-api
- baseURL: https://api.tradeverifyd.com
  baseurl_source: declared
  description: Operations involving entities. Entities encompass a range of organizations and individuals, primarily focusing on companies. This section provides functionalities to manage and interact with informati
  name: Tradeverifyd Entity API
  slug: tradeverifyd-entity-api
- baseURL: https://api.tradeverifyd.com
  baseurl_source: declared
  description: Flags impacting an entity
  name: Tradeverifyd Flags API
  slug: tradeverifyd-flags-api
- baseURL: https://api.tradeverifyd.com
  baseurl_source: declared
  description: The Organizations API from Tradeverifyd — 1 operation(s) for organizations.
  name: Tradeverifyd Organizations API
  slug: tradeverifyd-organizations-api
- baseURL: https://api.tradeverifyd.com
  baseurl_source: declared
  description: Relationships between entities
  name: Tradeverifyd Relationships API
  slug: tradeverifyd-relationships-api
- baseURL: https://api.tradeverifyd.com
  baseurl_source: declared
  description: Access detailed Tradeverifyd reports. These comprehensive reports offer an in-depth analysis of suppliers, complete with compliance scoring to highlight potential trade-related issues. Utilize these r
  name: Tradeverifyd Reports API
  slug: tradeverifyd-reports-api
- baseURL: https://api.tradeverifyd.com
  baseurl_source: declared
  description: 'Manage and retrieve events related to entities. This includes real-time updates on critical incidents like supply chain disruptions, compliance issues, or significant changes affecting entities. Stay '
  name: Tradeverifyd Risk Events API
  slug: tradeverifyd-risk-events-api
- baseURL: http://127.0.0.1:56177
  baseurl_source: contract
  description: SCRAPI related http resources
  name: Tradeverifyd SCITT Reference APIs API
  slug: tradeverifyd-scitt-reference-apis-api
- baseURL: https://api.tradeverifyd.com
  baseurl_source: declared
  description: Operations involving shipments
  name: Tradeverifyd Shipments API
  slug: tradeverifyd-shipments-api
- baseURL: https://api.tradeverifyd.com
  baseurl_source: declared
  description: System operations and monitoring
  name: Tradeverifyd System API
  slug: tradeverifyd-system-api
- baseURL: http://127.0.0.1:56177
  baseurl_source: contract
  description: Auxillary resources for securing and analyzing supply chain artifacts
  name: Tradeverifyd Transparency Log API
  slug: tradeverifyd-transparency-log-api
- baseURL: https://api.tradeverifyd.com
  baseurl_source: declared
  description: The US Customs API from Tradeverifyd — 1 operation(s) for us customs.
  name: Tradeverifyd US Customs API
  slug: tradeverifyd-us-customs-api
- baseURL: https://api.tradeverifyd.com
  baseurl_source: declared
  description: Operations involving verifiable credentials
  name: Tradeverifyd Verifiable Credentials API
  slug: tradeverifyd-verifiable-credentials-api
artifact_total: 34
collections:
- collection_type: open
  name: Tradeverifyd Documents API
  slug: open-tradeverifyd-documents-api
- collection_type: open
  name: Tradeverifyd Documents Entity API
  slug: open-tradeverifyd-entity-api
- collection_type: open
  name: Tradeverifyd Documents Flags API
  slug: open-tradeverifyd-flags-api
- collection_type: open
  name: Tradeverifyd Documents Organizations API
  slug: open-tradeverifyd-organizations-api
- collection_type: open
  name: Tradeverifyd Documents Relationships API
  slug: open-tradeverifyd-relationships-api
- collection_type: open
  name: Tradeverifyd Documents Reports API
  slug: open-tradeverifyd-reports-api
- collection_type: open
  name: Tradeverifyd Documents Risk Events API
  slug: open-tradeverifyd-risk-events-api
- collection_type: open
  name: Tradeverifyd Documents SCITT Reference APIs API
  slug: open-tradeverifyd-scitt-reference-apis-api
- collection_type: open
  name: Tradeverifyd Documents Shipments API
  slug: open-tradeverifyd-shipments-api
- collection_type: open
  name: Tradeverifyd Documents System API
  slug: open-tradeverifyd-system-api
- collection_type: open
  name: Tradeverifyd Documents Transparency Log API
  slug: open-tradeverifyd-transparency-log-api
- collection_type: open
  name: Tradeverifyd Documents US Customs API
  slug: open-tradeverifyd-us-customs-api
- collection_type: open
  name: Tradeverifyd Documents Verifiable Credentials API
  slug: open-tradeverifyd-verifiable-credentials-api
common:
- group: other
  href: https://artifacts.apis.io/tradeverifyd/capabilities/tradeverifyd-capability-edges.yml
  title: Tradeverifyd Business Capability Map
  type: CapabilityMap
  url: capabilities/tradeverifyd-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/tradeverifyd/overlays/tradeverifyd-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/tradeverifyd-openapi-overlay.yaml
- group: company
  title: ''
  type: Website
  url: https://tradeverifyd.com/
- group: docs
  title: ''
  type: Documentation
  url: https://api.tradeverifyd.com/v1/docs
- group: docs
  title: ''
  type: APIReference
  url: https://api.tradeverifyd.com/v1/docs
- group: start
  title: ''
  type: GettingStarted
  url: https://github.com/tradeverifyd/docs_examples
- group: operate
  title: ''
  type: Support
  url: mailto:support@tradeverifyd.com
- group: company
  title: ''
  type: Blog
  url: https://tradeverifyd.com/resources/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/tradeverifyd
- group: operate
  title: ''
  type: StatusPage
  url: https://status.tradeverifyd.com/
- group: start
  title: ''
  type: Login
  url: https://app.tradeverifyd.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://tradeverifyd.com/terms-of-service/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://tradeverifyd.com/privacy-policy/
- group: build
  href: https://artifacts.apis.io/tradeverifyd/postman/tradeverifyd-shipments-cbp-postman-collection.json
  title: ''
  type: Postman
  url: postman/tradeverifyd-shipments-cbp-postman-collection.json
- group: build
  href: https://artifacts.apis.io/tradeverifyd/examples/tradeverifyd-entities-by-flag-type-guide.md
  title: ''
  type: Examples
  url: examples/tradeverifyd-entities-by-flag-type-guide.md
- group: auth
  href: https://artifacts.apis.io/tradeverifyd/authentication/tradeverifyd-authentication.yml
  title: ''
  type: Authentication
  url: authentication/tradeverifyd-authentication.yml
- group: auth
  href: https://artifacts.apis.io/tradeverifyd/security/tradeverifyd-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/tradeverifyd-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/tradeverifyd/security/tradeverifyd-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/tradeverifyd-trust-center.yml
- group: agent
  href: https://artifacts.apis.io/tradeverifyd/agentic-access/tradeverifyd-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/tradeverifyd-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/tradeverifyd/lifecycle/tradeverifyd-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/tradeverifyd-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/tradeverifyd/conventions/tradeverifyd-conventions.yml
  title: ''
  type: Conventions
  url: conventions/tradeverifyd-conventions.yml
- group: design
  href: https://artifacts.apis.io/tradeverifyd/errors/tradeverifyd-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/tradeverifyd-problem-types.yml
- group: design
  href: https://artifacts.apis.io/tradeverifyd/conformance/tradeverifyd-conformance.yml
  title: ''
  type: Conformance
  url: conformance/tradeverifyd-conformance.yml
- group: design
  href: https://artifacts.apis.io/tradeverifyd/data-model/tradeverifyd-data-model.yml
  title: ''
  type: DataModel
  url: data-model/tradeverifyd-data-model.yml
- group: agent
  href: https://artifacts.apis.io/tradeverifyd/mcp/tradeverifyd-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/tradeverifyd-mcp.yml
- group: agent
  href: https://artifacts.apis.io/tradeverifyd/llms/tradeverifyd-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/tradeverifyd-llms.txt
- group: agent
  href: https://artifacts.apis.io/tradeverifyd/well-known/tradeverifyd-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/tradeverifyd-well-known.yml
- group: agent
  href: https://artifacts.apis.io/tradeverifyd/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: docs
  href: https://artifacts.apis.io/tradeverifyd/openapi/_original/tradeverifyd-transparency-service-openapi.yaml
  title: SCITT Transparency Service (reference implementation, self-hosted)
  type: OpenAPI
  url: openapi/_original/tradeverifyd-transparency-service-openapi.yaml
- group: commercial
  href: https://artifacts.apis.io/tradeverifyd/terms/tradeverifyd-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/tradeverifyd-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/tradeverifyd/privacy/tradeverifyd-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/tradeverifyd-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/tradeverifyd/compliance/tradeverifyd-compliance.yml
  title: ''
  type: Attestations
  url: compliance/tradeverifyd-compliance.yml
- group: docs
  href: https://artifacts.apis.io/tradeverifyd/ai-preferences/tradeverifyd-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/tradeverifyd-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/tradeverifyd/data-license/tradeverifyd-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/tradeverifyd-data-license.yml
created: '2026-07-17'
description: Tradeverifyd is a supply chain intelligence platform, formed by the combination of Transmute and mesur.io and backed by Techstars, that screens suppliers against 200+ global data sources, maps multi-tier supplier relationship graphs, monitors global risk events, and issues W3C Verifiable Credentials that can be presented to US Customs (CBP). Its coverage spans UFLPA, EU CSDDD, UK Modern Slavery Act, OFAC, EU/UN sanctions, NDAA, and EUDR. The v1 REST API exposes entity search and resolution, relationship graphs, flags, risk events, reports, shipments, supplier information requests, and verifiable-credential issuance, authenticated with an ocp-apim-subscription-key header.
image: https://app.tradeverifyd.com/tradeverifyd_logo.svg
layout: provider
modified: '2026-07-21'
name: Tradeverifyd
nav: Providers
network: true
overview: 'Tradeverifyd publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 13 APIs, including Documents API, Entity API, Flags API, and 10 more. Tagged areas include Supply Chain, Trade Compliance, Risk Management, Verifiable Credentials, and Customs.


  The Tradeverifyd catalog on APIs.io includes 1 Spectral governance ruleset.


  Tradeverifyd''s developer surface includes documentation, API reference, getting-started guide, support, engineering blog, code examples, authentication, and 27 more developer resources.'
random_paper: 9
rules:
- authorship: generated
  effective_rule_count: 113
  extends:
  - spectral:oas
  name: Tradeverifyd API Rules
  rule_count: 72
  severity_counts:
    error: 48
    hint: 0
    info: 9
    warn: 15
  slug: tradeverifyd-rules
score:
  band: developing
  composite: 45.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.58
      facet: regulatory
      mean: 15.1
      score: 25.6
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 44.83
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 45.7
  coverage:
    artifact_dirs: 33
    catalog_earned: 41.5
    catalog_earned_first_party: 0.0
    catalog_gap: 73.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 18.2
    contract_quality: 60.3
    developer_ergonomics: 37.8
    discoverability: 73.2
    operational_transparency: 19.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 45.7
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 13
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 25.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/tradeverifyd/tradeverifyd-2026-08-17T082420.png
security:
- kind: authentication
  name: Tradeverifyd Authentication
  slug: tradeverifyd-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Tradeverifyd Domain Security
  slug: tradeverifyd-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: trust-center
  name: Tradeverifyd Trust Center
  slug: tradeverifyd-trust-center
  summary_line: trust center published
skill_count: 3
skills:
- name: Map a multi-tier supplier graph and its flagged relationships
  slug: tradeverifyd-map-supplier-graph
  url: https://artifacts.apis.io/tradeverifyd/skills/tradeverifyd-map-supplier-graph.md
- name: Screen a supplier for supply chain risk
  slug: tradeverifyd-screen-supplier-risk
  url: https://artifacts.apis.io/tradeverifyd/skills/tradeverifyd-screen-supplier-risk.md
- name: Create a shipment, issue verifiable credentials, and submit to US CBP
  slug: tradeverifyd-shipment-cbp-credentials
  url: https://artifacts.apis.io/tradeverifyd/skills/tradeverifyd-shipment-cbp-credentials.md
slug: tradeverifyd
tags:
- Supply Chain
- Trade Compliance
- Risk Management
- Verifiable Credentials
- Customs
- Entity Resolution
- Logistics
website: https://tradeverifyd.com/
---
