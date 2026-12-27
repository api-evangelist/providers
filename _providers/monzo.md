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
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: documented
    event_surface_described: verified
    idempotency: documented
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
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
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 25.7
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: The Monzo API is a REST interface over a user's Monzo account. It exposes accounts, balance, savings pots (with deposit/withdraw), transactions (list, retrieve, annotate with metadata, expand merchant
  name: Monzo API
  slug: monzo-api
artifact_total: 9
asyncapis:
- description: ''
  name: Monzo Webhooks
  slug: monzo-webhooks
common:
- group: auth
  href: https://artifacts.apis.io/monzo/security/monzo-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/monzo-vulnerability-disclosure.yml
- group: auth
  title: Monzo Security Policy & Bug Bounty
  type: Security
  url: https://monzo.com/.well-known/security.txt
- group: auth
  href: https://artifacts.apis.io/monzo/security/monzo-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/monzo-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/monzo/well-known/monzo-security.txt
  title: Monzo security.txt
  type: SecurityTxt
  url: well-known/monzo-security.txt
- group: agent
  href: https://artifacts.apis.io/monzo/well-known/monzo-well-known.yml
  title: Monzo Well-Known Index
  type: WellKnown
  url: well-known/monzo-well-known.yml
- group: auth
  href: https://artifacts.apis.io/monzo/authentication/monzo-authentication.yml
  title: Monzo Authentication Profile
  type: Authentication
  url: authentication/monzo-authentication.yml
- group: design
  href: https://artifacts.apis.io/monzo/conventions/monzo-conventions.yml
  title: Monzo API Conventions
  type: Conventions
  url: conventions/monzo-conventions.yml
- group: design
  href: https://artifacts.apis.io/monzo/conventions/monzo-conventions.yml
  title: Monzo Idempotency (dedupe_id)
  type: Idempotency
  url: conventions/monzo-conventions.yml
- group: design
  href: https://artifacts.apis.io/monzo/errors/monzo-problem-types.yml
  title: Monzo Error Catalog
  type: ErrorCatalog
  url: errors/monzo-problem-types.yml
- group: design
  href: https://artifacts.apis.io/monzo/lifecycle/monzo-lifecycle.yml
  title: Monzo Lifecycle
  type: Lifecycle
  url: lifecycle/monzo-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/monzo/conformance/monzo-conformance.yml
  title: Monzo Conformance
  type: Conformance
  url: conformance/monzo-conformance.yml
- group: design
  href: https://artifacts.apis.io/monzo/data-model/monzo-data-model.yml
  title: Monzo Data Model
  type: DataModel
  url: data-model/monzo-data-model.yml
- group: start
  href: https://artifacts.apis.io/monzo/sandbox/monzo-sandbox.yml
  title: Monzo API Playground
  type: Sandbox
  url: sandbox/monzo-sandbox.yml
- group: agent
  href: https://artifacts.apis.io/monzo/mcp/monzo-mcp.yml
  title: Monzo MCP (candidate)
  type: MCPServer
  url: mcp/monzo-mcp.yml
- group: agent
  href: https://artifacts.apis.io/monzo/llms/monzo-llms.txt
  title: Monzo llms.txt
  type: LLMsTxt
  url: llms/monzo-llms.txt
- group: design
  href: https://artifacts.apis.io/monzo/asyncapi/monzo-webhooks.yml
  title: Monzo Webhooks
  type: Webhooks
  url: asyncapi/monzo-webhooks.yml
- group: agent
  href: https://artifacts.apis.io/monzo/skills/_index.yml
  title: Monzo Agent Skills
  type: AgentSkill
  url: skills/_index.yml
- group: company
  title: Monzo
  type: Website
  url: https://monzo.com
- group: start
  title: Monzo for Developers
  type: DeveloperPortal
  url: https://developers.monzo.com
- group: docs
  title: Monzo API Documentation
  type: Documentation
  url: https://docs.monzo.com
- group: docs
  title: Monzo API Reference
  type: APIReference
  url: https://docs.monzo.com
