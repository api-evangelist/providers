---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Paid · Self-serve signup
  onboarding: self-serve
  pricing: paid
  public: false
  source:
  - plans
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
    agentic_commerce: false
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
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: verified
    ratelimit_headers_declared: full
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 50.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 3
  human_in_the_loop: 0
  name: Ledger Botje Agentic Access
  operation_count: 6
  slug: ledgerbotje-nl-agentic-access
  summary_line: 6 operations · 3 acting
api_count: 1
apis:
- baseURL: https://ledgerbotje.nl
  baseurl_source: declared
  description: The App API from Ledger Botje — 2 operation(s) for app.
  name: Ledger Botje App API
  slug: ledgerbotje-nl-app-api
- baseURL: https://ledgerbotje.nl
  baseurl_source: declared
  description: The .well Known API from Ledger Botje — 3 operation(s) for .well known.
  name: Ledger Botje .well Known API
  slug: ledgerbotje-nl-well-known-api
artifact_total: 16
common:
- group: other
  href: https://artifacts.apis.io/ledgerbotje-nl/capabilities/ledgerbotje-nl-capability-edges.yml
  title: Ledger Botje Business Capability Map
  type: CapabilityMap
  url: capabilities/ledgerbotje-nl-capability-edges.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://ledgerbotje.nl/app/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://ledgerbotje.nl/en/blog/topic/privacy-beveiliging/
- group: start
  title: ''
  type: GettingStarted
  url: https://ledgerbotje.nl/en/mcp-koppelen
- group: agent
  href: https://artifacts.apis.io/ledgerbotje-nl/agentic-access/ledgerbotje-nl-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/ledgerbotje-nl-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/ledgerbotje-nl/plans/ledgerbotje-nl-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/ledgerbotje-nl-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/ledgerbotje-nl/rules/ledgerbotje-nl-rules.yml
  title: ''
  type: Spectral
  url: rules/ledgerbotje-nl-rules.yml
- group: design
  href: https://artifacts.apis.io/ledgerbotje-nl/json-ld/ledgerbotje-nl-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/ledgerbotje-nl-context.jsonld
- group: design
  href: https://artifacts.apis.io/ledgerbotje-nl/vocabulary/ledgerbotje-nl-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/ledgerbotje-nl-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/ledgerbotje-nl/data-model/ledgerbotje-nl-data-model.yml
  title: ''
  type: DataModel
  url: data-model/ledgerbotje-nl-data-model.yml
- group: auth
  href: https://artifacts.apis.io/ledgerbotje-nl/authentication/ledgerbotje-nl-authentication.yml
  title: ''
  type: Authentication
  url: authentication/ledgerbotje-nl-authentication.yml
- group: design
  href: https://artifacts.apis.io/ledgerbotje-nl/errors/ledgerbotje-nl-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/ledgerbotje-nl-problem-types.yml
- group: design
  href: https://artifacts.apis.io/ledgerbotje-nl/conformance/ledgerbotje-nl-conformance.yml
  title: ''
  type: Conformance
  url: conformance/ledgerbotje-nl-conformance.yml
- group: agent
  href: https://artifacts.apis.io/ledgerbotje-nl/llms/ledgerbotje-nl-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/ledgerbotje-nl-llms.txt
- group: auth
  href: https://artifacts.apis.io/ledgerbotje-nl/well-known/ledgerbotje-nl-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/ledgerbotje-nl-security.txt
- group: agent
  href: https://artifacts.apis.io/ledgerbotje-nl/well-known/ledgerbotje-nl-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/ledgerbotje-nl-well-known.yml
- group: other
  href: https://artifacts.apis.io/ledgerbotje-nl/hosts/ledgerbotje-nl-hosts.yml
  title: ''
  type: Hosts
  url: hosts/ledgerbotje-nl-hosts.yml
- group: auth
  title: ''
  type: Security
  url: https://ledgerbotje.nl/en/security
- group: start
  title: ''
  type: DeveloperPortal
  url: https://ledgerbotje.nl/en/developers
- group: auth
  href: https://artifacts.apis.io/ledgerbotje-nl/scopes/ledgerbotje-nl-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/ledgerbotje-nl-scopes.yml
