---
access_model:
  confidence: high
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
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
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: documented
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: hosted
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
  score: 28.0
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Remote, read-only Model Context Protocol server (Streamable HTTP) that exposes SkimGuard card-skimmer check data to AI assistants -- location safety status, place search, nearby activity, route risk a
  name: SkimGuard MCP Server
  slug: skimguard-mcp-server
artifact_total: 8
common:
- group: operate
  href: https://artifacts.apis.io/skimguard-io/rate-limits/skimguard-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/skimguard-io-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/skimguard-io/plans/skimguard-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/skimguard-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/skimguard-io/conventions/skimguard-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/skimguard-io-conventions.yml
- group: auth
  href: https://artifacts.apis.io/skimguard-io/authentication/skimguard-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/skimguard-io-authentication.yml
- group: auth
  href: https://artifacts.apis.io/skimguard-io/scopes/skimguard-io-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/skimguard-io-scopes.yml
- group: design
  href: https://artifacts.apis.io/skimguard-io/lifecycle/skimguard-io-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/skimguard-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/skimguard-io/errors/skimguard-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/skimguard-io-problem-types.yml
- group: design
  href: https://artifacts.apis.io/skimguard-io/conformance/skimguard-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/skimguard-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/skimguard-io/llms/skimguard-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/skimguard-io-llms.txt
- group: agent
  href: https://artifacts.apis.io/skimguard-io/mcp/skimguard-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/skimguard-io-mcp.yml
- group: agent
  href: https://artifacts.apis.io/skimguard-io/well-known/skimguard-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/skimguard-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/skimguard-io/hosts/skimguard-io-hosts.yml
  title: ''
  type: Hosts
  url: hosts/skimguard-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/skimguard-io/integrations/skimguard-io-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/skimguard-io-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/skimguard-io/vendors/skimguard-io-vendors.yml
  title: ''
  type: Vendors
  url: vendors/skimguard-io-vendors.yml
- group: auth
  href: https://artifacts.apis.io/skimguard-io/security/skimguard-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/skimguard-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://skimguard.io/
- group: docs
  title: ''
  type: Documentation
  url: https://skimguard.io/mcp/
- group: start
  title: ''
  type: GettingStarted
  url: https://skimguard.io/guides/
- group: operate
  title: ''
  type: Support
  url: https://skimguard.io/faq
- group: operate
  title: ''
  type: StatusPage
  url: https://status.skimguard.io/
- group: start
  title: ''
  type: Login
  url: https://b2b.skimguard.io/login
- group: company
  title: ''
  type: Newsroom
  url: https://skimguard.io/press/
- group: company
  title: ''
  type: About
  url: https://skimguard.io/about-us
- group: company
  title: ''
  type: PartnerProgram
  url: https://skimguard.io/resellers
- group: docs
  title: ''
  type: BrandGuidelines
  url: https://skimguard.io/brand_guidelines
- group: other
  title: ''
  type: DataLicensing
  url: https://skimguard.io/data-licensing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://skimguard.io/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://skimguard.io/privacy
- group: other
  title: ''
  type: X
  url: https://x.com/SkimGuard
- group: company
  title: ''
  type: Instagram
  url: https://www.instagram.com/skim_guard/
- group: other
  title: ''
  type: TikTok
  url: https://www.tiktok.com/@skimguard
created: '2026-11-30'
description: SkimGuard (SkimGuard, Inc., Fort Lauderdale, Florida, founded 2026 by Joe Gilkey) protects payment cards from skimmers. A free shopper app scans card readers at gas pumps, ATMs and checkouts for Bluetooth skimmers before people pay, and a public SafeMap shows verified locations. SkimGuard for Business gives stores, campuses and ATM fleets free staff training, a guided daily card-reader inspection with a wireless scan, and a PCI-oriented inspection log. It also publishes an MCP server that lets AI assistants query skimmer check data, and licenses skimmer data feeds to insurers, issuers and researchers.
examples:
- key_count: 3
  name: SkimGuard Mcp Tools List
  slug: skimguard-io-mcp-tools-list
image: https://skimguard.io/press/og-landing.png
layout: provider
mcp_servers:
- description: Official remote, read-only SkimGuard MCP server (Streamable HTTP). Public tier tools work with no key; Business, Partner and Data Licensee tools require sign-in via OAuth 2.1 (hosted connectors), an X
  name: SkimGuard MCP Server
  slug: skimguard-mcp-server
modified: '2026-11-30'
name: SkimGuard
nav: Providers
network: true
overview: 'SkimGuard is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Payment Security, Fraud Prevention, Card Skimming, and Retail.


  SkimGuard''s developer surface includes authentication, documentation, getting-started guide, support, and 27 more developer resources.'
plans:
- name: SkimGuard Plans Pricing
  plan_count: 2
  slug: skimguard-io-plans-pricing
random_paper: 28
rate_limits:
- limit_count: 4
  name: SkimGuard Rate Limits
  slug: skimguard-io-rate-limits
scopes:
- name: SkimGuard Scopes
  scope_count: 3
  slug: skimguard-io-scopes
  summary_line: 3 scopes
score:
  band: thin
  composite: 32.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.07
      facet: regulatory
      mean: 19.5
      score: 26.6
      weight: 0.15
    base: 31.81
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 32.88
  coverage:
    artifact_dirs: 18
    catalog_earned: 57.0
    catalog_earned_first_party: 20.0
    catalog_gap: 58.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 44.7
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 37.2
    discoverability: 76.7
    operational_transparency: 42.9
  previous_composite: 32.9
  provenance:
    conformance: first-party
    mcp: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 26.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: SkimGuard Authentication
  slug: skimguard-io-authentication
  summary_line: 4 schemes
- kind: domain-security
  name: SkimGuard Domain Security
  slug: skimguard-io-domain-security
  summary_line: TLSv1.3 · HSTS
slug: skimguard-io
tags:
- Company
- Payment Security
- Fraud Prevention
- Card Skimming
- Retail
- PCI DSS
- MCP
- Mobile App
website: https://skimguard.io/
---
