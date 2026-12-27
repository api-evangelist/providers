---
access_model:
  confidence: medium
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
  public: false
  source:
  - authentication
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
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
    protected_resource_metadata: false
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 39.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 5
  human_in_the_loop: 0
  name: ChainChoice Agentic Access
  operation_count: 16
  slug: chainchoice-io-agentic-access
  summary_line: 16 operations · 5 acting
api_count: 1
apis:
- description: 'Read-only, unauthenticated remote MCP server (Streamable HTTP) over ChainChoice''s published comparison data: categories, rankings, per-country order, quoted evidence, receipt verification, search, con'
  name: ChainChoice published rankings MCP server
  slug: chainchoice-mcp-server
- baseURL: https://chainchoice.io
  baseurl_source: declared
  description: GDPR Article 22 + right-to-erasure surfaces.
  name: ChainChoice Compliance API
  slug: chainchoice-io-compliance-api
- baseURL: https://chainchoice.io
  baseurl_source: declared
  description: Outcome confirmation webhooks.
  name: ChainChoice Partners API
  slug: chainchoice-io-partners-api
- baseURL: https://chainchoice.io
  baseurl_source: declared
  description: 'The agent read surface: no key, rate-limited per IP, CC BY 4.0. The published order, the order for a country, the evidence behind each score, and the reading the site''s search bars give a query. Every'
  name: ChainChoice Published data API
  slug: chainchoice-io-published-data-api
- baseURL: https://chainchoice.io
  baseurl_source: declared
  description: Public-by-default audit artifacts. Every decision produces one.
  name: ChainChoice Receipts API
  slug: chainchoice-io-receipts-api
- baseURL: https://chainchoice.io
  baseurl_source: declared
  description: Synchronous decisioning. One request, one recommendation, one receipt.
  name: ChainChoice Recommendations API
  slug: chainchoice-io-recommendations-api
- baseURL: https://chainchoice.io
  baseurl_source: declared
  description: 'Public, unauthenticated: documents with a signed receipt over their exact text, and the verifier for such receipts.'
  name: ChainChoice Signed documents API
  slug: chainchoice-io-signed-documents-api
artifact_total: 28
common:
- group: agent
  href: https://artifacts.apis.io/chainchoice-io/agentic-access/chainchoice-io-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/chainchoice-io-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/chainchoice-io/rate-limits/chainchoice-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/chainchoice-io-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/chainchoice-io/rules/chainchoice-io-rules.yml
  title: ''
  type: Spectral
  url: rules/chainchoice-io-rules.yml
- group: design
  href: https://artifacts.apis.io/chainchoice-io/json-ld/chainchoice-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/chainchoice-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/chainchoice-io/vocabulary/chainchoice-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/chainchoice-io-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/chainchoice-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/chainchoice-io/data-model/chainchoice-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/chainchoice-io-data-model.yml
- group: operate
  href: https://artifacts.apis.io/chainchoice-io/changelog/chainchoice-io-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/chainchoice-io-changelog.yml
- group: design
  href: https://artifacts.apis.io/chainchoice-io/conventions/chainchoice-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/chainchoice-io-conventions.yml
- group: operate
  title: ''
  type: Deprecation
  url: https://chainchoice.io/docs
- group: design
  href: https://artifacts.apis.io/chainchoice-io/lifecycle/chainchoice-io-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/chainchoice-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/chainchoice-io/errors/chainchoice-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/chainchoice-io-problem-types.yml
- group: design
  href: https://artifacts.apis.io/chainchoice-io/conformance/chainchoice-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/chainchoice-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/chainchoice-io/llms/chainchoice-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/chainchoice-io-llms.txt
- group: build
  href: https://artifacts.apis.io/chainchoice-io/mcp/chainchoice-io-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/chainchoice-io-tool-crosswalk.yml
- group: auth
  href: https://artifacts.apis.io/chainchoice-io/well-known/chainchoice-io-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/chainchoice-io-security.txt
- group: agent
  href: https://artifacts.apis.io/chainchoice-io/well-known/chainchoice-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/chainchoice-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/chainchoice-io/hosts/chainchoice-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/chainchoice-io-hosts.yml
- group: other
  href: https://artifacts.apis.io/chainchoice-io/vendors/chainchoice-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/chainchoice-io-vendors.yml
- group: build
  href: https://artifacts.apis.io/chainchoice-io/packages/chainchoice-io-packages.yml
  title: ''
  type: SDKs
  url: packages/chainchoice-io-packages.yml
- group: build
  href: https://artifacts.apis.io/chainchoice-io/packages/chainchoice-io-packages.yml
  title: ''
  type: Packages
  url: packages/chainchoice-io-packages.yml
- group: auth
  href: https://artifacts.apis.io/chainchoice-io/authentication/chainchoice-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/chainchoice-io-authentication.yml
- group: auth
  href: https://artifacts.apis.io/chainchoice-io/security/chainchoice-io-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/chainchoice-io-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/chainchoice-io/security/chainchoice-io-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/chainchoice-io-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/chainchoice-io/security/chainchoice-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/chainchoice-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://chainchoice.io/
- group: docs
  title: ''
  type: Documentation
  url: https://chainchoice.io/docs
- group: docs
  title: ''
  type: APIReference
  url: https://chainchoice.io/docs
- group: start
  title: ''
  type: GettingStarted
  url: https://chainchoice.io/docs#quickstart
- group: operate
  title: ''
  type: Support
  url: https://chainchoice.io/help
- group: commercial
  title: ''
  type: TermsOfService
  url: https://chainchoice.io/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://chainchoice.io/privacy
