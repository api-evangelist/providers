---
access_model:
  confidence: medium
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - security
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
    cli: half
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: true
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
    idempotency: verified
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
    pagination_ratio: paginated
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: verified
    ratelimit_headers_declared: partial
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 61.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 4
  human_in_the_loop: 0
  name: Postbot Agentic Access
  operation_count: 9
  slug: postbot-cz-agentic-access
  summary_line: 9 operations · 4 acting
api_count: 1
apis:
- baseURL: https://postbot.cz/api/v1
  baseurl_source: declared
  description: The Balance API from Postbot — 1 operation(s) for balance.
  name: Postbot Balance API
  slug: postbot-cz-balance-api
- baseURL: https://postbot.cz/api/v1
  baseurl_source: declared
  description: The Keys API from Postbot — 1 operation(s) for keys.
  name: Postbot Keys API
  slug: postbot-cz-keys-api
- baseURL: https://postbot.cz/api/v1
  baseurl_source: declared
  description: The Oneoff API from Postbot — 1 operation(s) for oneoff.
  name: Postbot Oneoff API
  slug: postbot-cz-oneoff-api
- baseURL: https://postbot.cz/api/v1
  baseurl_source: declared
  description: The Order Status API from Postbot — 1 operation(s) for order status.
  name: Postbot Order Status API
  slug: postbot-cz-order-status-api
- baseURL: https://postbot.cz/api/v1
  baseurl_source: declared
  description: The Orders API from Postbot — 2 operation(s) for orders.
  name: Postbot Orders API
  slug: postbot-cz-orders-api
- baseURL: https://postbot.cz/api/v1
  baseurl_source: declared
  description: The Preview API from Postbot — 1 operation(s) for preview.
  name: Postbot Preview API
  slug: postbot-cz-preview-api
- baseURL: https://postbot.cz/api/v1
  baseurl_source: declared
  description: The Send API from Postbot — 1 operation(s) for send.
  name: Postbot Send API
  slug: postbot-cz-send-api
- baseURL: https://postbot.cz/api/v1
  baseurl_source: declared
  description: The Top Up API from Postbot — 1 operation(s) for top up.
  name: Postbot Top Up API
  slug: postbot-cz-top-up-api
artifact_total: 23
common:
- group: other
  href: https://artifacts.apis.io/postbot-cz/capabilities/postbot-cz-capability-edges.yml
  title: Postbot Business Capability Map
  type: CapabilityMap
  url: capabilities/postbot-cz-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/postbot-cz/agentic-access/postbot-cz-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/postbot-cz-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/postbot-cz/plans/postbot-cz-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/postbot-cz-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/postbot-cz/rules/postbot-cz-rules.yml
  title: ''
  type: Spectral
  url: rules/postbot-cz-rules.yml
- group: design
  href: https://artifacts.apis.io/postbot-cz/json-ld/postbot-cz-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/postbot-cz-context.jsonld
- group: design
  href: https://artifacts.apis.io/postbot-cz/vocabulary/postbot-cz-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/postbot-cz-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/postbot-cz/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/postbot-cz/data-model/postbot-cz-data-model.yml
  title: ''
  type: DataModel
  url: data-model/postbot-cz-data-model.yml
- group: build
  href: https://artifacts.apis.io/postbot-cz/cli/postbot-cz-cli.yml
  title: ''
  type: CLI
  url: cli/postbot-cz-cli.yml
- group: design
  href: https://artifacts.apis.io/postbot-cz/conventions/postbot-cz-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/postbot-cz-conventions.yml
- group: design
  href: https://artifacts.apis.io/postbot-cz/conventions/postbot-cz-conventions.yml
  title: ''
  type: Conventions
  url: conventions/postbot-cz-conventions.yml
- group: design
  href: https://artifacts.apis.io/postbot-cz/errors/postbot-cz-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/postbot-cz-problem-types.yml
- group: design
  href: https://artifacts.apis.io/postbot-cz/conformance/postbot-cz-conformance.yml
  title: ''
  type: Conformance
  url: conformance/postbot-cz-conformance.yml
- group: agent
  href: https://artifacts.apis.io/postbot-cz/llms/postbot-cz-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/postbot-cz-llms.txt
- group: agent
  href: https://artifacts.apis.io/postbot-cz/mcp/postbot-cz-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/postbot-cz-mcp.yml
- group: agent
  href: https://artifacts.apis.io/postbot-cz/well-known/postbot-cz-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/postbot-cz-well-known.yml
- group: other
  href: https://artifacts.apis.io/postbot-cz/hosts/postbot-cz-hosts.yml
  title: ''
  type: Hosts
  url: hosts/postbot-cz-hosts.yml
