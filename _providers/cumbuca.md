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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_server: verified
    mcp_tool_quality: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
    pagination_ratio: na
    protected_resource_metadata: verified
    rate_limit_signal: false
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: served
    well_known_catalog: false
  schema_version: '0.2'
  score: 27.8
  scored_at: '2026-11-28'
api_count: 0
artifact_total: 5
common:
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
  title: ''
  type: Documentation
  url: https://juspay-2.gitbook.io/open-finance/pt
- group: start
  title: ''
  type: GettingStarted
  url: https://juspay.io/open-finance
- group: company
  title: ''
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
  title: ''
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
  title: ''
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
created: '2026-07-17'
description: Cumbuca is a Banco Central do Brasil-licensed Payment Institution that provides regulated "proxy" access to Brazil's Pix and Open Finance networks. Acting as a thin, transparent layer with a 1:1 mapping to the official Open Finance Brasil and Central Bank API specifications, it forwards cryptographically signed requests between client infrastructure and the regulated ecosystem so fintechs can build directly on the rails without holding their own license (zero lock-in via certificate swap when they obtain one). Capabilities span Pix payment initiation, Open Finance account and credit-data access, recurring payments, and SCR credit-information queries, with a 0ms median latency overhead and a 99.99% availability SLA. Founded in 2021 in Sao Paulo and backed by Lightspeed Venture Partners and Y Combinator, Cumbuca also ships an Open Finance Data MCP server, the Regulus regulatory AI assistant, public status pages, and the open-source Open Finance Playground developer guide built
  with Juspay.
image: https://cumbuca.com/assets/og-home.png
layout: provider
mcp_servers:
- description: 'Hosted, remote MCP server that connects a user''s Brazilian bank accounts to an AI assistant (Claude, ChatGPT, Cursor) through Open Finance. Exposes bank statement and credit-card transaction data for '
  name: Open Finance Data MCP
  slug: cumbuca-openfinance
modified: '2026-07-18'
name: Cumbuca
nav: Providers
network: true
overview: 'Cumbuca is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Fintech, Open Finance, Pix, and Payments.


  Cumbuca''s developer surface includes documentation, getting-started guide, engineering blog, support, authentication, and 15 more developer resources.'
random_paper: 8
scopes:
- name: Cumbuca Scopes
  scope_count: 4
  slug: cumbuca-scopes
  summary_line: 4 scopes · authorizationCode
score:
  band: thin
  composite: 27.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 4.38
      facet: regulatory
      mean: 20.4
      score: 49.6
      weight: 0.15
    base: 23.03
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 27.41
  coverage:
    artifact_dirs: 13
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 19.1
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 40.5
    discoverability: 58.3
    operational_transparency: 23.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - brazil
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - latin-america
  previous_composite: 27.4
  provenance:
    conformance: first-party
    mcp: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Banking & Open Finance
    regime_id: banking_open_finance
    score: 49.6
  schema_version: 0.30.0
  scored_at: '2026-11-28'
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