- group: operate
  title: ''
  type: ChangeLog
  url: https://chainchoice.io/methodology/changelog
- group: company
  title: ''
  type: Newsroom
  url: https://chainchoice.io/press
- group: operate
  title: ''
  type: StatusPage
  url: https://chainchoice.io/status
- group: auth
  title: ''
  type: TrustCenter
  url: https://chainchoice.io/trust
- group: auth
  title: ''
  type: SecurityPolicy
  url: https://chainchoice.io/security
- group: commercial
  title: ''
  type: Pricing
  url: https://chainchoice.io/docs#access
- group: company
  title: ''
  type: Blog
  url: https://chainchoice.io/news
- group: design
  title: ''
  type: AccessibilityConformance
  url: https://chainchoice.io/accessibility
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://chainchoice.io/privacy
- group: other
  title: ''
  type: DataResidency
  url: https://chainchoice.io/privacy
- group: other
  title: ''
  type: Subprocessors
  url: https://chainchoice.io/privacy
created: '2026-12-24'
description: ChainChoice is a crypto-product comparison and decision service operated by Simi Ventures GmbH (Bonn, Germany). It publishes deterministic, auditable rankings of exchanges, wallets, staking, cards, on-ramps and other digital-asset products, with hashed audit receipts and a public methodology. Developers can read the rankings, evidence and search resolver without a key, call a read-only remote MCP server, and use a partner-keyed recommendation API that returns the published pick with a receipt.
image: https://chainchoice.io/favicon.ico
json_schemas:
- name: ExplorerResponse
  property_count: 10
  slug: chainchoice-io-explorer-response
- name: McpHandOff
  property_count: 11
  slug: chainchoice-io-mcp-hand-off
- name: McpNotRanked
  property_count: 16
  slug: chainchoice-io-mcp-not-ranked
- name: PublishedRankings
  property_count: 10
  slug: chainchoice-io-published-rankings
- name: Receipt
  property_count: 16
  slug: chainchoice-io-receipt
- name: RecommendResponse
  property_count: 13
  slug: chainchoice-io-recommend-response
jsonld:
- class_count: 38
  name: Chainchoice Io Context
  property_count: 181
  slug: chainchoice-io-context
layout: provider
mcp_servers:
- description: ''
  name: ChainChoice MCP Server
  slug: mcp
modified: '2026-12-24'
name: ChainChoice
nav: Providers
network: true
overview: 'ChainChoice publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 7 APIs, including Compliance API, Partners API, Published data API, and 4 more. Tagged areas include Company, Cryptocurrency, Comparison, Rankings, and Recommendations.


  The ChainChoice catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  ChainChoice''s developer surface includes changelog, authentication, documentation, API reference, getting-started guide, support, pricing, and 36 more developer resources.'
plans:
- name: ChainChoice Plans Pricing
  plan_count: 0
  slug: chainchoice-io-plans-pricing
random_paper: 35
rate_limits:
- limit_count: 1
  name: ChainChoice Rate Limits
  slug: chainchoice-io-rate-limits
rules:
- authorship: generated
  effective_rule_count: 110
  extends:
  - spectral:oas
  name: ChainChoice API Rules
  rule_count: 69
  severity_counts:
    error: 59
    hint: 0
    info: 2
    warn: 8
  slug: chainchoice-io-rules
score:
  band: strong
  composite: 61.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 5.56
      facet: regulatory
      mean: 13.3
      score: 50.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 57.09
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 61.95
  coverage:
    artifact_dirs: 26
    catalog_earned: 70.8
    catalog_earned_first_party: 8.0
    catalog_gap: 44.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 31.9
    contract_governance: 22.0
    contract_quality: 80.0
    developer_ergonomics: 55.2
    discoverability: 86.7
    operational_transparency: 64.3
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 6
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Government & Public Sector
    regime_id: government
    score: 50.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: ChainChoice Authentication
  slug: chainchoice-io-authentication
  summary_line: http · 3 schemes
- kind: domain-security
  name: ChainChoice Domain Security
  slug: chainchoice-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: ChainChoice Vulnerability Disclosure
  slug: chainchoice-io-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: ChainChoice Trust Center
  slug: chainchoice-io-trust-center
  summary_line: trust center published
skill_count: 5
skills:
- name: chainchoice-io-erase-session-data
  slug: chainchoice-io-erase-session-data
  url: https://artifacts.apis.io/chainchoice-io/skills/chainchoice-io-erase-session-data.md
- name: chainchoice-io-read-published-ranking
  slug: chainchoice-io-read-published-ranking
  url: https://artifacts.apis.io/chainchoice-io/skills/chainchoice-io-read-published-ranking.md
- name: chainchoice-io-recommend-with-receipt
  slug: chainchoice-io-recommend-with-receipt
  url: https://artifacts.apis.io/chainchoice-io/skills/chainchoice-io-recommend-with-receipt.md
- name: chainchoice-io-search-and-hand-off
  slug: chainchoice-io-search-and-hand-off
  url: https://artifacts.apis.io/chainchoice-io/skills/chainchoice-io-search-and-hand-off.md
- name: chainchoice-io-verify-signed-document
  slug: chainchoice-io-verify-signed-document
  url: https://artifacts.apis.io/chainchoice-io/skills/chainchoice-io-verify-signed-document.md
slug: chainchoice-io
tags:
- Company
- Cryptocurrency
- Comparison
- Rankings
- Recommendations
- MCP
- Open Data
- Digital Assets
website: https://chainchoice.io/
---
