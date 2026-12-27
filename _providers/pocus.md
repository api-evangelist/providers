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
    auth_clarity: served
    cli: half
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: documented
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
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 26.6
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: The Pocus core API is a GraphQL endpoint at https://api.pocus.com/graphql, confirmed live and authoritatively named as POCUS_CORE_API_ENDPOINT in Pocus' own published @pocus/cli package. Introspection
  name: Pocus Core API
  slug: pocus-core-api
- description: Pocus operates an OAuth 2.0 authorization server and OpenID Connect provider at auth.pocus.com, publishing RFC 8414 authorization-server metadata, OIDC discovery and a JWKS document anonymously. It su
  name: Pocus Identity (OAuth 2.0 / OpenID Connect)
  slug: pocus-identity
artifact_total: 8
common:
- group: other
  title: Apollo
  type: ParentCompany
  url: https://apis.io/providers/apollo/
- group: company
  title: ''
  type: Website
  url: https://www.pocus.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.pocus.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.pocus.com/docs/what-is-pocus
- group: docs
  title: ''
  type: APIReference
  url: https://docs.pocus.com/docs/pocus-data-share-reference
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.pocus.com/docs/getting-started-with-ai-strategy
- group: operate
  title: ''
  type: Support
  url: https://docs.pocus.com/docs/frequently-asked-questions
- group: company
  title: ''
  type: Blog
  url: https://www.pocus.com/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/PocusHQ
- group: start
  title: ''
  type: SignUp
  url: https://app.pocus.com/account/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.pocus.com/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.pocus.com/privacy-policy
- group: operate
  title: ''
  type: StatusPage
  url: https://status.pocus.com/
- group: agent
  href: https://artifacts.apis.io/pocus/llms/pocus-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/pocus-llms.txt
- group: agent
  href: https://artifacts.apis.io/pocus/mcp/pocus-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/pocus-mcp.yml
- group: agent
  href: https://artifacts.apis.io/pocus/well-known/pocus-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/pocus-well-known.yml
- group: build
  href: https://artifacts.apis.io/pocus/packages/pocus-packages.yml
  title: ''
  type: Packages
  url: packages/pocus-packages.yml
- group: build
  href: https://artifacts.apis.io/pocus/cli/pocus-cli.yml
  title: ''
  type: CLI
  url: cli/pocus-cli.yml
- group: design
  href: https://artifacts.apis.io/pocus/components/pocus-components.yml
  title: ''
  type: Components
  url: components/pocus-components.yml
- group: design
  href: https://artifacts.apis.io/pocus/conformance/pocus-conformance.yml
  title: ''
  type: Conformance
  url: conformance/pocus-conformance.yml
- group: design
  href: https://artifacts.apis.io/pocus/lifecycle/pocus-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/pocus-lifecycle.yml
- group: auth
  href: https://artifacts.apis.io/pocus/security/pocus-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/pocus-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/pocus/plans/pocus-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/pocus-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/pocus/rate-limits/pocus-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/pocus-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/pocus/terms/pocus-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/pocus-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/pocus/privacy/pocus-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/pocus-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/pocus/eligibility/pocus-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/pocus-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/pocus/data-license/pocus-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/pocus-data-license.yml
created: '2026-08-26'
description: Pocus is an AI sales intelligence and product-led sales platform that turns product usage, CRM and third-party buying signals into prioritized action for revenue teams. It ingests data from customer data warehouses (Snowflake, Redshift, Postgres, Athena, Databricks) and CRMs (Salesforce, HubSpot), scores and enriches accounts and contacts, and surfaces recommendations to reps through an Intelligent Inbox, Playbooks, Lists, SmartMap and a Chrome extension, with write-back and sequencing into Salesforce, HubSpot, Outreach, Salesloft, Apollo, Gong and Slack. Its programmable surface is a GraphQL core API at api.pocus.com, an OAuth 2.0 / OpenID Connect authorization server at auth.pocus.com, SCIM 2.0 user provisioning and SAML SSO, plus a Snowflake data share for warehouse-native delivery. Pocus was acquired by Apollo.io, announced 2026-03-19.
image: https://cdn.prod.website-files.com/643354ef999e7685d54b670e/643355a73f44a743d66fa045_apple-icon-256.png
layout: provider
mcp_servers:
- description: Pocus serves a Model Context Protocol endpoint at https://docs.pocus.com/mcp. A POST of {"jsonrpc":"2.0","id":1,"method":"tools/list"} returns HTTP 401 with a well-formed JSON-RPC error ({"jsonrpc":"2
  name: Pocus Documentation MCP Server
  slug: pocus-documentation-mcp-server
modified: '2026-08-26'
name: Pocus
nav: Providers
network: true
overview: 'Pocus is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Sales Intelligence, Product-Led Sales, Revenue Operations, and Go-To-Market.


  Pocus'' developer surface includes documentation, API reference, getting-started guide, support, engineering blog, signup flow, CLI, and 21 more developer resources.'
plans:
- name: Pocus Plans Pricing
  plan_count: 0
  slug: pocus-plans-pricing
random_paper: 34
rate_limits:
- limit_count: 0
  name: Pocus Rate Limits
  slug: pocus-rate-limits
scopes:
- name: Pocus Scopes
  scope_count: 3
  slug: pocus-scopes
  summary_line: 3 scopes
score:
  band: thin
  composite: 32.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.8
      facet: regulatory
      mean: 15.1
      score: 27.1
      weight: 0.15
    base: 31.13
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 32.93
  coverage:
    artifact_dirs: 25
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 29.8
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 65.1
    discoverability: 75.0
    operational_transparency: 19.0
  previous_composite: 32.9
  provenance:
    conformance: first-party
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 27.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/pocus/pocus-2026-09-02T151605.png
security:
- kind: authentication
  name: Pocus Authentication
  slug: pocus-authentication
  summary_line: 5 schemes
- kind: domain-security
  name: Pocus Domain Security
  slug: pocus-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: pocus
tags:
- Company
- Sales Intelligence
- Product-Led Sales
- Revenue Operations
- Go-To-Market
- Data Enrichment
- CRM
- Artificial Intelligence
- GraphQL
website: https://www.pocus.com/
---