- group: start
  title: Monzo Developer Playground
  type: GettingStarted
  url: https://developers.monzo.com/api/playground
- group: company
  title: Monzo Blog
  type: Blog
  url: https://monzo.com/blog/
- group: operate
  title: Monzo Community
  type: Support
  url: https://community.monzo.com
- group: build
  title: Monzo on GitHub
  type: GitHubOrganization
  url: https://github.com/monzo
- group: operate
  title: Monzo Status
  type: StatusPage
  url: https://status.monzo.com
- group: commercial
  title: Monzo Terms and Conditions
  type: TermsOfService
  url: https://monzo.com/legal/terms-and-conditions/
- group: commercial
  title: Monzo Privacy Policy
  type: PrivacyPolicy
  url: https://monzo.com/legal/privacy-policy/
- group: commercial
  href: https://artifacts.apis.io/monzo/terms/monzo-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/monzo-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/monzo/privacy/monzo-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/monzo-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/monzo/eligibility/monzo-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/monzo-eligibility.yml
created: '2026-07-17'
description: 'Monzo is a UK-based digital challenger bank (Monzo Bank Ltd, FCA-authorised) offering current accounts, savings pots, joint accounts, business banking and lending through a mobile-first app. For developers, Monzo publishes a public REST API at api.monzo.com that lets a user build personal applications against their own Monzo account: listing accounts, reading balances, managing savings pots, retrieving and annotating transactions, uploading receipts and attachments, posting custom feed items into the app, and registering webhooks for real-time transaction notifications. Access uses OAuth 2.0 with Strong Customer Authentication (SCA) approved via push notification in the Monzo app. The API is intended for personal use and small groups of authorised users rather than large public applications.'
image: https://monzo.com/static/images/favicon.png
layout: provider
mcp_servers:
- description: Remote MCP server over HTTP; 13 tools listed. A candidate, not confirmed as published by the provider.
  name: Monzo MCP (candidate)
  slug: monzo
modified: '2026-07-20'
name: Monzo
nav: Providers
network: true
overview: 'Monzo is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Banking, Fintech, Financial Services, and Payments.


  The Monzo catalog on APIs.io includes 1 event-driven AsyncAPI specification.


  Monzo''s developer surface includes authentication, sandbox, documentation, API reference, getting-started guide, engineering blog, support, and 24 more developer resources.'
random_paper: 3
score:
  band: developing
  composite: 41.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.11
      facet: regulatory
      mean: 20.4
      score: 27.8
      weight: 0.15
    base: 40.69
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 41.8
  coverage:
    artifact_dirs: 23
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 4.5
    contract_quality: 39.0
    developer_ergonomics: 64.5
    discoverability: 73.2
    operational_transparency: 35.7
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-kingdom
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  previous_composite: 41.8
  provenance:
    conformance: derived
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Banking & Open Finance
    regime_id: banking_open_finance
    score: 27.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/monzo/monzo-2026-08-07T184225.png
security:
- kind: authentication
  name: Monzo Authentication
  slug: monzo-authentication
  summary_line: oauth2/http · 2 schemes
- kind: domain-security
  name: Monzo Domain Security
  slug: monzo-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Monzo Vulnerability Disclosure
  slug: monzo-vulnerability-disclosure
  summary_line: Intigriti · security.txt · contact published
skill_count: 3
skills:
- name: Move money between an account and savings pots
  slug: monzo-manage-savings-pots
  url: https://artifacts.apis.io/monzo/skills/monzo-manage-savings-pots.md
- name: Receive real-time transaction notifications via webhooks
  slug: monzo-realtime-webhooks
  url: https://artifacts.apis.io/monzo/skills/monzo-realtime-webhooks.md
- name: List, retrieve and annotate transactions
  slug: monzo-track-transactions
  url: https://artifacts.apis.io/monzo/skills/monzo-track-transactions.md
slug: monzo
tags:
- Company
- Banking
- Fintech
- Financial Services
- Payments
- Open Banking
- Account
- Transaction
- OAuth
- Consumer Banking
- Authentication
website: https://monzo.com
---
