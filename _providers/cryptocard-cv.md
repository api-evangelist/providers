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
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: open
    cli: na
    consent_identity: false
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
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 49.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: CryptoCard.cv Agentic Access
  operation_count: 9
  slug: cryptocard-cv-agentic-access
  summary_line: 9 operations
api_count: 1
apis:
- baseURL: https://cryptocard.cv
  baseurl_source: declared
  description: The Cards API from CryptoCard.cv, for cards.
  name: CryptoCard.cv Cards API
  slug: cryptocard-cv-cards-api
- baseURL: https://cryptocard.cv
  baseurl_source: declared
  description: The Cashback API from CryptoCard.cv, for cashback.
  name: CryptoCard.cv Cashback API
  slug: cryptocard-cv-cashback-api
- baseURL: https://cryptocard.cv
  baseurl_source: declared
  description: The Compare API from CryptoCard.cv, for compare.
  name: CryptoCard.cv Compare API
  slug: cryptocard-cv-compare-api
- baseURL: https://cryptocard.cv
  baseurl_source: declared
  description: The Countries API from CryptoCard.cv, for countries.
  name: CryptoCard.cv Countries API
  slug: cryptocard-cv-countries-api
- baseURL: https://cryptocard.cv
  baseurl_source: declared
  description: The CryptoCard.cv API API from CryptoCard.cv, for cryptocard.cv api.
  name: CryptoCard.cv CryptoCard.cv API
  slug: cryptocard-cv-cryptocard-cv-api-api
- baseURL: https://cryptocard.cv
  baseurl_source: declared
  description: The Data API from CryptoCard.cv, for data.
  name: CryptoCard.cv Data API
  slug: cryptocard-cv-data-api
- baseURL: https://cryptocard.cv
  baseurl_source: declared
  description: The Updates API from CryptoCard.cv, for updates.
  name: CryptoCard.cv Updates API
  slug: cryptocard-cv-updates-api
artifact_total: 20
common:
- group: agent
  href: https://artifacts.apis.io/cryptocard-cv/agentic-access/cryptocard-cv-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/cryptocard-cv-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/cryptocard-cv/rules/cryptocard-cv-rules.yml
  title: ''
  type: Spectral
  url: rules/cryptocard-cv-rules.yml
- group: design
  href: https://artifacts.apis.io/cryptocard-cv/json-ld/cryptocard-cv-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/cryptocard-cv-context.jsonld
- group: design
  href: https://artifacts.apis.io/cryptocard-cv/vocabulary/cryptocard-cv-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/cryptocard-cv-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/cryptocard-cv/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/cryptocard-cv/data-model/cryptocard-cv-data-model.yml
  title: ''
  type: DataModel
  url: data-model/cryptocard-cv-data-model.yml
- group: design
  href: https://artifacts.apis.io/cryptocard-cv/conventions/cryptocard-cv-conventions.yml
  title: ''
  type: Conventions
  url: conventions/cryptocard-cv-conventions.yml
- group: auth
  href: https://artifacts.apis.io/cryptocard-cv/authentication/cryptocard-cv-authentication.yml
  title: ''
  type: Authentication
  url: authentication/cryptocard-cv-authentication.yml
- group: operate
  href: https://artifacts.apis.io/cryptocard-cv/lifecycle/cryptocard-cv-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/cryptocard-cv-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/cryptocard-cv/lifecycle/cryptocard-cv-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/cryptocard-cv-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/cryptocard-cv/errors/cryptocard-cv-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/cryptocard-cv-problem-types.yml
- group: design
  href: https://artifacts.apis.io/cryptocard-cv/conformance/cryptocard-cv-conformance.yml
  title: ''
  type: Conformance
  url: conformance/cryptocard-cv-conformance.yml
- group: other
  href: https://artifacts.apis.io/cryptocard-cv/overlays/cryptocard-cv-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/cryptocard-cv-openapi-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/cryptocard-cv/llms/cryptocard-cv-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/cryptocard-cv-llms.txt
- group: build
  href: https://artifacts.apis.io/cryptocard-cv/mcp/cryptocard-cv-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/cryptocard-cv-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/cryptocard-cv/mcp/cryptocard-cv-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/cryptocard-cv-mcp.yml
- group: agent
  href: https://artifacts.apis.io/cryptocard-cv/well-known/cryptocard-cv-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/cryptocard-cv-well-known.yml
- group: other
  href: https://artifacts.apis.io/cryptocard-cv/hosts/cryptocard-cv-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/cryptocard-cv-hosts.yml
