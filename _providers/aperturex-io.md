---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - plans
  - rate-limits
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
    auth_clarity: false
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 9.3
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: 'Public, read-only remote MCP server (streamable HTTP, no authentication) exposing tools that return Oath Wallet overview and feature facts, Help Center search, policies, contact and download details, '
  name: Oath Wallet MCP Server
  slug: oath-wallet-mcp-server
- description: 'Agent-oriented read surface over Oath public pages: a GET search endpoint returning Markdown excerpts with source references, JSON document indexes with explicit markdown_url twins, a paginated token '
  name: Oath Public Documents
  slug: oath-public-documents
artifact_total: 7
common:
- group: commercial
  href: https://artifacts.apis.io/aperturex-io/plans/aperturex-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/aperturex-io-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/aperturex-io/changelog/aperturex-io-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/aperturex-io-changelog.yml
- group: design
  href: https://artifacts.apis.io/aperturex-io/conventions/aperturex-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/aperturex-io-conventions.yml
- group: agent
  href: https://artifacts.apis.io/aperturex-io/llms/aperturex-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/aperturex-io-llms.txt
- group: auth
  href: https://artifacts.apis.io/aperturex-io/well-known/aperturex-io-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/aperturex-io-security.txt
- group: auth
  href: https://artifacts.apis.io/aperturex-io/well-known/aperturex-io-news-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/aperturex-io-news-security.txt
- group: auth
  href: https://artifacts.apis.io/aperturex-io/well-known/aperturex-io-help-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/aperturex-io-help-security.txt
- group: auth
  href: https://artifacts.apis.io/aperturex-io/well-known/aperturex-io-articles-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/aperturex-io-articles-security.txt
- group: agent
  href: https://artifacts.apis.io/aperturex-io/well-known/aperturex-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/aperturex-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/aperturex-io/hosts/aperturex-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/aperturex-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/aperturex-io/integrations/aperturex-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/aperturex-io-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/aperturex-io/vendors/aperturex-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/aperturex-io-vendors.yml
- group: start
  title: ''
  type: GettingStarted
  url: https://help.oathwallet.org/collections/start
- group: company
  title: ''
  type: Website
  url: https://oathwallet.org/
- group: auth
  href: https://artifacts.apis.io/aperturex-io/security/aperturex-io-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/aperturex-io-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/aperturex-io/security/aperturex-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/aperturex-io-domain-security.yml
- group: docs
  title: ''
  type: Documentation
  url: https://oathwallet.org/ai
- group: operate
  title: ''
  type: Support
  url: https://help.oathwallet.org/
- group: company
  title: ''
  type: Blog
  url: https://articles.oathwallet.org/
- group: company
  title: ''
  type: Newsroom
  url: https://oathwallet.org/press
- group: company
  title: ''
  type: About
  url: https://oathwallet.org/about
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/OathWallet
- group: build
  title: ''
  type: SourceCode
  url: https://github.com/OathWallet/oath-wallet
- group: operate
  title: ''
  type: ChangeLog
  url: https://articles.oathwallet.org/oath-wallet-release-history
- group: commercial
  title: ''
  type: TermsOfService
  url: https://oathwallet.org/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://oathwallet.org/privacy
- group: auth
  title: ''
  type: Security
  url: https://oathwallet.org/security
- group: company
  title: ''
  type: Newsletter
  url: https://news.oathwallet.org/
- group: other
  title: ''
  type: X
  url: https://x.com/OathWallet
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://oathwallet.org/privacy
- group: commercial
  title: ''
  type: GlobalPrivacyControl
  url: https://oathwallet.org/privacy
created: '2026-12-24'
description: 'Oath Wallet (formerly Aperture, which published the io.aperturex/aperture-wallet-knowledge MCP server from aperturex.io) is a free, open-source, self-custody Bitcoin and cryptocurrency wallet for iPhone and iPad, published by STAGE AND STYLE COLLECTIVE LLC. The app itself has no developer API; what Oath publishes for machines is a public, unauthenticated, read-only remote MCP server that answers product, feature, help-center, policy, release and security-review questions, plus an agent-oriented documentation surface: a GET search endpoint over its public pages, JSON document indexes with Markdown twins, llms.txt files on every host and machine-readable release metadata.'
image: https://oathwallet.org/og/home.png?v=3291d745ee73
layout: provider
mcp_servers:
- description: Remote MCP server at oathwallet.org; 12 tools listed.
  name: Oath Wallet MCP Server
  slug: oath-website
modified: '2026-12-24'
name: Oath Wallet
nav: Providers
network: true
overview: 'Oath Wallet is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Cryptocurrency, Wallets, Self-Custody, and Bitcoin.


  Oath Wallet''s developer surface includes changelog, getting-started guide, documentation, support, engineering blog, and 26 more developer resources.'
plans:
- name: Oath Wallet Plans Pricing
  plan_count: 1
  slug: aperturex-io-plans-pricing
random_paper: 13
rate_limits:
- limit_count: 0
  name: Oath Wallet Rate Limits
  slug: aperturex-io-rate-limits
score:
  band: emerging
  composite: 25.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.95
      facet: regulatory
      mean: 19.5
      score: 25.8
      weight: 0.15
    base: 24.77
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 25.71
  coverage:
    artifact_dirs: 13
    catalog_earned: 45.0
    catalog_earned_first_party: 8.0
    catalog_gap: 70.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 34.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 27.9
    discoverability: 86.7
    operational_transparency: 28.6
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
- kind: domain-security
  name: Oath Wallet Domain Security
  slug: aperturex-io-domain-security
  summary_line: TLSv1.3 · HSTS
- kind: vulnerability-disclosure
  name: Oath Wallet Vulnerability Disclosure
  slug: aperturex-io-vulnerability-disclosure
  summary_line: no policy recorded
slug: aperturex-io
tags:
- Company
- Cryptocurrency
- Wallets
- Self-Custody
- Bitcoin
- MCP
- iOS
- Open Source
website: https://oathwallet.org/
---
