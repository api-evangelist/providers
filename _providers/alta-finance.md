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
  - sandbox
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
    cli: half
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
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 25.5
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: 'Developer documentation for the Alta chain, as described in alta.finance/llms.txt: its asset standards (ALT20, ALT410), SDKs, a JSON-RPC reference and integration guides. Every docs.alta.finance path '
  name: Alta Developer Platform
  slug: alta-developer-platform
artifact_total: 7
common:
- group: build
  href: https://artifacts.apis.io/alta-finance/cli/alta-finance-cli.yml
  title: ''
  type: CLI
  url: cli/alta-finance-cli.yml
- group: start
  href: https://artifacts.apis.io/alta-finance/sandbox/alta-finance-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/alta-finance-sandbox.yml
- group: auth
  href: https://artifacts.apis.io/alta-finance/authentication/alta-finance-authentication.yml
  title: ''
  type: Authentication
  url: authentication/alta-finance-authentication.yml
- group: agent
  href: https://artifacts.apis.io/alta-finance/llms/alta-finance-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/alta-finance-llms.txt
- group: auth
  href: https://artifacts.apis.io/alta-finance/well-known/alta-finance-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/alta-finance-security.txt
- group: agent
  href: https://artifacts.apis.io/alta-finance/well-known/alta-finance-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/alta-finance-well-known.yml
- group: other
  href: https://artifacts.apis.io/alta-finance/hosts/alta-finance-hosts.yml
  title: ''
  type: Hosts
  url: hosts/alta-finance-hosts.yml
- group: build
  href: https://artifacts.apis.io/alta-finance/integrations/alta-finance-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/alta-finance-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/alta-finance/vendors/alta-finance-vendors.yml
  title: ''
  type: Vendors
  url: vendors/alta-finance-vendors.yml
- group: build
  href: https://artifacts.apis.io/alta-finance/packages/alta-finance-packages.yml
  title: ''
  type: SDKs
  url: packages/alta-finance-packages.yml
- group: build
  href: https://artifacts.apis.io/alta-finance/packages/alta-finance-packages.yml
  title: ''
  type: Packages
  url: packages/alta-finance-packages.yml
- group: auth
  href: https://artifacts.apis.io/alta-finance/security/alta-finance-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/alta-finance-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/alta-finance/security/alta-finance-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/alta-finance-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://alta.finance/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.alta.finance/
- group: company
  title: ''
  type: About
  url: https://alta.finance/about
- group: company
  title: ''
  type: Newsroom
  url: https://alta.finance/news
- group: other
  title: ''
  type: RSS
  url: https://alta.finance/rss.xml
- group: operate
  title: ''
  type: Support
  url: https://alta.finance/contact
- group: company
  title: ''
  type: Careers
  url: https://alta.finance/careers
- group: auth
  title: ''
  type: Security
  url: https://alta.finance/security
- group: commercial
  title: ''
  type: TermsOfService
  url: https://alta.finance/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://alta.finance/privacy
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/altaxy
- group: other
  title: ''
  type: X
  url: https://x.com/altaxyz
created: '2026-12-09'
description: 'Alta (Alta Networks, Inc.) builds EVM-compatible, tokenized settlement infrastructure for regulated financial institutions: instant and private payments, cross-border transfers, FX at the moment of settlement, treasury management, on-chain yield and money market funds, and tokenized assets, with programmable compliance enforced through recursive zero-knowledge proofs and fine-grained privacy controls. It also targets embedded finance and agentic commerce. Its Series A was led by Index Ventures, with GV, Airwallex, Blackbird Ventures, Square Peg and Capital 49. Developer documentation at docs.alta.finance is restricted behind an access code.'
image: https://alta.finance/og.jpg
layout: provider
mcp_servers:
- description: 'A remote MCP endpoint served from Alta''s developer docs host (docs.alta.finance, a Mintlify site). It is gated: an unauthenticated GET answers 401 with a Bearer challenge (error="invalid_token", scope'
  name: Alta Docs MCP Server
  slug: alta-docs-mcp-server
modified: '2026-12-09'
name: Alta
nav: Providers
network: true
overview: 'Alta is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Blockchain, Tokenization, Payments, and Cross-Border Payments.


  Alta''s developer surface includes CLI, sandbox, authentication, documentation, support, and 20 more developer resources.'
plans:
- name: Alta Plans Pricing
  plan_count: 0
  slug: alta-finance-plans-pricing
random_paper: 27
rate_limits:
- limit_count: 0
  name: Alta Rate Limits
  slug: alta-finance-rate-limits
score:
  band: emerging
  composite: 23.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.95
      facet: regulatory
      mean: 19.5
      score: 25.8
      weight: 0.15
    base: 22.23
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 23.17
  coverage:
    artifact_dirs: 14
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 48.8
    discoverability: 78.3
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 25.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Alta Authentication
  slug: alta-finance-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Alta Domain Security
  slug: alta-finance-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Alta Vulnerability Disclosure
  slug: alta-finance-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: alta-finance
tags:
- Company
- Blockchain
- Tokenization
- Payments
- Cross-Border Payments
- Foreign Exchange
- Treasury Management
- Compliance
- Fintech
website: https://alta.finance/
---
