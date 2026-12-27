---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Self-serve signup
  onboarding: self-serve
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - rate-limits
  - security
  - sandbox
  trial: false
  try_now: true
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: documented
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: listed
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
  score: 28.3
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: Authenticated REST API for CREHQ location intelligence (companies, store locations, location history, site timelines, webhooks, whitespace and co-tenancy intelligence, datasets and trends), documented
  name: CREHQ REST API
  slug: crehq-rest-api
- description: Hosted Model Context Protocol connector exposing CREHQ API tools (brand lookup, verified locations, franchise data, site requirements, credit signals, site history, whitespace, co-tenancy), authorized
  name: CREHQ MCP Server
  slug: crehq-mcp-server
artifact_total: 8
common:
- group: operate
  href: https://artifacts.apis.io/crehq-com/rate-limits/crehq-com-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/crehq-com-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/crehq-com/plans/crehq-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/crehq-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/crehq-com/conventions/crehq-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/crehq-com-conventions.yml
- group: start
  href: https://artifacts.apis.io/crehq-com/sandbox/crehq-com-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/crehq-com-sandbox.yml
- group: auth
  title: ''
  type: Compliance
  url: https://crehq.com/security
- group: auth
  href: https://artifacts.apis.io/crehq-com/authentication/crehq-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/crehq-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/crehq-com/lifecycle/crehq-com-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/crehq-com-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/crehq-com/errors/crehq-com-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/crehq-com-error-codes.yml
- group: agent
  href: https://artifacts.apis.io/crehq-com/llms/crehq-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/crehq-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/crehq-com/well-known/crehq-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/crehq-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/crehq-com/hosts/crehq-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/crehq-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/crehq-com/vendors/crehq-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/crehq-com-vendors.yml
- group: build
  href: https://artifacts.apis.io/crehq-com/packages/crehq-com-packages.yml
  title: ''
  type: SDKs
  url: packages/crehq-com-packages.yml
- group: build
  href: https://artifacts.apis.io/crehq-com/packages/crehq-com-packages.yml
  title: ''
  type: Packages
  url: packages/crehq-com-packages.yml
- group: company
  title: ''
  type: Website
  url: https://crehq.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://crehq.com/developers/
- group: docs
  title: ''
  type: Documentation
  url: https://crehq.com/developers/
- group: start
  title: ''
  type: Sandbox
  url: https://crehq.com/developers/sandbox/
- group: agent
  title: ''
  type: MCPServer
  url: https://crehq.com/ai-location-intelligence/mcp-server/
- group: other
  title: ''
  type: Enterprise
  url: https://crehq.com/enterprise/
- group: agent
  title: ''
  type: LLMsTxt
  url: https://crehq.com/llms.txt
- group: company
  title: ''
  type: Blog
  url: https://crehq.com/blog/
- group: commercial
  title: ''
  type: Pricing
  url: https://crehq.com/pricing/
- group: start
  title: ''
  type: SignUp
  url: https://crehq.com/register/
- group: start
  title: ''
  type: Login
  url: https://crehq.com/login/
- group: operate
  title: ''
  type: Support
  url: https://crehq.com/help/
- group: operate
  title: ''
  type: Contact
  url: https://crehq.com/contact/
- group: company
  title: ''
  type: About
  url: https://crehq.com/about/
- group: operate
  title: ''
  type: StatusPage
  url: https://crehq.com/status/
- group: auth
  title: ''
  type: Security
  url: https://crehq.com/security/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://crehq.com/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://crehq.com/privacy/
- group: commercial
  title: ''
  type: License
  url: https://crehq.com/license-terms/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/groundroof
- group: build
  title: ''
  type: GitHubRepository
  url: https://github.com/groundroof/crehq-mcp-server
- group: build
  title: ''
  type: NPM
  url: https://www.npmjs.com/package/crehq-mcp-server
- group: auth
  href: https://artifacts.apis.io/crehq-com/security/crehq-com-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/crehq-com-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/crehq-com/security/crehq-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/crehq-com-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/crehq-com/terms/crehq-com-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/crehq-com-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/crehq-com/privacy/crehq-com-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/crehq-com-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/crehq-com/compliance/crehq-com-compliance.yml
  title: ''
  type: Attestations
  url: compliance/crehq-com-compliance.yml
- group: other
  href: https://artifacts.apis.io/crehq-com/eligibility/crehq-com-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/crehq-com-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/crehq-com/ai-preferences/crehq-com-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/crehq-com-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/crehq-com/data-license/crehq-com-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/crehq-com-data-license.yml
created: '2026-11-04'
description: CREHQ is a commercial real estate and location-intelligence platform operated by GroundRoof, LLC. It publishes 10,000+ licensed location datasets on chain brands across retail, banking, restaurants, hospitality, auto dealers and healthcare, with per-row verification records, plus a company directory, franchise disclosure (FDD) data, site-selection requirements, credit signals and site context for US addresses. Developers can access the data through the CREHQ REST API (https://crehq.com/wp-json/crehq/v1, API key via Bearer or X-API-Key) and a hosted MCP connector at https://mcp.crehq.com/mcp, with a free self-serve sandbox (1,000 calls/month), developer tiers from $99/month and production plans from $1,500/month annual.
image: https://crehq.com/wp-content/themes/crehq-modern/assets/images/crehq-social-card.png
layout: provider
mcp_servers:
- description: ''
  name: CREHQ MCP Server
  slug: https-crehq-com-ai-location-intelligence-mcp-server
modified: '2026-11-04'
name: CREHQ
nav: Providers
network: true
overview: 'CREHQ is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Commercial Real Estate, Location Intelligence, Location Data, and Datasets.


  CREHQ''s developer surface includes sandbox, authentication, documentation, engineering blog, pricing, signup flow, support, and 37 more developer resources.'
plans:
- name: CREHQ Plans Pricing
  plan_count: 8
  slug: crehq-com-plans-pricing
random_paper: 15
rate_limits:
- limit_count: 6
  name: CREHQ Rate Limits
  slug: crehq-com-rate-limits
score:
  band: developing
  composite: 45.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.71
      facet: regulatory
      mean: 15.1
      score: 26.5
      weight: 0.15
    base: 43.88
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 45.59
  coverage:
    artifact_dirs: 24
    catalog_earned: 61.0
    catalog_earned_first_party: 24.0
    catalog_gap: 54.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 93.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 51.2
    discoverability: 75.0
    operational_transparency: 57.1
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 45.6
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 26.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: CREHQ Authentication
  slug: crehq-com-authentication
  summary_line: 3 schemes
- kind: domain-security
  name: CREHQ Domain Security
  slug: crehq-com-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: trust-center
  name: CREHQ Trust Center
  slug: crehq-com-trust-center
  summary_line: GDPR
slug: crehq-com
tags:
- Company
- Commercial Real Estate
- Location Intelligence
- Location Data
- Datasets
- Franchise Data
- Site Selection
- MCP
- Data Licensing
website: https://crehq.com/
---
