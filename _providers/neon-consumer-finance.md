---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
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
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 21.0
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 3
common:
- group: auth
  href: https://artifacts.apis.io/neon-consumer-finance/security/neon-consumer-finance-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/neon-consumer-finance-vulnerability-disclosure.yml
- group: agent
  href: https://artifacts.apis.io/neon-consumer-finance/mcp/neon-consumer-finance-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/neon-consumer-finance-mcp.yml
- group: auth
  href: https://artifacts.apis.io/neon-consumer-finance/well-known/neon-consumer-finance-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/neon-consumer-finance-security.txt
- group: auth
  href: https://artifacts.apis.io/neon-consumer-finance/well-known/neon-consumer-finance-produtos-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/neon-consumer-finance-produtos-security.txt
- group: agent
  href: https://artifacts.apis.io/neon-consumer-finance/well-known/neon-consumer-finance-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/neon-consumer-finance-well-known.yml
- group: other
  href: https://artifacts.apis.io/neon-consumer-finance/hosts/neon-consumer-finance-hosts.yml
  title: ''
  type: Hosts
  url: hosts/neon-consumer-finance-hosts.yml
- group: other
  href: https://artifacts.apis.io/neon-consumer-finance/vendors/neon-consumer-finance-vendors.yml
  title: ''
  type: Vendors
  url: vendors/neon-consumer-finance-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://site.neon.com.br/termos-de-uso-web-view
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/neon
- group: auth
  href: https://artifacts.apis.io/neon-consumer-finance/security/neon-consumer-finance-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/neon-consumer-finance-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/neon-consumer-finance/security/neon-consumer-finance-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/neon-consumer-finance-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://neon.com.br
coverage:
  checked: '2026-12-14'
  detail: No public API documentation or machine-readable contracts were found on neon.com.br or its subdomains.
  evidence:
  - status: 200
    url: https://neon.com.br
  - status: 403
    url: https://app.neon.com.br
  - status: 302
    url: https://produtos.neon.com.br
  - status: 404
    url: https://site.neon.com.br
  reason: no-developer-program
  state: none
created: '2026-12-14'
description: Neon Consumer Finance is a Brazilian digital banking platform offering a range of financial services, including a free digital account, debit and credit cards, loans, investments, and payment solutions. The company focuses on providing a seamless, mobile-first experience for consumers and small businesses, emphasizing low fees and transparent terms. Neon operates under Neon Financeira SCFI S.A., regulated by the Central Bank of Brazil, and serves millions of customers across the country.
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.neon.tech requiring an API key.
  name: Neon Consumer Finance MCP Server
  slug: neon-consumer-finance-mcp-yml
modified: '2026-12-14'
name: Neon Consumer Finance
nav: Providers
network: true
overview: Neon Consumer Finance is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Banking, Fintech, Digital Payments, and Brazil.
random_paper: 2
score:
  band: minimal
  composite: 9.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.08
      facet: regulatory
      mean: 20.4
      score: 19.9
      weight: 0.15
    base: 9.39
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.31
  coverage:
    artifact_dirs: 6
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 58.3
    operational_transparency: 14.3
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - brazil
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - latin-america
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 9.3
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Banking & Open Finance
    regime_id: banking_open_finance
    score: 19.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Neon Consumer Finance Domain Security
  slug: neon-consumer-finance-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Neon Consumer Finance Vulnerability Disclosure
  slug: neon-consumer-finance-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: neon-consumer-finance
tags:
- Company
- Banking
- Fintech
- Digital Payments
- Brazil
website: https://neon.com.br
---