- group: other
  href: https://artifacts.apis.io/cryptocard-cv/vendors/cryptocard-cv-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/cryptocard-cv-vendors.yml
- group: auth
  href: https://artifacts.apis.io/cryptocard-cv/security/cryptocard-cv-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/cryptocard-cv-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://cryptocard.cv/
- group: docs
  title: ''
  type: Documentation
  url: https://cryptocard.cv/agents
- group: commercial
  title: ''
  type: TermsOfService
  url: https://cryptocard.cv/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://cryptocard.cv/privacy
created: '2026-12-24'
description: CryptoCard.cv is an independent comparison and database of crypto debit and credit cards. It records monthly and transaction fees, net cashback after caps, FX costs, custody model, KYC requirements and supported countries for each card against the issuer's own official terms, with a last-checked date on every review. Shut-down cards are tracked with deadlines and alternatives, and the site publishes a stated methodology, a real-cost calculator and a country eligibility checker. The card data, change log and shutdown tracker are also exposed as a free JSON API and a remote MCP server for programmatic use.
image: https://cryptocard.cv/apple-icon.png
json_schemas:
- name: Envelope
  property_count: 3
  slug: cryptocard-cv-envelope
jsonld:
- class_count: 3
  name: Cryptocard Cv Context
  property_count: 10
  slug: cryptocard-cv-context
layout: provider
mcp_servers:
- description: Remote, read-only, stateless Streamable HTTP MCP server exposing CryptoCard.cv's verified crypto card database. Seven tools cover card search, one-card detail, head-to-head comparison, net-cashback ra
  name: CryptoCard.cv MCP Server
  slug: cryptocard
modified: '2026-12-24'
name: CryptoCard.cv
nav: Providers
network: true
overview: 'CryptoCard.cv publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 7 APIs, including Cards API, Cashback API, Compare API, and 4 more. Tagged areas include Crypto Cards, Cryptocurrency, Payments, Fintech, and Comparison.


  The CryptoCard.cv catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  CryptoCard.cv''s developer surface includes authentication, documentation, and 22 more developer resources.'
plans:
- name: CryptoCard.cv Plans Pricing
  plan_count: 0
  slug: cryptocard-cv-plans-pricing
random_paper: 25
rate_limits:
- limit_count: 0
  name: CryptoCard.cv Rate Limits
  slug: cryptocard-cv-rate-limits
rules:
- authorship: generated
  effective_rule_count: 82
  extends:
  - spectral:oas
  name: CryptoCard.cv API Rules
  rule_count: 41
  severity_counts:
    error: 39
    hint: 0
    info: 1
    warn: 1
  slug: cryptocard-cv-rules
score:
  band: thin
  composite: 38.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.21
      facet: regulatory
      mean: 19.5
      score: 18.1
      weight: 0.15
    base: 38.29
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 38.07
  coverage:
    artifact_dirs: 26
    catalog_earned: 56.2
    catalog_earned_first_party: 0.0
    catalog_gap: 58.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 17.0
    contract_governance: 35.6
    contract_quality: 66.6
    developer_ergonomics: 22.7
    discoverability: 85.0
    operational_transparency: 7.1
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 7
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 18.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
security:
- kind: authentication
  name: CryptoCard.cv Authentication
  slug: cryptocard-cv-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: CryptoCard.cv Domain Security
  slug: cryptocard-cv-domain-security
  summary_line: TLSv1.3 · HSTS
skill_count: 4
skills:
- name: cryptocard-cv-check-country-eligibility
  slug: cryptocard-cv-check-country-eligibility
  url: https://artifacts.apis.io/cryptocard-cv/skills/cryptocard-cv-check-country-eligibility.md
- name: cryptocard-cv-compare-cards
  slug: cryptocard-cv-compare-cards
  url: https://artifacts.apis.io/cryptocard-cv/skills/cryptocard-cv-compare-cards.md
- name: cryptocard-cv-rank-net-cashback
  slug: cryptocard-cv-rank-net-cashback
  url: https://artifacts.apis.io/cryptocard-cv/skills/cryptocard-cv-rank-net-cashback.md
- name: cryptocard-cv-track-updates
  slug: cryptocard-cv-track-updates
  url: https://artifacts.apis.io/cryptocard-cv/skills/cryptocard-cv-track-updates.md
slug: cryptocard-cv
tags:
- Crypto Cards
- Cryptocurrency
- Payments
- Fintech
- Comparison
- Cashback
- Reviews
- Database
website: https://cryptocard.cv/
---
