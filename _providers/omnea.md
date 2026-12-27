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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 27.8
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: 'Omnea''s documented public REST API for programmatic access to the procurement platform. The reference is served as a client-rendered docs app; the OpenAPI definition is not published at a static path '
  name: Omnea Public API
  slug: omnea-public-api
artifact_total: 4
common:
- group: company
  title: ''
  type: Website
  url: https://www.omnea.co/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.omnea.co/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.omnea.co/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.omnea.co/
- group: company
  title: ''
  type: Blog
  url: https://www.omnea.co/resources/blog
- group: operate
  title: ''
  type: Support
  url: https://www.omnea.co/resources
- group: start
  title: ''
  type: SignUp
  url: https://app.omnea.co/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.omnea.co/documents/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.omnea.co/documents/privacy-policy
- group: operate
  title: ''
  type: StatusPage
  url: https://status.omnea.co/
- group: agent
  href: https://artifacts.apis.io/omnea/mcp/omnea-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/omnea-mcp.yml
- group: auth
  href: https://artifacts.apis.io/omnea/authentication/omnea-authentication.yml
  title: ''
  type: Authentication
  url: authentication/omnea-authentication.yml
- group: agent
  href: https://artifacts.apis.io/omnea/well-known/omnea-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/omnea-well-known.yml
- group: design
  href: https://artifacts.apis.io/omnea/lifecycle/omnea-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/omnea-lifecycle.yml
- group: auth
  href: https://artifacts.apis.io/omnea/security/omnea-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/omnea-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/omnea/terms/omnea-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/omnea-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/omnea/privacy/omnea-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/omnea-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/omnea/eligibility/omnea-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/omnea-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/omnea/ai-preferences/omnea-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/omnea-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/omnea/data-license/omnea-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/omnea-data-license.yml
created: '2026-07-17'
description: Omnea is an AI-native procurement platform that automates the full source-to-pay (S2P) process, unifying intake management, strategic sourcing, third-party risk management, and supplier management behind autonomous agents. Buyers raise requests conversationally through Slack, Microsoft Teams, or an OAuth-protected remote MCP (Model Context Protocol) server, and Omnea routes intelligent workflows, price-intelligence benchmarking, continuous supplier monitoring, and automated approvals. The company is backed by Accel, Insight Partners, and Point Nine, and exposes a documented public REST API plus a hosted MCP endpoint for agent integrations. Added to the API Evangelist network from VC-portfolio discovery and enriched from live probes of its public surfaces.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/omnea.png
layout: provider
mcp_servers:
- description: Omnea operates an official remote MCP (Model Context Protocol) server at https://mcp.omnea.co, surfaced from the Omnea homepage as its primary developer/integration entry point and used to power conve
  name: Omnea MCP Server
  slug: omnea
modified: '2026-07-20'
name: Omnea
nav: Providers
network: true
overview: 'Omnea is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Procurement, Source-to-Pay, and Supplier Management.


  Omnea''s developer surface includes documentation, API reference, engineering blog, support, signup flow, authentication, and 14 more developer resources.'
random_paper: 8
score:
  band: emerging
  composite: 21.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.01
      facet: regulatory
      mean: 15.1
      score: 15.2
      weight: 0.15
    base: 21.6
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 21.61
  coverage:
    artifact_dirs: 15
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 18.6
    discoverability: 75.0
    operational_transparency: 14.3
  previous_composite: 21.6
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 15.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/omnea/omnea-2026-08-07T190143.png
security:
- kind: authentication
  name: Omnea Authentication
  slug: omnea-authentication
  summary_line: oauth2/openIdConnect · 1 scheme
- kind: domain-security
  name: Omnea Domain Security
  slug: omnea-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: omnea
tags:
- Company
- Artificial Intelligence
- Procurement
- Source-to-Pay
- Supplier Management
- Spend Management
- Agents
- MCP
website: https://www.omnea.co/
---
