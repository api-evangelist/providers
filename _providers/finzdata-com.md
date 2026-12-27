---
access_model:
  confidence: medium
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
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: flavored
    agent_skills: verified
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: hosted
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: false
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: true
    well_known_catalog: true
  schema_version: '0.2'
  score: 46.7
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://api.finzdata.com
  baseurl_source: declared
  description: Point-in-time market data for US stocks, ETFs, futures, options gamma (GEX), macro series with every vintage, CFTC COT, crypto and FX.
  name: FinzData API
  slug: finzdata-api
artifact_total: 7
common:
- group: other
  href: https://artifacts.apis.io/finzdata-com/capabilities/finzdata-com-capability-edges.yml
  title: FinzData Business Capability Map
  type: CapabilityMap
  url: capabilities/finzdata-com-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/finzdata-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: auth
  title: ''
  type: Security
  url: https://finzdata.com/terms
- group: auth
  href: https://artifacts.apis.io/finzdata-com/well-known/finzdata-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/finzdata-com-security.txt
- group: auth
  href: https://artifacts.apis.io/finzdata-com/security/finzdata-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/finzdata-com-vulnerability-disclosure.yml
- group: commercial
  href: https://artifacts.apis.io/finzdata-com/plans/finzdata-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/finzdata-com-plans-pricing.yml
- group: auth
  href: https://artifacts.apis.io/finzdata-com/authentication/finzdata-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/finzdata-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/finzdata-com/conformance/finzdata-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/finzdata-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/finzdata-com/llms/finzdata-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/finzdata-com-llms.txt
- group: other
  href: https://artifacts.apis.io/finzdata-com/a2a/finzdata-com-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/finzdata-com-a2a.yml
- group: build
  href: https://artifacts.apis.io/finzdata-com/mcp/finzdata-com-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/finzdata-com-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/finzdata-com/mcp/finzdata-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/finzdata-com-mcp.yml
- group: agent
  href: https://artifacts.apis.io/finzdata-com/well-known/finzdata-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/finzdata-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/finzdata-com/hosts/finzdata-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/finzdata-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/finzdata-com/vendors/finzdata-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/finzdata-com-vendors.yml
- group: build
  href: https://artifacts.apis.io/finzdata-com/packages/finzdata-com-packages.yml
  title: ''
  type: SDKs
  url: packages/finzdata-com-packages.yml
- group: build
  href: https://artifacts.apis.io/finzdata-com/packages/finzdata-com-packages.yml
  title: ''
  type: Packages
  url: packages/finzdata-com-packages.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://finzdata.com/terms
- group: operate
  title: ''
  type: Support
  url: https://finzdata.com/support
- group: operate
  title: ''
  type: StatusPage
  url: https://finzdata.com/status
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://finzdata.com/privacy
- group: other
  title: ''
  type: Leadership
  url: https://data.finzdata.com/stock/team
- group: start
  title: ''
  type: GettingStarted
  url: https://finzdata.com/docs?ref=llms
- group: auth
  href: https://artifacts.apis.io/finzdata-com/security/finzdata-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/finzdata-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://finzdata.com/
- group: docs
  title: ''
  type: Documentation
  url: https://finzdata.com/docs
- group: docs
  title: ''
  type: APIReference
  url: https://api.finzdata.com/docs
- group: commercial
  title: ''
  type: Pricing
  url: https://finzdata.com/shop
- group: start
  title: ''
  type: SignUp
  url: https://finzdata.com/signin
- group: commercial
  href: https://artifacts.apis.io/finzdata-com/terms/finzdata-com-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/finzdata-com-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/finzdata-com/privacy/finzdata-com-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/finzdata-com-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/finzdata-com/eligibility/finzdata-com-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/finzdata-com-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/finzdata-com/ai-preferences/finzdata-com-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/finzdata-com-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/finzdata-com/data-license/finzdata-com-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/finzdata-com-data-license.yml
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://finzdata.com/.well-known/agent-skills/index.json
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://finzdata.com/.well-known/skills/index.json
created: '2026-10-30'
description: FinzData is a point‑in‑time market data API covering US equities, options and dealer gamma (GEX), futures, indices, currency futures, crypto and macro, with 26+ years of history. It offers over 16,000 US stocks since 2000, 139 futures markets, extensive fundamentals, 13F holdings, COT positioning, and macro series with every vintage. One API, a Python client (pip install finzdata) and an MCP server for AI agents provide free tier access and paid bundles for deeper coverage.
image: https://finzdata.com/assets/brand/finzdata-og.png
layout: provider
mcp_servers:
- description: Remote MCP server at api.finzdata.com requiring OAuth.
  name: FinzData MCP Server
  slug: finzdata-com-mcp-yml
modified: '2026-10-30'
name: FinzData
nav: Providers
network: true
overview: 'FinzData publishes 1 API contract indexed on the [APIs.io](https://apis.io/) network. Tagged areas include Finance, Market Data, Historical Data, and Python.


  FinzData''s developer surface includes authentication, support, getting-started guide, documentation, API reference, pricing, signup flow, and 29 more developer resources.'
plans:
- name: FinzData Plans Pricing
  plan_count: 3
  slug: finzdata-com-plans-pricing
random_paper: 13
score:
  band: developing
  composite: 48.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.93
      facet: regulatory
      mean: 20.6
      score: 33.5
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 47.53
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 48.76
  coverage:
    artifact_dirs: 24
    catalog_earned: 44.0
    catalog_earned_first_party: 12.0
    catalog_gap: 71.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 76.6
    contract_governance: 4.5
    contract_quality: 38.0
    developer_ergonomics: 52.9
    discoverability: 85.0
    operational_transparency: 23.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 48.8
  provenance:
    conformance: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 1
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Securities & Market Data
    regime_id: securities_market_data
    score: 33.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/finzdata-com/finzdata-com-2026-11-03T132044.png
security:
- kind: authentication
  name: FinzData Authentication
  slug: finzdata-com-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: FinzData Domain Security
  slug: finzdata-com-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: vulnerability-disclosure
  name: FinzData Vulnerability Disclosure
  slug: finzdata-com-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 1
skills:
- name: search-datasets
  slug: finzdata-com-search_datasets-skill
  url: https://artifacts.apis.io/finzdata-com/skills/finzdata-com-search_datasets-skill.md
slug: finzdata-com
tags:
- Finance
- Market Data
- Historical Data
- Python
website: https://finzdata.com/
---
