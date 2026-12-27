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
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: platform
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: listed
    mcp_server: documented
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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 47.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 6
  human_in_the_loop: 1
  name: Lakpura Agentic Access
  operation_count: 12
  slug: lakpura-com-agentic-access
  summary_line: 12 operations · 6 acting · 1 human-in-the-loop
api_count: 1
apis:
- baseURL: https://api.lakpura.com/mobile/v1
  baseurl_source: declared
  description: The Authentication API from Lakpura — 3 operation(s) for authentication.
  name: Lakpura Authentication API
  slug: lakpura-com-authentication-api
- baseURL: https://api.lakpura.com/mobile/v1
  baseurl_source: declared
  description: The Customers API from Lakpura — 2 operation(s) for customers.
  name: Lakpura Customers API
  slug: lakpura-com-customers-api
- baseURL: https://api.lakpura.com/mobile/v1
  baseurl_source: declared
  description: The Jobs API from Lakpura — 2 operation(s) for jobs.
  name: Lakpura Jobs API
  slug: lakpura-com-jobs-api
- baseURL: https://api.lakpura.com/mobile/v1
  baseurl_source: declared
  description: The Notifications API from Lakpura — 2 operation(s) for notifications.
  name: Lakpura Notifications API
  slug: lakpura-com-notifications-api
- baseURL: https://api.lakpura.com/mobile/v1
  baseurl_source: declared
  description: The Users API from Lakpura — 2 operation(s) for users.
  name: Lakpura Users API
  slug: lakpura-com-users-api
artifact_total: 15
common:
- group: agent
  href: https://artifacts.apis.io/lakpura-com/agentic-access/lakpura-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/lakpura-com-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/lakpura-com/rules/lakpura-com-rules.yml
  title: ''
  type: Spectral
  url: rules/lakpura-com-rules.yml
- group: design
  href: https://artifacts.apis.io/lakpura-com/json-ld/lakpura-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/lakpura-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/lakpura-com/vocabulary/lakpura-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/lakpura-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/lakpura-com/data-model/lakpura-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/lakpura-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/lakpura-com/errors/lakpura-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/lakpura-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/lakpura-com/conformance/lakpura-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/lakpura-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/lakpura-com/llms/lakpura-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/lakpura-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/lakpura-com/mcp/lakpura-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/lakpura-com-mcp.yml
- group: agent
  href: https://artifacts.apis.io/lakpura-com/well-known/lakpura-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/lakpura-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/lakpura-com/hosts/lakpura-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/lakpura-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/lakpura-com/vendors/lakpura-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/lakpura-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.lakpura.com/policies/terms
- group: operate
  title: ''
  type: Support
  url: https://app.lakpura.com/help
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.lakpura.com/policies/privacy
- group: docs
  title: ''
  type: Documentation
  url: https://dev.lakpura.com/
- group: auth
  href: https://artifacts.apis.io/lakpura-com/authentication/lakpura-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/lakpura-com-authentication.yml
- group: auth
  href: https://artifacts.apis.io/lakpura-com/security/lakpura-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/lakpura-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://lakpura.com/
created: '2026-11-14'
description: Lakpura is a Sri Lankan based multi‑business group that offers travel experiences, an online marketplace for Sri Lankan goods, and IT solutions including website design, hosting, and security services. Founded in 2003, the company operates three distinct businesses under one brand, serving both local and international customers with curated tours, e‑commerce products, and technology services.
image: http://lakpura.com/cdn/shop/files/header-1280x720-whatsapp.png?v=1745978551
json_schemas:
- name: Customer
  property_count: 5
  slug: lakpura-com-customer
- name: Job
  property_count: 6
  slug: lakpura-com-job
- name: Notification
  property_count: 4
  slug: lakpura-com-notification
- name: User
  property_count: 4
  slug: lakpura-com-user
jsonld:
- class_count: 5
  name: Lakpura Com Context
  property_count: 16
  slug: lakpura-com-context
layout: provider
mcp_servers:
- description: Remote MCP server at app.lakpura.com.
  name: Lakpura MCP Server
  slug: lakpura-com-mcp-yml
modified: '2026-11-14'
name: Lakpura
nav: Providers
network: true
overview: 'Lakpura publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 5 APIs, including Authentication API, Customers API, Jobs API, and 2 more. Tagged areas include Travel, E-Commerce, IT Services, Sri Lanka, and Marketplace.


  The Lakpura catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Lakpura''s developer surface includes support, documentation, authentication, and 16 more developer resources.'
random_paper: 36
rules:
- authorship: generated
  effective_rule_count: 88
  extends:
  - spectral:oas
  name: Lakpura API Rules
  rule_count: 47
  severity_counts:
    error: 45
    hint: 0
    info: 1
    warn: 1
  slug: lakpura-com-rules
score:
  band: thin
  composite: 32.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.71
      facet: regulatory
      mean: 15.1
      score: 19.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 32.33
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 32.32
  coverage:
    artifact_dirs: 19
    catalog_earned: 59.2
    catalog_earned_first_party: 0.0
    catalog_gap: 55.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 22.0
    contract_quality: 62.1
    developer_ergonomics: 16.3
    discoverability: 75.0
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - sri-lanka
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - india-south-asia
  previous_composite: 32.3
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 5
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 19.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/lakpura-com/lakpura-com-2026-12-08T223852.png
security:
- kind: authentication
  name: Lakpura Authentication
  slug: lakpura-com-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Lakpura Domain Security
  slug: lakpura-com-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: lakpura-com
tags:
- Travel
- E-Commerce
- IT Services
- Sri Lanka
- Marketplace
website: https://lakpura.com/
---
