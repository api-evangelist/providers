---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Open access
  onboarding: open
  pricing: freemium
  public: true
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-native
  dimensions:
    agent_card: conformant
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: na
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: na
    markdown_negotiation: true
    mcp_registry_listing: hosted
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: paginated
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 56.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: PeppolStatus Agentic Access
  operation_count: 67
  slug: peppolstatus-com-agentic-access
  summary_line: 67 operations
api_count: 1
apis:
- baseURL: https://api.peppolstatus.com
  baseurl_source: declared
  description: 'AP directory: providers in their serving role, with rosters.'
  name: PeppolStatus Access Points API
  slug: peppolstatus-com-access-points-api
- baseURL: https://api.peppolstatus.com
  baseurl_source: declared
  description: Company-register adoption aggregates per country (penetration by segment).
  name: PeppolStatus Adoption API
  slug: peppolstatus-com-adoption-api
- baseURL: https://api.peppolstatus.com
  baseurl_source: declared
  description: Deterministic detector anomalies (warning/notice/info).
  name: PeppolStatus Anomalies API
  slug: peppolstatus-com-anomalies-api
- baseURL: https://api.peppolstatus.com
  baseurl_source: declared
  description: Deterministic verdicts against published Peppol rules, open until the registration is corrected. Distinct from Anomalies (observed behaviour).
  name: PeppolStatus Compliance API
  slug: peppolstatus-com-compliance-api
- baseURL: https://api.peppolstatus.com
  baseurl_source: declared
  description: 'Free document-type landscape: per-family participant share, one family''s concrete doctypes, and the per-family participant trend.'
  name: PeppolStatus Doctypes API
  slug: peppolstatus-com-doctypes-api
- baseURL: https://api.peppolstatus.com
  baseurl_source: declared
  description: Global typed change-event feed with embedded anomalies.
  name: PeppolStatus Events API
  slug: peppolstatus-com-events-api
- baseURL: https://api.peppolstatus.com
  baseurl_source: declared
  description: 'Monitored SMP/AP hosts: current state, uptime and latency.'
  name: PeppolStatus Hosts API
  slug: peppolstatus-com-hosts-api
- baseURL: https://api.peppolstatus.com
  baseurl_source: declared
  description: Structural Peppol identifier checks (length / charset / check-digit) per ICD.
  name: PeppolStatus ID Quality API
  slug: peppolstatus-com-id-quality-api
- baseURL: https://api.peppolstatus.com
  baseurl_source: declared
  description: Host incident lifecycle (open/closed) and timelines.
  name: PeppolStatus Incidents API
  slug: peppolstatus-com-incidents-api
- baseURL: https://api.peppolstatus.com
  baseurl_source: declared
  description: Service health and liveness.
  name: PeppolStatus Meta API
  slug: peppolstatus-com-meta-api
- baseURL: https://api.peppolstatus.com
  baseurl_source: declared
  description: At-a-glance network-wide rollup.
  name: PeppolStatus Network API
  slug: peppolstatus-com-network-api
- baseURL: https://api.peppolstatus.com
  baseurl_source: declared
  description: 'Peppol participants: state, history and change events.'
  name: PeppolStatus Participants API
  slug: peppolstatus-com-participants-api
- baseURL: https://api.peppolstatus.com
  baseurl_source: declared
  description: OpenPeppol member registry and curated provider detail.
  name: PeppolStatus Providers API
  slug: peppolstatus-com-providers-api
- baseURL: https://api.peppolstatus.com
  baseurl_source: declared
  description: Certificate seats — the machine identity of a provider.
  name: PeppolStatus Seats API
  slug: peppolstatus-com-seats-api
- baseURL: https://api.peppolstatus.com
  baseurl_source: declared
  description: SML/SMK zone canary status and cutover state.
  name: PeppolStatus SML API
  slug: peppolstatus-com-sml-api
