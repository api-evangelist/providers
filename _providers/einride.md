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
    agent_skills: derived
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_server: false
    mcp_tool_quality: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    pagination_ratio: na
    protected_resource_metadata: false
    rate_limit_signal: false
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 21.8
  scored_at: '2026-11-28'
agentic_access:
- acting_count: 7
  human_in_the_loop: 0
  name: Einride Agentic Access
  operation_count: 14
  slug: einride-agentic-access
  summary_line: 14 operations · 7 acting
api_count: 2
apis:
- baseURL: https://api.saga.einride.tech
  baseurl_source: declared
  description: The BookingService API from Einride — 7 operation(s) for bookingservice.
  name: Einride BookingService API
  slug: einride-bookingservice-api
- baseURL: https://api.saga.einride.tech
  baseurl_source: declared
  description: The ShipmentService API from Einride — 6 operation(s) for shipmentservice.
  name: Einride ShipmentService API
  slug: einride-shipmentservice-api
- baseURL: https://api.saga.einride.tech
  baseurl_source: declared
  description: The Authentication Service API from Einride — 1 operation(s) for authentication service.
  name: Einride Authentication Service API
  slug: einride-authentication-service-api
artifact_total: 14
collections:
- collection_type: open
  name: 'Einride Extend: Authentication AuthenticationService API'
  slug: open-einride-authenticationservice-api
- collection_type: open
  name: 'Einride Extend: Authentication AuthenticationService BookingService API'
  slug: open-einride-bookingservice-api
- collection_type: open
  name: 'Einride Extend: Authentication AuthenticationService ShipmentService API'
  slug: open-einride-shipmentservice-api
common:
- group: other
  href: https://artifacts.apis.io/einride/capabilities/einride-capability-edges.yml
  title: ''
  type: CapabilityMap
  url: capabilities/einride-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/einride/overlays/einride-auth-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/einride-auth-overlay.yaml
- group: operate
  title: ''
  type: IssueTracker
  url: https://github.com/einride/extend/issues
- group: operate
  title: ''
  type: Releases
  url: https://github.com/einride/extend/releases
- group: auth
  title: ''
  type: SecurityPolicy
  url: https://github.com/einride/extend/blob/master/SECURITY.md
- group: build
  title: ''
  type: CodeOfConduct
  url: https://github.com/einride/extend/blob/master/CODE_OF_CONDUCT.md
- group: commercial
  title: ''
  type: License
  url: https://github.com/einride/extend/blob/master/LICENSE
- group: agent
  href: https://artifacts.apis.io/einride/agentic-access/einride-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/einride-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/einride/authentication/einride-authentication.yml
  title: ''
  type: Authentication
  url: authentication/einride-authentication.yml
- group: design
  href: https://artifacts.apis.io/einride/conventions/einride-conventions.yml
  title: ''
  type: Conventions
  url: conventions/einride-conventions.yml
- group: design
  href: https://artifacts.apis.io/einride/errors/einride-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/einride-problem-types.yml
- group: design
  href: https://artifacts.apis.io/einride/data-model/einride-data-model.yml
  title: ''
  type: DataModel
  url: data-model/einride-data-model.yml
- group: design
  href: https://artifacts.apis.io/einride/lifecycle/einride-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/einride-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/einride/changelog/einride-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/einride-changelog.yml
- group: design
  href: https://artifacts.apis.io/einride/conformance/einride-conformance.yml
  title: ''
  type: Conformance
  url: conformance/einride-conformance.yml
- group: build
  href: https://artifacts.apis.io/einride/packages/einride-packages.yml
  title: ''
  type: Packages
  url: packages/einride-packages.yml
- group: build
  href: https://artifacts.apis.io/einride/cli/einride-cli.yml
  title: ''
  type: CLI
  url: cli/einride-cli.yml
- group: design
  href: https://artifacts.apis.io/einride/components/einride-components.yml
  title: ''
  type: Components
  url: components/einride-components.yml
- group: agent
  href: https://artifacts.apis.io/einride/mcp/einride-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/einride-mcp.yml
- group: agent
  href: https://artifacts.apis.io/einride/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/einride/llms/einride-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/einride-llms.txt
- group: agent
  href: https://artifacts.apis.io/einride/well-known/einride-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/einride-well-known.yml
- group: auth
  href: https://artifacts.apis.io/einride/well-known/einride-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/einride-security.txt
