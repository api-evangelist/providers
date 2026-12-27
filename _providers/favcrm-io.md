---
access_model:
  confidence: low
  gated: none
  gated_source:
  - onboarding
  label: Self-serve signup
  onboarding: self-serve
  pricing: unknown
  public: false
  source:
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: verified
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: hosted
    mcp_server: documented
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
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 44.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 17
  human_in_the_loop: 0
  name: FavCRM Agentic Access
  operation_count: 51
  slug: favcrm-io-agentic-access
  summary_line: 51 operations · 17 acting
api_count: 1
apis:
- baseURL: https://api.favcrm.io
  baseurl_source: declared
  description: The Content API from FavCRM — 6 operation(s) for content.
  name: FavCRM Content API
  slug: favcrm-io-content-api
- baseURL: https://api.favcrm.io
  baseurl_source: declared
  description: The Events API from FavCRM — 5 operation(s) for events.
  name: FavCRM Events API
  slug: favcrm-io-events-api
- baseURL: https://api.favcrm.io
  baseurl_source: declared
  description: The Forms and Surveys API from FavCRM — 6 operation(s) for forms and surveys.
  name: FavCRM Forms and Surveys API
  slug: favcrm-io-forms-and-surveys-api
- baseURL: https://api.favcrm.io
  baseurl_source: declared
  description: The Loyalty and Offers API from FavCRM — 6 operation(s) for loyalty and offers.
  name: FavCRM Loyalty and Offers API
  slug: favcrm-io-loyalty-and-offers-api
- baseURL: https://api.favcrm.io
  baseurl_source: declared
  description: The Member Session API from FavCRM — 8 operation(s) for member session.
  name: FavCRM Member Session API
  slug: favcrm-io-member-session-api
- baseURL: https://api.favcrm.io
  baseurl_source: declared
  description: The Service Booking API from FavCRM — 10 operation(s) for service booking.
  name: FavCRM Service Booking API
  slug: favcrm-io-service-booking-api
- baseURL: https://api.favcrm.io
  baseurl_source: declared
  description: The Shop API from FavCRM — 9 operation(s) for shop.
  name: FavCRM Shop API
  slug: favcrm-io-shop-api
artifact_total: 17
common:
- group: other
  href: https://artifacts.apis.io/favcrm-io/capabilities/favcrm-io-capability-edges.yml
  title: FavCRM Business Capability Map
  type: CapabilityMap
  url: capabilities/favcrm-io-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/favcrm-io/agentic-access/favcrm-io-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/favcrm-io-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/favcrm-io/rules/favcrm-io-rules.yml
  title: ''
  type: Spectral
  url: rules/favcrm-io-rules.yml
- group: design
  href: https://artifacts.apis.io/favcrm-io/json-ld/favcrm-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/favcrm-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/favcrm-io/vocabulary/favcrm-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/favcrm-io-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/favcrm-io/data-model/favcrm-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/favcrm-io-data-model.yml
- group: auth
  href: https://artifacts.apis.io/favcrm-io/authentication/favcrm-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/favcrm-io-authentication.yml
- group: design
  href: https://artifacts.apis.io/favcrm-io/errors/favcrm-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/favcrm-io-problem-types.yml
- group: design
  href: https://artifacts.apis.io/favcrm-io/conformance/favcrm-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/favcrm-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/favcrm-io/llms/favcrm-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/favcrm-io-llms.txt
- group: agent
  href: https://artifacts.apis.io/favcrm-io/mcp/favcrm-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/favcrm-io-mcp.yml
- group: agent
  href: https://artifacts.apis.io/favcrm-io/well-known/favcrm-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/favcrm-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/favcrm-io/hosts/favcrm-io-hosts.yml
  title: ''
  type: Hosts
  url: hosts/favcrm-io-hosts.yml
- group: other
  href: https://artifacts.apis.io/favcrm-io/vendors/favcrm-io-vendors.yml
  title: ''
  type: Vendors
  url: vendors/favcrm-io-vendors.yml
- group: build
  href: https://artifacts.apis.io/favcrm-io/packages/favcrm-io-packages.yml
  title: ''
  type: SDKs
  url: packages/favcrm-io-packages.yml
- group: build
  href: https://artifacts.apis.io/favcrm-io/packages/favcrm-io-packages.yml
  title: ''
  type: Packages
  url: packages/favcrm-io-packages.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://favcrm.io/terms-of-use/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://favcrm.io/privacy-policy/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.favcrm.io/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/favcrm
- group: auth
  href: https://artifacts.apis.io/favcrm-io/security/favcrm-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/favcrm-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://favcrm.io/
- group: docs
  title: ''
  type: Documentation
  url: https://favcrm.io/zh-hk/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://favcrm.io/zh-hk/website/
- group: company
  title: ''
  type: Blog
  url: https://favcrm.io/zh-hk/blog/
- group: company
  title: ''
  type: About
  url: https://favcrm.io/zh-hk/about/
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/favcrm/mcp
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/favcrm/cadence
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/favcrm/cadence-app-meeting-minutes
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/favcrm/cadence-app-video-studio
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://favcrm.io/.well-known/agent-skills/index.json
created: '2026-11-07'
description: FavCRM is a Hong Kong‑based CRM platform for service businesses, offering appointment booking, membership tickets, WhatsApp integration, payments and AI‑assisted workflow automation, all in one web‑based system.
image: https://favcrm.io/images/og/favcrm-social-card.png
json_schemas:
- name: GuestBookingRequest
  property_count: 8
  slug: favcrm-io-guest-booking-request
- name: OtpRequest
  property_count: 2
  slug: favcrm-io-otp-request
- name: OtpVerifyRequest
  property_count: 3
  slug: favcrm-io-otp-verify-request
- name: RegisterMemberRequest
  property_count: 6
  slug: favcrm-io-register-member-request
jsonld:
- class_count: 8
  name: Favcrm Io Context
  property_count: 19
  slug: favcrm-io-context
layout: provider
mcp_servers:
- description: Remote MCP server at api.favcrm.io.
  name: FavCRM MCP Server
  slug: favcrm-io-mcp-yml
modified: '2026-11-07'
name: FavCRM
nav: Providers
network: true
overview: 'FavCRM publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 7 APIs, including Content API, Events API, Forms and Surveys API, and 4 more. Tagged areas include Company, CRM, Appointment, Membership, and WhatsApp.


  The FavCRM catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  FavCRM''s developer surface includes authentication, API reference, documentation, engineering blog, and 27 more developer resources.'
random_paper: 20
rules:
- authorship: generated
  effective_rule_count: 80
  extends:
  - spectral:oas
  name: FavCRM API Rules
  rule_count: 39
  severity_counts:
    error: 35
    hint: 0
    info: 3
    warn: 1
  slug: favcrm-io-rules
score:
  band: developing
  composite: 39.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.49
      facet: regulatory
      mean: 15.1
      score: 18.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 39.95
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 39.74
  coverage:
    artifact_dirs: 23
    catalog_earned: 62.8
    catalog_earned_first_party: 0.0
    catalog_gap: 52.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 22.0
    contract_quality: 60.9
    developer_ergonomics: 52.8
    discoverability: 75.0
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - greater-china
  previous_composite: 39.7
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 7
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 18.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: FavCRM Authentication
  slug: favcrm-io-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: FavCRM Domain Security
  slug: favcrm-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: favcrm-io
tags:
- Company
- CRM
- Appointment
- Membership
- WhatsApp
- Artificial Intelligence
website: https://favcrm.io/
---
