---
access_model:
  confidence: low
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: false
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: listed
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: mostly
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: paginated
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 41.0
  scored_at: '2026-12-26'
api_count: 16
apis:
- baseURL: https://heimster.ch/api/v1
  baseurl_source: declared
  description: The Analytics API from Heimster — 1 operation(s) for analytics.
  name: Heimster Analytics API
  slug: heimster-ch-analytics-api
- baseURL: https://heimster.ch/api/v1
  baseurl_source: declared
  description: The Anlageobjekte API from Heimster — 2 operation(s) for anlageobjekte.
  name: Heimster Anlageobjekte API
  slug: heimster-ch-anlageobjekte-api
- baseURL: https://heimster.ch/api/v1
  baseurl_source: declared
  description: The Applications API from Heimster — 2 operation(s) for applications.
  name: Heimster Applications API
  slug: heimster-ch-applications-api
- baseURL: https://heimster.ch/api/v1
  baseurl_source: declared
  description: The Contacts API from Heimster — 3 operation(s) for contacts.
  name: Heimster Contacts API
  slug: heimster-ch-contacts-api
- baseURL: https://heimster.ch/api/v1
  baseurl_source: declared
  description: The Email API from Heimster — 1 operation(s) for email.
  name: Heimster Email API
  slug: heimster-ch-email-api
- baseURL: https://heimster.ch/api/v1
  baseurl_source: declared
  description: The Export API from Heimster — 1 operation(s) for export.
  name: Heimster Export API
  slug: heimster-ch-export-api
- baseURL: https://heimster.ch/api/v1
  baseurl_source: declared
  description: The Follow Ups API from Heimster — 1 operation(s) for follow ups.
  name: Heimster Follow Ups API
  slug: heimster-ch-follow-ups-api
- baseURL: https://heimster.ch/api/v1
  baseurl_source: declared
  description: The Interested Parties API from Heimster — 1 operation(s) for interested parties.
  name: Heimster Interested Parties API
  slug: heimster-ch-interested-parties-api
- baseURL: https://heimster.ch/api/v1
  baseurl_source: declared
  description: The Leads API from Heimster — 1 operation(s) for leads.
  name: Heimster Leads API
  slug: heimster-ch-leads-api
- baseURL: https://heimster.ch/api/v1
  baseurl_source: declared
  description: The Listings API from Heimster — 3 operation(s) for listings.
  name: Heimster Listings API
  slug: heimster-ch-listings-api
- baseURL: https://heimster.ch/api/v1
  baseurl_source: declared
  description: The Objects API from Heimster — 3 operation(s) for objects.
  name: Heimster Objects API
  slug: heimster-ch-objects-api
- baseURL: https://heimster.ch/api/v1
  baseurl_source: declared
  description: The Opportunities API from Heimster — 1 operation(s) for opportunities.
  name: Heimster Opportunities API
  slug: heimster-ch-opportunities-api
- baseURL: https://heimster.ch/api/v1
  baseurl_source: declared
  description: The Projects API from Heimster — 2 operation(s) for projects.
  name: Heimster Projects API
  slug: heimster-ch-projects-api
- baseURL: https://heimster.ch/api/v1
  baseurl_source: declared
  description: The Tasks API from Heimster — 1 operation(s) for tasks.
  name: Heimster Tasks API
  slug: heimster-ch-tasks-api
- baseURL: https://heimster.ch/api/v1
  baseurl_source: declared
  description: The Telephony API from Heimster — 3 operation(s) for telephony.
  name: Heimster Telephony API
  slug: heimster-ch-telephony-api
- baseURL: https://heimster.ch/api/v1
  baseurl_source: declared
  description: The Viewings API from Heimster — 1 operation(s) for viewings.
  name: Heimster Viewings API
  slug: heimster-ch-viewings-api
artifact_total: 28
asyncapis:
- description: ''
  name: Heimster Ch Webhooks
  slug: heimster-ch-webhooks
common:
- group: commercial
  href: https://artifacts.apis.io/heimster-ch/plans/heimster-ch-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/heimster-ch-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/heimster-ch/rules/heimster-ch-rules.yml
  title: ''
  type: Spectral
  url: rules/heimster-ch-rules.yml
- group: design
  href: https://artifacts.apis.io/heimster-ch/json-ld/heimster-ch-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/heimster-ch-context.jsonld
- group: design
  href: https://artifacts.apis.io/heimster-ch/vocabulary/heimster-ch-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/heimster-ch-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/heimster-ch/asyncapi/heimster-ch-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/heimster-ch-webhooks.yml
- group: design
  href: https://artifacts.apis.io/heimster-ch/data-model/heimster-ch-data-model.yml
  title: ''
  type: DataModel
  url: data-model/heimster-ch-data-model.yml
- group: design
  href: https://artifacts.apis.io/heimster-ch/conformance/heimster-ch-conformance.yml
  title: ''
  type: Conformance
  url: conformance/heimster-ch-conformance.yml