- group: auth
  href: https://artifacts.apis.io/einride/security/einride-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/einride-vulnerability-disclosure.yml
- group: auth
  title: ''
  type: Security
  url: https://www.einride.tech/security/vulnerability-disclosure-policy
- group: auth
  href: https://artifacts.apis.io/einride/security/einride-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/einride-domain-security.yml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://extend.saga.einride.tech
- group: docs
  title: ''
  type: Documentation
  url: https://github.com/einride/extend/blob/master/docs/apis.md
- group: docs
  title: ''
  type: APIReference
  url: https://extend.saga.einride.tech
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/einride
- group: build
  title: ''
  type: SourceCode
  url: https://github.com/einride/extend
- group: company
  title: ''
  type: Blog
  url: https://einride.engineering/blog
- group: start
  title: ''
  type: SignUp
  url: https://forms.gle/Sn3CYSgUgJbJE78X9
- group: operate
  title: ''
  type: Support
  url: https://www.einride.tech/contact
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.einride.tech/privacy/privacy-policy
- group: company
  title: ''
  type: Website
  url: https://www.einride.tech/
- group: other
  href: https://artifacts.apis.io/einride/privacy/einride-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/einride-privacy-policy.yml
created: '2026-07-17'
description: Einride is a Swedish freight technology company delivering an end-to-end platform for electric and autonomous road freight, combining purpose-built autonomous trucks, electric vehicles, smart charging, and the Saga operating software. Its developer-facing product, Einride Extend, exposes open, resource-oriented APIs (designed with Google AIP) over both gRPC and HTTP for booking truck tours and creating, releasing, and tracking shipments. The Extend APIs are alpha (v1beta1) and offered to select developers during an early-access phase, with a saga CLI, Buf Schema Registry proto module, and React UI component library. Einride serves customers including PepsiCo, Heineken, and DP World across Europe, the US, and the Middle East.
image: https://raw.githubusercontent.com/einride/extend/master/docs/img/header.png
layout: provider
modified: '2026-07-19'
name: Einride
nav: Providers
network: true
overview: 'Einride publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 3 APIs: BookingService API, ShipmentService API, and Authentication Service API. Tagged areas include Company, Sustainable Transport, Freight, Logistics, and Autonomous Vehicles.


  The Einride catalog on APIs.io includes 1 Spectral governance ruleset.


  Einride''s developer surface includes authentication, changelog, CLI, documentation, API reference, engineering blog, signup flow, and 30 more developer resources.'
random_paper: 8
rules:
- authorship: generated
  effective_rule_count: 87
  extends:
  - spectral:oas
  name: Einride API Rules
  rule_count: 46
  severity_counts:
    error: 40
    hint: 0
    info: 2
    warn: 4
  slug: einride-rules
score:
  band: developing
  composite: 40.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.71
      facet: regulatory
      mean: 15.1
      score: 26.5
      weight: 0.15
    - against: base
      contribution: 3.95
      facet: open_source
      score: 75.0
      weight: 0.1
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 35.5
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 40.46
  coverage:
    artifact_dirs: 34
    catalog_earned: 41.5
    catalog_earned_first_party: 0.0
    catalog_gap: 73.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 23.4
    contract_governance: 18.2
    contract_quality: 40.4
    developer_ergonomics: 37.5
    discoverability: 73.2
    operational_transparency: 28.6
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - sweden
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - nordics
  open_source:
    applies: true
    score: 75.0
  previous_composite: 40.5
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 3
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 26.5
  schema_version: 0.30.0
  scored_at: '2026-11-28'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/einride/einride-2026-07-25T213026.png
security:
- kind: authentication
  name: Einride Authentication
  slug: einride-authentication
  summary_line: bearer · 1 scheme
- kind: domain-security
  name: Einride Domain Security
  slug: einride-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Einride Vulnerability Disclosure
  slug: einride-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 3
skills:
- name: Authenticate with Einride Extend
  slug: einride-authenticate
- name: Book and confirm a truck tour
  slug: einride-book-truck-tour
- name: Create, release and track a shipment
  slug: einride-create-and-track-shipment
slug: einride
tags:
- Company
- Sustainable Transport
- Freight
- Logistics
- Autonomous Vehicles
- Electric Vehicles
- Shipping
- gRPC
- Sweden
website: https://www.einride.tech/
---