- group: auth
  href: https://artifacts.apis.io/ledgerbotje-nl/security/ledgerbotje-nl-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/ledgerbotje-nl-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/ledgerbotje-nl/security/ledgerbotje-nl-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ledgerbotje-nl-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://ledgerbotje.nl/
- group: docs
  title: ''
  type: Documentation
  url: https://ledgerbotje.nl/technische-specificaties
- group: company
  title: ''
  type: Blog
  url: https://ledgerbotje.nl/blog/
- group: commercial
  title: ''
  type: Pricing
  url: https://ledgerbotje.nl/prijzen
created: '2026-11-15'
description: Ledger Botje provides AI-driven automation for Exact Online accounting software, enabling users to interact with their financial data via popular AI assistants like ChatGPT, Microsoft Copilot, Claude, and others. Through the Model Context Protocol (MCP), it offers secure OAuth2 authentication, supports multiple modules such as sales orders, inventory, production, and invoicing, and offers tiered pricing with a free trial. The service targets Dutch and Belgian businesses seeking to streamline bookkeeping and operational processes with AI.
image: https://ledgerbotje.nl/images/og-image.png
json_schemas:
- name: AuthorizationServerMetadata
  property_count: 11
  slug: ledgerbotje-nl-authorization-server-metadata
- name: JsonRpcRequest
  property_count: 4
  slug: ledgerbotje-nl-json-rpc-request
- name: JsonRpcResponse
  property_count: 4
  slug: ledgerbotje-nl-json-rpc-response
- name: McpServerCard
  property_count: 14
  slug: ledgerbotje-nl-mcp-server-card
- name: ProtectedResourceMetadata
  property_count: 4
  slug: ledgerbotje-nl-protected-resource-metadata
- name: UploadResult
  property_count: 4
  slug: ledgerbotje-nl-upload-result
jsonld:
- class_count: 8
  name: Ledgerbotje Nl Context
  property_count: 39
  slug: ledgerbotje-nl-context
layout: provider
modified: '2026-11-15'
name: Ledger Botje
nav: Providers
network: true
overview: 'Ledger Botje publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs: App API and .well Known API. Tagged areas include Accounting, Artificial Intelligence, Automation, ExactOnline, and Netherlands.


  The Ledger Botje catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Ledger Botje''s developer surface includes getting-started guide, authentication, documentation, engineering blog, pricing, and 21 more developer resources.'
plans:
- name: Ledger Botje Plans Pricing
  plan_count: 2
  slug: ledgerbotje-nl-plans-pricing
random_paper: 22
rules:
- authorship: generated
  effective_rule_count: 105
  extends:
  - spectral:oas
  name: Ledger Botje API Rules
  rule_count: 64
  severity_counts:
    error: 62
    hint: 0
    info: 1
    warn: 1
  slug: ledgerbotje-nl-rules
scopes:
- name: Ledger Botje Scopes
  scope_count: 1
  slug: ledgerbotje-nl-scopes
  summary_line: 1 scope · authorizationCode
score:
  band: developing
  composite: 50.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.66
      facet: regulatory
      mean: 15.1
      score: 39.5
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 47.6
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 50.55
  coverage:
    artifact_dirs: 25
    catalog_earned: 70.8
    catalog_earned_first_party: 8.0
    catalog_gap: 44.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 22.0
    contract_quality: 71.9
    developer_ergonomics: 44.2
    discoverability: 83.9
    operational_transparency: 9.5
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
  previous_composite: 50.6
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 2
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 39.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/ledgerbotje-nl/ledgerbotje-nl-2026-12-08T224246.png
security:
- kind: authentication
  name: Ledger Botje Authentication
  slug: ledgerbotje-nl-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Ledger Botje Domain Security
  slug: ledgerbotje-nl-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Ledger Botje Vulnerability Disclosure
  slug: ledgerbotje-nl-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: ledgerbotje-nl
tags:
- Accounting
- Artificial Intelligence
- Automation
- ExactOnline
- Netherlands
website: https://ledgerbotje.nl/
---