- group: agent
  href: https://artifacts.apis.io/heimster-ch/llms/heimster-ch-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/heimster-ch-llms.txt
- group: agent
  href: https://artifacts.apis.io/heimster-ch/mcp/heimster-ch-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/heimster-ch-mcp.yml
- group: agent
  href: https://artifacts.apis.io/heimster-ch/well-known/heimster-ch-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/heimster-ch-well-known.yml
- group: other
  href: https://artifacts.apis.io/heimster-ch/hosts/heimster-ch-hosts.yml
  title: ''
  type: Hosts
  url: hosts/heimster-ch-hosts.yml
- group: docs
  title: ''
  type: APIReference
  url: https://heimster.ch/en/developers
- group: auth
  href: https://artifacts.apis.io/heimster-ch/security/heimster-ch-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/heimster-ch-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://heimster.ch/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://heimster.ch/developers
- group: start
  title: ''
  type: GettingStarted
  url: https://heimster.ch/en/register/professional
- group: start
  title: ''
  type: Login
  url: https://heimster.ch/en/login
- group: commercial
  title: ''
  type: Pricing
  url: https://heimster.ch/en/preise
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://heimster.ch/en/privacy
- group: auth
  title: ''
  type: Security
  url: https://heimster.ch/en/sicherheit
- group: start
  title: ''
  type: SignUp
  url: https://heimster.ch/en/register/professional
- group: commercial
  title: ''
  type: TermsOfService
  url: https://heimster.ch/en/terms
created: '2026-11-11'
description: Heimster is a Swiss software platform for real‑estate agents and marketers, offering CRM, marketing, portal integration, digital sales and rental processes, and AI automation. It also runs a free property portal for seekers, serving the full value chain for Swiss real‑estate professionals.
image: https://heimster.ch/og/page/home.png?v=mqjd3f
json_schemas:
- name: PatchApiV1ContactsIdRequest
  property_count: 13
  slug: heimster-ch-patch-api-v1-contacts-id-request
- name: PostApiV1ContactsIdActivitiesRequest
  property_count: 8
  slug: heimster-ch-post-api-v1-contacts-id-activities-request
- name: PostApiV1ContactsResponse
  property_count: 2
  slug: heimster-ch-post-api-v1-contacts-response
- name: PostApiV1ObjectsRequest
  property_count: 16
  slug: heimster-ch-post-api-v1-objects-request
- name: PostApiV1TelephonyCallsRequest
  property_count: 13
  slug: heimster-ch-post-api-v1-telephony-calls-request
- name: PostApiV1ViewingsRequest
  property_count: 15
  slug: heimster-ch-post-api-v1-viewings-request
jsonld:
- class_count: 52
  name: Heimster Ch Context
  property_count: 117
  slug: heimster-ch-context
layout: provider
mcp_servers:
- description: Remote MCP server at heimster.ch requiring an API key.
  name: Heimster MCP Server
  slug: heimster-ch-mcp-yml
modified: '2026-11-11'
name: Heimster
nav: Providers
network: true
overview: 'Heimster is listed with 16 APIs on the [APIs.io](https://apis.io/) network, including Analytics API, Anlageobjekte API, Applications API, and 13 more. Tagged areas include Real Estate, Software, CRM, Artificial Intelligence, and Swiss.


  The Heimster catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Heimster''s developer surface includes API reference, getting-started guide, pricing, signup flow, and 18 more developer resources.'
plans:
- name: Heimster Plans Pricing
  plan_count: 3
  slug: heimster-ch-plans-pricing
random_paper: 33
rules:
- authorship: generated
  effective_rule_count: 86
  extends:
  - spectral:oas
  name: Heimster API Rules
  rule_count: 45
  severity_counts:
    error: 42
    hint: 0
    info: 1
    warn: 2
  slug: heimster-ch-rules
score:
  band: thin
  composite: 35.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.59
      facet: regulatory
      mean: 15.1
      score: 25.7
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 34.66
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 35.54
  coverage:
    artifact_dirs: 19
    catalog_earned: 77.8
    catalog_earned_first_party: 12.0
    catalog_gap: 37.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 52.1
    contract_governance: 22.0
    contract_quality: 34.5
    developer_ergonomics: 14.0
    discoverability: 80.0
    operational_transparency: 16.7
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - switzerland
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - dach
    - europe
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 35.5
  provenance:
    conformance: derived
    contracts:
      callable: 0.0
      derived: 17
      marker_coverage: 94.4
      total: 18
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 25.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/heimster-ch/heimster-ch-2026-12-08T214204.png
security:
- kind: domain-security
  name: Heimster Domain Security
  slug: heimster-ch-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: heimster-ch
tags:
- Real Estate
- Software
- CRM
- Artificial Intelligence
- Swiss
website: https://heimster.ch/
---
