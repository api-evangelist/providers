---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - scopes
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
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
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 41.5
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: Cumbuca provides regulated payment institution APIs for Pix and Open Finance in Brazil, documented on their developer portal.
  name: Cumbuca API
  slug: cumbuca-api-2
- description: Cumbuca API as documented publicly. Contract generated from the documentation by API Evangelist (2026-12-09); not the provider's own document.
  name: Cumbuca API
  slug: cumbuca-api
artifact_total: 15
common:
- group: agent
  href: https://artifacts.apis.io/cumbuca/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/cumbuca/rules/cumbuca-rules.yml
  title: ''
  type: Spectral
  url: rules/cumbuca-rules.yml
- group: design
  href: https://artifacts.apis.io/cumbuca/json-ld/cumbuca-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/cumbuca-context.jsonld
- group: design
  href: https://artifacts.apis.io/cumbuca/vocabulary/cumbuca-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/cumbuca-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/cumbuca/data-model/cumbuca-data-model.yml
  title: ''
  type: DataModel
  url: data-model/cumbuca-data-model.yml
- group: operate
  href: https://artifacts.apis.io/cumbuca/changelog/cumbuca-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/cumbuca-changelog.yml
- group: other
  href: https://artifacts.apis.io/cumbuca/hosts/cumbuca-hosts.yml
  title: ''
  type: Hosts
  url: hosts/cumbuca-hosts.yml
- group: build
  href: https://artifacts.apis.io/cumbuca/integrations/cumbuca-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/cumbuca-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/cumbuca/vendors/cumbuca-vendors.yml
  title: ''
  type: Vendors
  url: vendors/cumbuca-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.cumbuca.com/en/terms
- group: auth
  href: https://artifacts.apis.io/cumbuca/security/cumbuca-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/cumbuca-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://cumbuca.com/
- group: docs
  title: Open Finance Playground
  type: Documentation
  url: https://juspay-2.gitbook.io/open-finance/pt
- group: start
  title: Open Finance Playground
  type: GettingStarted
  url: https://juspay.io/open-finance
- group: company
  title: Newsroom
  type: Blog
  url: https://www.cumbuca.com/en/newsroom/
- group: operate
  title: ''
  type: Support
  url: https://cumbuca.com/contact/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://cumbuca.com/privacy/
- group: operate
  title: ''
  type: StatusPage
  url: https://via.cumbuca.com/
- group: design
  href: https://artifacts.apis.io/cumbuca/lifecycle/cumbuca-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/cumbuca-lifecycle.yml
- group: agent
  href: https://artifacts.apis.io/cumbuca/mcp/cumbuca-mcp.yml
  title: Open Finance Data MCP
  type: MCPServer
  url: mcp/cumbuca-mcp.yml
- group: agent
  href: https://artifacts.apis.io/cumbuca/well-known/cumbuca-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/cumbuca-well-known.yml
- group: auth
  href: https://artifacts.apis.io/cumbuca/well-known/cumbuca-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/cumbuca-security.txt
- group: auth
  title: ''
  type: Security
  url: https://cumbuca.com/.well-known/security.txt
- group: auth
  href: https://artifacts.apis.io/cumbuca/security/cumbuca-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/cumbuca-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/cumbuca/authentication/cumbuca-authentication.yml
  title: ''
  type: Authentication
  url: authentication/cumbuca-authentication.yml
- group: auth
  href: https://artifacts.apis.io/cumbuca/scopes/cumbuca-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/cumbuca-scopes.yml
- group: design
  href: https://artifacts.apis.io/cumbuca/conformance/cumbuca-conformance.yml
  title: ''
  type: Conformance
  url: conformance/cumbuca-conformance.yml
- group: auth
  title: Bacen-regulated Payment Institution + Cybersecurity Policy
  type: Compliance
  url: https://cumbuca.com/politica-de-seguranca-cibernetica/
- group: agent
  href: https://artifacts.apis.io/cumbuca/llms/cumbuca-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/cumbuca-llms.txt
- group: other
  href: https://artifacts.apis.io/cumbuca/privacy/cumbuca-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/cumbuca-privacy-policy.yml
