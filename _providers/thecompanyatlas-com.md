---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 20.2
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: API providing access to company and trade data via MCP endpoints (e.g., https://thecompanyatlas.com/mcp/australia).
  name: The Company Atlas API
  slug: the-company-atlas-api
artifact_total: 3
common:
- group: agent
  href: https://artifacts.apis.io/thecompanyatlas-com/llms/thecompanyatlas-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/thecompanyatlas-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/thecompanyatlas-com/mcp/thecompanyatlas-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/thecompanyatlas-com-mcp.yml
- group: agent
  href: https://artifacts.apis.io/thecompanyatlas-com/well-known/thecompanyatlas-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/thecompanyatlas-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/thecompanyatlas-com/hosts/thecompanyatlas-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/thecompanyatlas-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/thecompanyatlas-com/vendors/thecompanyatlas-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/thecompanyatlas-com-vendors.yml
- group: auth
  href: https://artifacts.apis.io/thecompanyatlas-com/security/thecompanyatlas-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/thecompanyatlas-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://thecompanyatlas.com/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://thecompanyatlas.com/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://thecompanyatlas.com/terms
- group: commercial
  title: ''
  type: Pricing
  url: https://thecompanyatlas.com/mcp/pricing
- group: commercial
  href: https://artifacts.apis.io/thecompanyatlas-com/terms/thecompanyatlas-com-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/thecompanyatlas-com-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/thecompanyatlas-com/privacy/thecompanyatlas-com-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/thecompanyatlas-com-privacy-policy.yml
- group: docs
  href: https://artifacts.apis.io/thecompanyatlas-com/ai-preferences/thecompanyatlas-com-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/thecompanyatlas-com-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/thecompanyatlas-com/data-license/thecompanyatlas-com-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/thecompanyatlas-com-data-license.yml
coverage:
  checked: '2026-10-29'
  detail: Main website and pricing pages are rendered via JavaScript with no machine‑readable API specification.
  evidence:
  - status: 200
    url: https://thecompanyatlas.com/
  reason: js-rendered-docs
  state: unreadable
created: '2026-10-29'
description: The Company Atlas aggregates customs trade data from 36 international markets, offering tools to look up individual import and export declarations, rank companies behind products or routes, and explore detailed trade records. Data spans from 2012 to 2026 across registries such as Australia ABN, US Colorado, Hong Kong, UK Companies House, and many others, providing comprehensive insights for businesses, researchers, and analysts.
image: https://thecompanyatlas.com/favicon.ico
layout: provider
mcp_servers:
- description: Remote MCP server at thecompanyatlas.com.
  name: thecompanyatlas-com MCP Server
  slug: thecompanyatlas-com-mcp-yml
modified: '2026-10-29'
name: thecompanyatlas-com
nav: Providers
network: true
overview: 'thecompanyatlas-com is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Customs, Trade Data, and Data Platform.


  thecompanyatlas-com''s developer surface includes pricing and 13 more developer resources.'
random_paper: 17
score:
  band: emerging
  composite: 13.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.15
      facet: regulatory
      mean: 15.1
      score: 14.1
      weight: 0.15
    base: 13.49
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.34
  coverage:
    artifact_dirs: 13
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 38.3
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 58.3
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 13.3
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 14.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/thecompanyatlas-com/thecompanyatlas-com-2026-11-03T144616.png
security:
- kind: domain-security
  name: thecompanyatlas-com Domain Security
  slug: thecompanyatlas-com-domain-security
  summary_line: TLSv1.3
slug: thecompanyatlas-com
tags:
- Company
- Customs
- Trade Data
- Data Platform
website: https://thecompanyatlas.com/
---
