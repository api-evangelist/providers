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
    well_known_catalog: false
  schema_version: '0.2'
  score: 18.2
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: White-labeled embedded finance REST API for offering business financing — creating businesses, persons, and bank accounts; generating capital offers; creating capital, line-of-credit, and pay-over-tim
  name: Parafin API
  slug: parafin-api
artifact_total: 4
common:
- group: auth
  href: https://artifacts.apis.io/parafin/security/parafin-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/parafin-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.parafin.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.parafin.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.parafin.com/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.parafin.com/
- group: company
  title: ''
  type: Blog
  url: https://www.parafin.com/blog
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.parafin.com/privacy-policy
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/buildparafin
- group: operate
  title: ''
  type: Support
  url: https://www.parafin.com/contact
- group: agent
  href: https://artifacts.apis.io/parafin/mcp/parafin-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/parafin-mcp.yml
- group: build
  href: https://artifacts.apis.io/parafin/packages/parafin-packages.yml
  title: ''
  type: Packages
  url: packages/parafin-packages.yml
- group: build
  href: https://artifacts.apis.io/parafin/packages/parafin-packages.yml
  title: ''
  type: SDKs
  url: packages/parafin-packages.yml
- group: design
  href: https://artifacts.apis.io/parafin/components/parafin-components.yml
  title: ''
  type: Components
  url: components/parafin-components.yml
- group: agent
  href: https://artifacts.apis.io/parafin/well-known/parafin-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/parafin-well-known.yml
- group: auth
  href: https://artifacts.apis.io/parafin/authentication/parafin-authentication.yml
  title: ''
  type: Authentication
  url: authentication/parafin-authentication.yml
- group: design
  href: https://artifacts.apis.io/parafin/conventions/parafin-conventions.yml
  title: ''
  type: Conventions
  url: conventions/parafin-conventions.yml
- group: start
  href: https://artifacts.apis.io/parafin/sandbox/parafin-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/parafin-sandbox.yml
- group: agent
  href: https://artifacts.apis.io/parafin/llms/parafin-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/parafin-llms.txt
- group: design
  href: https://artifacts.apis.io/parafin/lifecycle/parafin-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/parafin-lifecycle.yml
- group: other
  href: https://artifacts.apis.io/parafin/privacy/parafin-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/parafin-privacy-policy.yml
created: '2026-07-17'
description: Parafin is an embedded finance infrastructure company (founded 2020) that lets software platforms, marketplaces, and payment service providers offer capital, spend, and pay-over-time products to the small businesses on their platform. Parafin abstracts the hardest parts of launching a business-financing product — capital sourcing, regulatory and compliance know-how, underwriting and risk modeling, servicing, and collections — behind white-labeled REST APIs and embeddable UI widgets (Parafin Elements) shipped for React, Vue, and Angular. Products include Capital (revenue-based cash advances and flex term loans), Line of Credit, Spend (card and cash account), and Pay Over Time. Platforms integrate via a no-code option (Parafin Lite), low-code embedded Elements, or a custom API build. Notable customers include DoorDash and Mindbody. Backed by GGV Capital, Redpoint Ventures, and Ribbit Capital.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/parafin.png
layout: provider
mcp_servers:
- description: Parafin operates a hosted, remote MCP server over Streamable HTTP at https://docs.parafin.com/mcp that exposes documentation search to agents. It is protected by OAuth 2.1 (RFC 8414 authorization-serv
  name: Parafin MCP Server
  slug: parafin-docs
modified: '2026-07-20'
name: Parafin
nav: Providers
network: true
overview: 'Parafin is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Fintech, Embedded Finance, Lending, and Capital.


  Parafin''s developer surface includes documentation, API reference, engineering blog, support, authentication, sandbox, and 14 more developer resources.'
random_paper: 17
score:
  band: emerging
  composite: 15.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.35
      facet: regulatory
      mean: 19.5
      score: 10.5
      weight: 0.15
    base: 16.87
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 15.52
  coverage:
    artifact_dirs: 16
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 12.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 32.6
    discoverability: 71.7
    operational_transparency: 4.8
  previous_composite: 15.5
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 10.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/parafin/parafin-2026-08-07T191409.png
security:
- kind: authentication
  name: Parafin Authentication
  slug: parafin-authentication
  summary_line: oauth2/http-bearer · 2 schemes
- kind: domain-security
  name: Parafin Domain Security
  slug: parafin-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: parafin
tags:
- Company
- Fintech
- Embedded Finance
- Lending
- Capital
- Payments
- Small Business
- Working Capital
website: https://www.parafin.com/
---