- baseURL: https://api.peppolstatus.com
  baseurl_source: declared
  description: 'SMP directory: SMP hostnames linked to their signing seat(s) and provider.'
  name: PeppolStatus SMPs API
  slug: peppolstatus-com-smps-api
- baseURL: https://api.peppolstatus.com
  baseurl_source: declared
  description: 'Free host-software landscape: k-anonymised vendor / version / hosting share and the two-denominator coverage block. Names no operator. Plus the Market software library, which names the PRODUCT behind '
  name: PeppolStatus Software API
  slug: peppolstatus-com-software-api
artifact_total: 52
common:
- group: agent
  href: https://artifacts.apis.io/peppolstatus-com/agentic-access/peppolstatus-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/peppolstatus-com-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/peppolstatus-com/plans/peppolstatus-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/peppolstatus-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/peppolstatus-com/rules/peppolstatus-com-rules.yml
  title: ''
  type: Spectral
  url: rules/peppolstatus-com-rules.yml
- group: design
  href: https://artifacts.apis.io/peppolstatus-com/json-ld/peppolstatus-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/peppolstatus-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/peppolstatus-com/vocabulary/peppolstatus-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/peppolstatus-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/peppolstatus-com/data-model/peppolstatus-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/peppolstatus-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/peppolstatus-com/errors/peppolstatus-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/peppolstatus-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/peppolstatus-com/conformance/peppolstatus-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/peppolstatus-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/peppolstatus-com/llms/peppolstatus-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/peppolstatus-com-llms.txt
- group: other
  href: https://artifacts.apis.io/peppolstatus-com/a2a/peppolstatus-com-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/peppolstatus-com-a2a.yml
- group: agent
  href: https://artifacts.apis.io/peppolstatus-com/mcp/peppolstatus-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/peppolstatus-com-mcp.yml
- group: agent
  href: https://artifacts.apis.io/peppolstatus-com/well-known/peppolstatus-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/peppolstatus-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/peppolstatus-com/hosts/peppolstatus-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/peppolstatus-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/peppolstatus-com/vendors/peppolstatus-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/peppolstatus-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://peppolstatus.com/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://peppolstatus.com/privacy/
- group: commercial
  title: ''
  type: Pricing
  url: https://peppolstatus.com/pricing/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://api.peppolstatus.com`
- group: docs
  title: ''
  type: APIReference
  url: https://api.peppolstatus.com/
- group: auth
  href: https://artifacts.apis.io/peppolstatus-com/authentication/peppolstatus-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/peppolstatus-com-authentication.yml
- group: auth
  href: https://artifacts.apis.io/peppolstatus-com/security/peppolstatus-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/peppolstatus-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://peppolstatus.com/
created: '2026-11-20'
description: PeppolStatus provides live Peppol network and market intelligence via a read‑only REST API. It monitors access point and SMP uptime, SML registry health, participant migrations, provider churn, and offers data exports and pricing plans for e‑invoicing integrators and consultants. The service is operated by e‑invoice.be in Belgium, delivering comprehensive statistics and alerts for the European e‑invoicing ecosystem.
image: https://peppolstatus.com/og.png?v=2
json_schemas:
- name: AdoptionReport
  property_count: 7
  slug: peppolstatus-com-adoption-report
- name: AnomalyPage
  property_count: 2
  slug: peppolstatus-com-anomaly-page
- name: AnomalyView
  property_count: 9
  slug: peppolstatus-com-anomaly-view
- name: ApProviderDetail
  property_count: 30
  slug: peppolstatus-com-ap-provider-detail
- name: ComplianceFindingPage
  property_count: 3
  slug: peppolstatus-com-compliance-finding-page
- name: ComplianceRuleCatalogue
  property_count: 2
  slug: peppolstatus-com-compliance-rule-catalogue
- name: EventFeedPage
  property_count: 4
  slug: peppolstatus-com-event-feed-page
- name: HealthDb
  property_count: 3
  slug: peppolstatus-com-health-db
