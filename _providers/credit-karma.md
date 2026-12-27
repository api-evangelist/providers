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
  band: human-only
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
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: platform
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
    well_known_catalog: false
  schema_version: '0.2'
  score: 2.1
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 4
common:
- group: company
  title: ''
  type: BlogRSS
  url: https://www.creditkarma.com/feed
- group: agent
  href: https://artifacts.apis.io/credit-karma/mcp/credit-karma-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/credit-karma-mcp.yml
- group: company
  title: ''
  type: Website
  url: https://www.creditkarma.com
- group: operate
  title: ''
  type: Support
  url: https://support.creditkarma.com/s
- group: operate
  title: ''
  type: HelpCenter
  url: https://support.creditkarma.com/s
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.creditkarma.com/about/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.intuit.com/privacy/statement/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/creditkarma
- group: auth
  href: https://artifacts.apis.io/credit-karma/well-known/credit-karma-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/credit-karma-security.txt
- group: agent
  href: https://artifacts.apis.io/credit-karma/well-known/credit-karma-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/credit-karma-well-known.yml
- group: auth
  href: https://artifacts.apis.io/credit-karma/security/credit-karma-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/credit-karma-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/credit-karma/security/credit-karma-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/credit-karma-vulnerability-disclosure.yml
- group: auth
  title: ''
  type: Security
  url: https://www.creditkarma.com/about/security
- group: auth
  href: https://artifacts.apis.io/credit-karma/security/credit-karma-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/credit-karma-trust-center.yml
- group: auth
  title: ''
  type: Compliance
  url: https://www.creditkarma.com/about/security
- group: company
  title: ''
  type: Blog
  url: https://www.creditkarma.com/insights
- group: build
  href: https://artifacts.apis.io/credit-karma/packages/credit-karma-packages.yml
  title: ''
  type: Packages
  url: packages/credit-karma-packages.yml
- group: agent
  href: https://artifacts.apis.io/credit-karma/llms/credit-karma-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/credit-karma-llms.txt
created: '2026-07-17'
description: Credit Karma is an AI-powered personal finance platform founded in 2007 and owned by Intuit since 2020, serving more than 140 million members in the US, UK and Canada. It began as a free credit-score and credit-monitoring destination and has grown into a broad consumer finance marketplace spanning credit cards, personal and auto loans, mortgages, auto and home insurance, banking (checking, savings and credit-builder accounts), tax filing, and identity monitoring. Credit Karma monetizes through personalized recommendations and lead generation rather than a public developer or partner API; it maintains no external consumer-facing API program. It does run an active engineering culture with 29 public open-source repositories on GitHub (Thrift and GraphQL tooling), a coordinated vulnerability disclosure program via HackerOne, and SOC 2 / ISO 27001 security certifications.
image: https://logo.clearbit.com/creditkarma.com
layout: provider
mcp_servers:
- description: Community MCP server for Credit Karma — natural-language access to transactions, spending, and accounts. Unofficial.
  name: Credit Karma MCP Server
  slug: creditkarma-mcp
modified: '2026-10-06'
name: Credit Karma
nav: Providers
network: true
overview: 'Credit Karma is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Fintech, Personal Finance, Credit Score, and Credit Monitoring.


  Credit Karma''s developer surface includes support, engineering blog, and 16 more developer resources.'
random_paper: 4
score:
  band: emerging
  composite: 14.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.08
      facet: regulatory
      mean: 16.6
      score: 23.8
      weight: 0.15
    base: 13.78
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.86
  coverage:
    artifact_dirs: 10
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 29.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 55.0
    operational_transparency: 14.3
  previous_composite: 14.9
  provenance:
    mcp: third-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Insurance
    regime_id: insurance
    score: 23.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/credit-karma/credit-karma-2026-07-25T210719.png
security:
- kind: domain-security
  name: Credit Karma Domain Security
  slug: credit-karma-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: vulnerability-disclosure
  name: Credit Karma Vulnerability Disclosure
  slug: credit-karma-vulnerability-disclosure
  summary_line: Hackerone · security.txt · contact published
- kind: trust-center
  name: Credit Karma Trust Center
  slug: credit-karma-trust-center
  summary_line: SOC 2, ISO 27001
slug: credit-karma
tags:
- Company
- Fintech
- Personal Finance
- Credit Score
- Credit Monitoring
- Lending
- Consumer Finance
- Insurance
- Banking
website: https://www.creditkarma.com
---
