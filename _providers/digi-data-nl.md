---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Paid (free trial) · Self-serve signup
  onboarding: self-serve
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - scopes
  - security
  trial: true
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
  score: 25.2
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: Remote, read-only Model Context Protocol server (streamable HTTP) that exposes a customer's synchronised business data from Exact Online, Twinfield, AFAS and 30+ sources to AI assistants such as ChatG
  name: DigiData MCP Server
  slug: digidata-mcp-server
- description: Each DigiData integration provides an OData feed of the synchronised records that can be loaded directly into Power BI ("Get Data" > OData feed, paste your DigiData URL) or Excel, alongside CSV export
  name: DigiData OData Feeds
  slug: digidata-odata-feeds
artifact_total: 8
common:
- group: commercial
  href: https://artifacts.apis.io/digi-data-nl/plans/digi-data-nl-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/digi-data-nl-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/digi-data-nl/conventions/digi-data-nl-conventions.yml
  title: ''
  type: Conventions
  url: conventions/digi-data-nl-conventions.yml
- group: auth
  href: https://artifacts.apis.io/digi-data-nl/authentication/digi-data-nl-authentication.yml
  title: ''
  type: Authentication
  url: authentication/digi-data-nl-authentication.yml
- group: auth
  href: https://artifacts.apis.io/digi-data-nl/scopes/digi-data-nl-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/digi-data-nl-scopes.yml
- group: design
  href: https://artifacts.apis.io/digi-data-nl/conformance/digi-data-nl-conformance.yml
  title: ''
  type: Conformance
  url: conformance/digi-data-nl-conformance.yml
- group: agent
  href: https://artifacts.apis.io/digi-data-nl/llms/digi-data-nl-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/digi-data-nl-llms.txt
- group: auth
  href: https://artifacts.apis.io/digi-data-nl/well-known/digi-data-nl-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/digi-data-nl-security.txt
- group: auth
  href: https://artifacts.apis.io/digi-data-nl/well-known/digi-data-nl-digi-data-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/digi-data-nl-digi-data-security.txt
- group: agent
  href: https://artifacts.apis.io/digi-data-nl/well-known/digi-data-nl-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/digi-data-nl-well-known.yml
- group: other
  href: https://artifacts.apis.io/digi-data-nl/hosts/digi-data-nl-hosts.yml
  title: ''
  type: Hosts
  url: hosts/digi-data-nl-hosts.yml
- group: build
  href: https://artifacts.apis.io/digi-data-nl/integrations/digi-data-nl-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/digi-data-nl-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/digi-data-nl/vendors/digi-data-nl-vendors.yml
  title: ''
  type: Vendors
  url: vendors/digi-data-nl-vendors.yml
- group: company
  title: ''
  type: Website
  url: https://www.digi-data.nl/
- group: auth
  href: https://artifacts.apis.io/digi-data-nl/security/digi-data-nl-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/digi-data-nl-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/digi-data-nl/security/digi-data-nl-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/digi-data-nl-domain-security.yml
- group: docs
  title: ''
  type: Documentation
  url: https://www.digi-data.nl/en/mcp
- group: start
  title: ''
  type: Login
  url: https://app.digi-data.nl/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.digi-data.nl/en/pricing
- group: company
  title: ''
  type: Blog
  url: https://www.digi-data.nl/en/blog
- group: operate
  title: ''
  type: HelpCenter
  url: https://www.digi-data.nl/en/faq
- group: operate
  title: ''
  type: Support
  url: https://www.digi-data.nl/en/contact
- group: company
  title: ''
  type: About
  url: https://www.digi-data.nl/en/about
- group: auth
  title: ''
  type: Security
  url: https://www.digi-data.nl/en/security
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.digi-data.nl/en/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.digi-data.nl/en/privacy
- group: build
  title: ''
  type: Integrations
  url: https://www.digi-data.nl/en/integrations
- group: agent
  title: ''
  type: LLMsTxt
  url: https://www.digi-data.nl/llms.txt
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/digidatabv/about/
- group: commercial
  href: https://artifacts.apis.io/digi-data-nl/terms/digi-data-nl-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/digi-data-nl-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/digi-data-nl/privacy/digi-data-nl-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/digi-data-nl-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/digi-data-nl/eligibility/digi-data-nl-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/digi-data-nl-eligibility.yml
created: '2026-11-05'
description: DigiData (DigiData B.V., KvK 96280328, Zuidlaren, the Netherlands; founded 2025) is Dutch AI dashboard and BI software for SMEs. It connects accounting, CRM and project-administration systems such as Exact Online, Twinfield, HubSpot, Simplicate, Xero and QuickBooks Online, periodically synchronises that data into a central, isolated environment, and builds interactive KPI dashboards with an AI agent, shareable without per-viewer licences. The synchronised data is also exposed via OData feeds for Power BI and Excel, CSV export, and a remote read-only MCP connection for AI assistants such as ChatGPT and Claude.
image: https://www.digi-data.nl/og-image.png
layout: provider
modified: '2026-11-05'
name: DigiData
nav: Providers
network: true
overview: 'DigiData is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Business Intelligence, Dashboards, AI Agents, and MCP.


  DigiData''s developer surface includes authentication, documentation, pricing, engineering blog, support, and 26 more developer resources.'
plans:
- name: DigiData Plans Pricing
  plan_count: 5
  slug: digi-data-nl-plans-pricing
random_paper: 11
rate_limits:
- limit_count: 0
  name: DigiData Rate Limits
  slug: digi-data-nl-rate-limits
scopes:
- name: DigiData Scopes
  scope_count: 3
  slug: digi-data-nl-scopes
  summary_line: 3 scopes
score:
  band: thin
  composite: 34.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.24
      facet: regulatory
      mean: 13.2
      score: 34.8
      weight: 0.15
    base: 31.13
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 34.37
  coverage:
    artifact_dirs: 20
    catalog_earned: 44.0
    catalog_earned_first_party: 12.0
    catalog_gap: 71.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 72.3
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 27.9
    discoverability: 76.7
    operational_transparency: 9.5
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - netherlands
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - benelux
    - europe
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 34.4
  provenance:
    conformance: first-party
    mcp: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 34.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: DigiData Authentication
  slug: digi-data-nl-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: DigiData Domain Security
  slug: digi-data-nl-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: DigiData Vulnerability Disclosure
  slug: digi-data-nl-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: digi-data-nl
tags:
- Company
- Business Intelligence
- Dashboards
- AI Agents
- MCP
- OData
- Power BI
- Data Integration
- Accounting
- Netherlands
website: https://www.digi-data.nl/
---