coverage:
  checked: '2026-12-13'
  detail: Public documentation pages exist but no OpenAPI/AsyncAPI/GraphQL/WSDL contracts were found.
  evidence:
  - status: 200
    url: https://www.cumbuca.com/en/guides
  - status: 200
    url: https://juspay.io/open-finance
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-07-17'
description: Cumbuca is a Banco Central do Brasil-licensed Payment Institution that provides regulated "proxy" access to Brazil's Pix and Open Finance networks. Acting as a thin, transparent layer with a 1:1 mapping to the official Open Finance Brasil and Central Bank API specifications, it forwards cryptographically signed requests between client infrastructure and the regulated ecosystem so fintechs can build directly on the rails without holding their own license (zero lock-in via certificate swap when they obtain one). Capabilities span Pix payment initiation, Open Finance account and credit-data access, recurring payments, and SCR credit-information queries, with a 0ms median latency overhead and a 99.99% availability SLA. Founded in 2021 in Sao Paulo and backed by Lightspeed Venture Partners and Y Combinator, Cumbuca also ships an Open Finance Data MCP server, the Regulus regulatory AI assistant, public status pages, and the open-source Open Finance Playground developer guide built
  with Juspay.
image: https://cumbuca.com/assets/og-home.png
json_schemas:
- name: GetCardbinsCardbinsResponse
  property_count: 14
  slug: cumbuca-get-cardbins-cardbins-response
- name: PostCardAddRequest
  property_count: 9
  slug: cumbuca-post-card-add-request
- name: PostCardsBinrangeinfoResponse
  property_count: 31
  slug: cumbuca-post-cards-binrangeinfo-response
- name: PostOrdersRequest
  property_count: 49
  slug: cumbuca-post-orders-request
- name: PostRefundsResponse
  property_count: 17
  slug: cumbuca-post-refunds-response
- name: PostV1OffersListRequest
  property_count: 38
  slug: cumbuca-post-v1-offers-list-request
jsonld:
- class_count: 34
  name: Cumbuca Context
  property_count: 188
  slug: cumbuca-context
layout: provider
mcp_servers:
- description: 'Hosted, remote MCP server that connects a user''s Brazilian bank accounts to an AI assistant (Claude, ChatGPT, Cursor) through Open Finance. Exposes bank statement and credit-card transaction data for '
  name: Open Finance Data MCP
  slug: cumbuca-openfinance
modified: '2026-07-18'
name: Cumbuca
nav: Providers
network: true
overview: 'Cumbuca is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Fintech, Open Finance, Pix, and Payments.


  The Cumbuca catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Cumbuca''s developer surface includes changelog, documentation, getting-started guide, engineering blog, support, authentication, and 24 more developer resources.'
random_paper: 16
rules:
- authorship: generated
  effective_rule_count: 80
  extends:
  - spectral:oas
  name: Cumbuca API Rules
  rule_count: 39
  severity_counts:
    error: 33
    hint: 0
    info: 1
    warn: 5
  slug: cumbuca-rules
scopes:
- name: Cumbuca Scopes
  scope_count: 4
  slug: cumbuca-scopes
  summary_line: 4 scopes · authorizationCode
score:
  band: developing
  composite: 41.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 4.22
      facet: regulatory
      mean: 20.4
      score: 48.5
      weight: 0.15
    base: 37.2
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 41.41
  coverage:
    artifact_dirs: 28
    catalog_earned: 57.8
    catalog_earned_first_party: 0.0
    catalog_gap: 57.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.1
  facets:
    access_clarity: 27.7
    contract_governance: 35.6
    contract_quality: 28.9
    developer_ergonomics: 45.8
    discoverability: 66.7
    operational_transparency: 33.3
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - brazil
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - latin-america
  previous_composite: 41.3
  provenance:
    conformance: first-party
    contracts:
      callable: 0.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: first-party
    skills: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Banking & Open Finance
    regime_id: banking_open_finance
    score: 48.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/cumbuca/cumbuca-2026-07-25T210921.png
security:
- kind: authentication
  name: Cumbuca Authentication
  slug: cumbuca-authentication
  summary_line: oauth2/openIdConnect/mutualTLS · 3 schemes
- kind: domain-security
  name: Cumbuca Domain Security
  slug: cumbuca-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Cumbuca Vulnerability Disclosure
  slug: cumbuca-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: cumbuca
tags:
- Company
- Fintech
- Open Finance
- Pix
- Payments
- Banking
- Brazil
- Open Banking
- Financial Data
- MCP
website: https://cumbuca.com/
---