- name: Health
  property_count: 2
  slug: peppolstatus-com-health
- name: HostView
  property_count: 8
  slug: peppolstatus-com-host-view
- name: HostsResponse
  property_count: 3
  slug: peppolstatus-com-hosts-response
- name: IdQualityHosting
  property_count: 4
  slug: peppolstatus-com-id-quality-hosting
- name: IdQualityMalformedPage
  property_count: 3
  slug: peppolstatus-com-id-quality-malformed-page
- name: IdQualitySummary
  property_count: 3
  slug: peppolstatus-com-id-quality-summary
- name: IncidentPage
  property_count: 2
  slug: peppolstatus-com-incident-page
- name: NetworkStats
  property_count: 5
  slug: peppolstatus-com-network-stats
- name: ParticipantAvailability
  property_count: 11
  slug: peppolstatus-com-participant-availability
- name: ParticipantsMix
  property_count: 10
  slug: peppolstatus-com-participants-mix
- name: PublicProviderView
  property_count: 21
  slug: peppolstatus-com-public-provider-view
- name: SeatComplianceScorecard
  property_count: 12
  slug: peppolstatus-com-seat-compliance-scorecard
- name: SeatView
  property_count: 7
  slug: peppolstatus-com-seat-view
- name: SlaScorecardPage
  property_count: 2
  slug: peppolstatus-com-sla-scorecard-page
- name: SmlResponse
  property_count: 1
  slug: peppolstatus-com-sml-response
- name: SmpPage
  property_count: 2
  slug: peppolstatus-com-smp-page
- name: SoftwareCoverageBreakdown
  property_count: 4
  slug: peppolstatus-com-software-coverage-breakdown
- name: SoftwareLibraryDetail
  property_count: 18
  slug: peppolstatus-com-software-library-detail
- name: SoftwareLibraryList
  property_count: 5
  slug: peppolstatus-com-software-library-list
- name: UptimePage
  property_count: 2
  slug: peppolstatus-com-uptime-page
jsonld:
- class_count: 120
  name: Peppolstatus Com Context
  property_count: 398
  slug: peppolstatus-com-context
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.peppolstatus.com.
  name: PeppolStatus MCP Server
  slug: peppolstatus-com-mcp-yml
modified: '2026-11-20'
name: PeppolStatus
nav: Providers
network: true
overview: 'PeppolStatus publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 17 APIs, including Access Points API, Adoption API, Anomalies API, and 14 more. Tagged areas include Peppol, E-Invoicing, Market Intelligence, and Europe.


  The PeppolStatus catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  PeppolStatus'' developer surface includes pricing, API reference, authentication, and 19 more developer resources.'
plans:
- name: PeppolStatus Plans Pricing
  plan_count: 4
  slug: peppolstatus-com-plans-pricing
random_paper: 16
rules:
- authorship: generated
  effective_rule_count: 112
  extends:
  - spectral:oas
  name: PeppolStatus API Rules
  rule_count: 71
  severity_counts:
    error: 57
    hint: 0
    info: 1
    warn: 13
  slug: peppolstatus-com-rules
score:
  band: developing
  composite: 46.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.87
      facet: regulatory
      mean: 15.1
      score: 20.9
      weight: 0.15
    base: 45.37
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 46.24
  coverage:
    artifact_dirs: 21
    catalog_earned: 69.8
    catalog_earned_first_party: 12.0
    catalog_gap: 45.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 22.0
    contract_quality: 80.7
    developer_ergonomics: 23.3
    discoverability: 76.7
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 46.2
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 17
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 20.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
security:
- kind: authentication
  name: PeppolStatus Authentication
  slug: peppolstatus-com-authentication
  summary_line: apiKey/http · 2 schemes
- kind: domain-security
  name: PeppolStatus Domain Security
  slug: peppolstatus-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: peppolstatus-com
tags:
- Peppol
- E-Invoicing
- Market Intelligence
- Europe
website: https://peppolstatus.com/
---