- group: other
  href: https://artifacts.apis.io/postbot-cz/vendors/postbot-cz-vendors.yml
  title: ''
  type: Vendors
  url: vendors/postbot-cz-vendors.yml
- group: build
  href: https://artifacts.apis.io/postbot-cz/packages/postbot-cz-packages.yml
  title: ''
  type: SDKs
  url: packages/postbot-cz-packages.yml
- group: build
  href: https://artifacts.apis.io/postbot-cz/packages/postbot-cz-packages.yml
  title: ''
  type: Packages
  url: packages/postbot-cz-packages.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://postbot.cz/en/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://postbot.cz/en/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://postbot.cz/en/pricing
- group: start
  title: ''
  type: Login
  url: https://postbot.cz/login
- group: docs
  title: ''
  type: Documentation
  url: https://postbot.cz/en/guides
- group: docs
  title: ''
  type: APIReference
  url: https://postbot.cz/en/developers
- group: auth
  href: https://artifacts.apis.io/postbot-cz/scopes/postbot-cz-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/postbot-cz-scopes.yml
- group: auth
  href: https://artifacts.apis.io/postbot-cz/authentication/postbot-cz-authentication.yml
  title: ''
  type: Authentication
  url: authentication/postbot-cz-authentication.yml
- group: auth
  href: https://artifacts.apis.io/postbot-cz/security/postbot-cz-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/postbot-cz-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://postbot.cz/
created: '2026-11-21'
description: Postbot sends real paper letters across the Czech Republic via its web service, terminal (CLI) or AI agent (MCP, REST API). Users write a letter, preview a PDF, and pay from 50 CZK for a standard letter or higher for recommended service. The service prints, envelopes, and hands the mail to Česká pošta for delivery. It supports both Czech and English interfaces and offers a CLI package for developers.
image: https://postbot.cz/og.png
json_schemas:
- name: AccountOrder
  property_count: 4
  slug: postbot-cz-account-order
- name: OneoffQuote
  property_count: 4
  slug: postbot-cz-oneoff-quote
- name: OrderPage
  property_count: 3
  slug: postbot-cz-order-page
- name: Preview
  property_count: 5
  slug: postbot-cz-preview
- name: PublicOrderStatus
  property_count: 5
  slug: postbot-cz-public-order-status
- name: SendResult
  property_count: 7
  slug: postbot-cz-send-result
jsonld:
- class_count: 13
  name: Postbot Cz Context
  property_count: 23
  slug: postbot-cz-context
layout: provider
mcp_servers:
- description: Remote MCP server at postbot.cz.
  name: Postbot MCP Server
  slug: postbot-cz-mcp-yml
modified: '2026-11-21'
name: Postbot
nav: Providers
network: true
overview: 'Postbot publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 8 APIs, including Balance API, Keys API, Oneoff API, and 5 more. Tagged areas include Company, Mail, Czech Republic, and CLI.


  The Postbot catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Postbot''s developer surface includes CLI, pricing, documentation, API reference, authentication, and 25 more developer resources.'
plans:
- name: Postbot Plans Pricing
  plan_count: 4
  slug: postbot-cz-plans-pricing
random_paper: 5
rules:
- authorship: generated
  effective_rule_count: 98
  extends:
  - spectral:oas
  name: Postbot API Rules
  rule_count: 57
  severity_counts:
    error: 52
    hint: 0
    info: 3
    warn: 2
  slug: postbot-cz-rules
scopes:
- name: Postbot Scopes
  scope_count: 2
  slug: postbot-cz-scopes
  summary_line: 2 scopes · authorizationCode
score:
  band: developing
  composite: 52.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.26
      facet: regulatory
      mean: 15.1
      score: 30.2
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 50.83
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 52.38
  coverage:
    artifact_dirs: 27
    catalog_earned: 69.8
    catalog_earned_first_party: 12.0
    catalog_gap: 45.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 72.3
    developer_ergonomics: 50.5
    discoverability: 76.7
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - czech-republic
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 52.4
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 8
    mcp: first-party
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 30.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Postbot Authentication
  slug: postbot-cz-authentication
  summary_line: http/oauth2 · 2 schemes
- kind: domain-security
  name: Postbot Domain Security
  slug: postbot-cz-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
skill_count: 1
skills:
- name: send-letter
  slug: postbot-cz-send-letter
  url: https://artifacts.apis.io/postbot-cz/skills/postbot-cz-send-letter.md
slug: postbot-cz
tags:
- Company
- Mail
- Czech Republic
- CLI
website: https://postbot.cz/
---
