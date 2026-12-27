---
access_model:
  confidence: low
  gated: none
  gated_source:
  - onboarding
  label: Open access
  onboarding: open
  pricing: unknown
  public: true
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
    well_known_catalog: false
  schema_version: '0.2'
  score: 5.8
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: Remote Model Context Protocol server (Streamable HTTP, JSON-RPC 2.0, protocolVersion 2025-06-18) that exposes Compera's daily-refreshed Swedish price and service comparison data as tools for AI agents
  name: Compera MCP Server
  slug: compera-mcp-server
- description: Machine-readable JSON versions of Compera's published market indexes, listed in compera.se/llms.txt. They cover the Compera Ränteindex (lowest effective consumer loan rate, updated daily), Prisspridni
  name: Compera Open Data Indexes
  slug: compera-open-data-indexes
artifact_total: 7
common:
- group: design
  href: https://artifacts.apis.io/compera-se/conventions/compera-se-conventions.yml
  title: ''
  type: Conventions
  url: conventions/compera-se-conventions.yml
- group: design
  href: https://artifacts.apis.io/compera-se/lifecycle/compera-se-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/compera-se-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/compera-se/conformance/compera-se-conformance.yml
  title: ''
  type: Conformance
  url: conformance/compera-se-conformance.yml
- group: agent
  href: https://artifacts.apis.io/compera-se/llms/compera-se-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/compera-se-llms.txt
- group: other
  href: https://artifacts.apis.io/compera-se/hosts/compera-se-hosts.yml
  title: ''
  type: Hosts
  url: hosts/compera-se-hosts.yml
- group: build
  href: https://artifacts.apis.io/compera-se/integrations/compera-se-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/compera-se-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/compera-se/vendors/compera-se-vendors.yml
  title: ''
  type: Vendors
  url: vendors/compera-se-vendors.yml
- group: auth
  href: https://artifacts.apis.io/compera-se/security/compera-se-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/compera-se-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://compera.se/
- group: company
  title: ''
  type: AboutUs
  url: https://compera.se/om-oss
- group: operate
  title: ''
  type: Support
  url: https://compera.se/kontakt
- group: other
  title: ''
  type: Email
  url: mailto:hej@compera.se
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://compera.se/integritetspolicy
- group: company
  title: ''
  type: Blog
  url: https://compera.se/nyheter
- group: company
  title: ''
  type: Newsroom
  url: https://compera.se/press
- group: docs
  title: ''
  type: Guides
  url: https://compera.se/guide
- group: other
  title: ''
  type: Widgets
  url: https://compera.se/verktyg
- group: other
  title: ''
  type: Advertising
  url: https://compera.se/annonsera
- group: build
  title: ''
  type: GitHubRepository
  url: https://github.com/fredxhansson-cmyk/compera-mcp
- group: start
  title: ''
  type: MCPRegistry
  url: https://registry.modelcontextprotocol.io/v0/servers?search=compera
- group: other
  href: https://artifacts.apis.io/compera-se/privacy/compera-se-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/compera-se-privacy-policy.yml
created: '2026-11-04'
description: Compera (compera.se) is an independent, free Swedish consumer comparison service, operated by Vibez, that compares electricity contracts, broadband, mobile subscriptions, loans, mortgages, insurance, VPN, AI tools and 80+ other categories, recalculating prices nightly and publishing its own market data such as the Compera Ränteindex and an electricity spot-price index (Elprisindex) per price area SE1-SE4. It publishes a remote MCP server (streamable HTTP at https://compera.se/mcp) listed in the official MCP Registry as io.github.fredxhansson-cmyk/compera, exposing live Swedish price and service comparison as tools for AI agents.
image: https://compera.se/og-default.webp
layout: provider
mcp_servers:
- description: ''
  name: Compera MCP Server
  slug: mcp
modified: '2026-11-04'
name: Compera
nav: Providers
network: true
overview: 'Compera is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Price Comparison, Sweden, Consumer Finance, and Insurance.


  Compera''s developer surface includes support, engineering blog, and 19 more developer resources.'
plans:
- name: Compera Plans Pricing
  plan_count: 0
  slug: compera-se-plans-pricing
random_paper: 4
rate_limits:
- limit_count: 0
  name: Compera Rate Limits
  slug: compera-se-rate-limits
score:
  band: emerging
  composite: 12.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.17
      facet: regulatory
      mean: 16.6
      score: 8.8
      weight: 0.15
    base: 13.8
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.63
  coverage:
    artifact_dirs: 18
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 8.1
    discoverability: 76.7
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - sweden
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - nordics
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 12.6
  provenance:
    conformance: first-party
    mcp: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Insurance
    regime_id: insurance
    score: 8.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Compera Authentication
  slug: compera-se-authentication
  summary_line: 0 schemes
- kind: domain-security
  name: Compera Domain Security
  slug: compera-se-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
slug: compera-se
tags:
- Company
- Price Comparison
- Sweden
- Consumer Finance
- Insurance
- Electricity
- Broadband
- MCP
website: https://compera.se/
---
