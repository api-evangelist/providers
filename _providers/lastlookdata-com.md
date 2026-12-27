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
  band: agent-ready
  dimensions:
    agent_card: flavored
    agent_skills: documented
    agentic_access: false
    agentic_commerce: self
    auth_clarity: false
    cli: false
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: na
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: na
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 37.0
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Financial market data API for AI agents providing treasury yields, mortgage rates, FX rates, energy prices, macro indicators, and company fundamentals.
  name: LastLook Data API
  slug: lastlook-data-api
- baseURL: https://api.lastlookdata.com
  baseurl_source: declared
  description: Pre-built multi-series bundles — one payment, parallel data fetch
  name: lastlookdata-com Bundles API
  slug: lastlookdata-com-bundles-api
- baseURL: https://api.lastlookdata.com
  baseurl_source: declared
  description: Economic data release schedule
  name: lastlookdata-com Calendar API
  slug: lastlookdata-com-calendar-api
- baseURL: https://api.lastlookdata.com
  baseurl_source: declared
  description: Computed and interpreted market signals
  name: lastlookdata-com Derived API
  slug: lastlookdata-com-derived-api
- baseURL: https://api.lastlookdata.com
  baseurl_source: declared
  description: Federal Reserve Economic Data — raw series
  name: lastlookdata-com FRED API
  slug: lastlookdata-com-fred-api
- baseURL: https://api.lastlookdata.com
  baseurl_source: declared
  conformant_ops: 0
  description: No payment required
  name: lastlookdata-com Free API
  slug: lastlookdata-com-free-api
- baseURL: https://api.lastlookdata.com
  baseurl_source: declared
  description: G10 FX rates via European Central Bank
  name: lastlookdata-com FX API
  slug: lastlookdata-com-fx-api
artifact_total: 11
common:
- group: other
  href: https://artifacts.apis.io/lastlookdata-com/capabilities/lastlookdata-com-capability-edges.yml
  title: lastlookdata-com Business Capability Map
  type: CapabilityMap
  url: capabilities/lastlookdata-com-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/lastlookdata-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/lastlookdata-com/llms/lastlookdata-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/lastlookdata-com-llms.txt
- group: other
  href: https://artifacts.apis.io/lastlookdata-com/a2a/lastlookdata-com-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/lastlookdata-com-a2a.yml
- group: agent
  href: https://artifacts.apis.io/lastlookdata-com/mcp/lastlookdata-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/lastlookdata-com-mcp.yml
- group: other
  href: https://artifacts.apis.io/lastlookdata-com/hosts/lastlookdata-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/lastlookdata-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/lastlookdata-com/vendors/lastlookdata-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/lastlookdata-com-vendors.yml
- group: docs
  title: ''
  type: APIReference
  url: https://lastlookdata.com/llms.txt
- group: auth
  href: https://artifacts.apis.io/lastlookdata-com/security/lastlookdata-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/lastlookdata-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://lastlookdata.com/
- group: docs
  title: ''
  type: Documentation
  url: https://lastlookdata.com/docs
- group: commercial
  title: ''
  type: TermsOfService
  url: https://lastlookdata.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://lastlookdata.com/privacy
- group: commercial
  href: https://artifacts.apis.io/lastlookdata-com/terms/lastlookdata-com-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/lastlookdata-com-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/lastlookdata-com/privacy/lastlookdata-com-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/lastlookdata-com-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/lastlookdata-com/eligibility/lastlookdata-com-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/lastlookdata-com-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/lastlookdata-com/ai-preferences/lastlookdata-com-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/lastlookdata-com-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/lastlookdata-com/data-license/lastlookdata-com-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/lastlookdata-com-data-license.yml
coverage:
  detail: Provider docs are HTML with no discoverable OpenAPI/AsyncAPI/GraphQL spec.
  evidence:
  - status: 200
    url: https://api.lastlookdata.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-10-30'
description: LastLook Data provides financial market data APIs tailored for AI agents, offering real-time treasury yields, mortgage rates, foreign exchange, macro indicators, cryptocurrency prices, and company fundamentals. Access is managed via x402 micropayments on Base, eliminating the need for API keys, subscriptions, or minimum usage requirements. The service delivers up-to-date data sourced from FRED and other providers, enabling agents to integrate financial insights directly into their workflows without friction.
image: https://pub-bb2e103a32db4e198524a2e9ed8f35b4.r2.dev/3462a646-aab8-4390-b2df-41261d98705b/id-preview-7caf2c69--5899bcfa-c8a8-4d62-a089-9293a252704d.lovable.app-1778428867741.png
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.lastlookdata.com.
  name: lastlookdata-com MCP Server
  slug: lastlookdata-com-mcp-yml
modified: '2026-10-30'
name: lastlookdata-com
nav: Providers
network: true
overview: 'lastlookdata-com publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 7 APIs, including LastLook Data API, Bundles API, Calendar API, and 4 more. Tagged areas include Company, Finance, Data, Artificial Intelligence, and Market Data.


  lastlookdata-com''s developer surface includes API reference, documentation, and 16 more developer resources.'
random_paper: 7
score:
  band: thin
  composite: 35.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.37
      facet: regulatory
      mean: 20.6
      score: 11.5
      weight: 0.15
    base: 37.13
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 35.77
  coverage:
    artifact_dirs: 31
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 68.0
    catalog_max: 100.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 65.2
    contract_governance: 0.0
    contract_quality: 51.6
    developer_ergonomics: 22.6
    discoverability: 66.7
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 35.8
  provenance:
    conformance: unknown
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 7
    mcp: first-party
    skills: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Securities & Market Data
    regime_id: securities_market_data
    score: 11.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/lastlookdata-com/lastlookdata-com-2026-11-03T134649.png
security:
- kind: authentication
  name: lastlookdata-com Authentication
  slug: lastlookdata-com-authentication
  summary_line: 0 schemes
- kind: domain-security
  name: lastlookdata-com Domain Security
  slug: lastlookdata-com-domain-security
  summary_line: TLSv1.3 · HSTS
skill_count: 1
skills:
- name: lastlookdata-com-main
  slug: lastlookdata-com-main
  url: https://artifacts.apis.io/lastlookdata-com/skills/lastlookdata-com-main.md
slug: lastlookdata-com
tags:
- Company
- Finance
- Data
- Artificial Intelligence
- Market Data
website: https://lastlookdata.com/
---
