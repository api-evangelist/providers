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
  band: human-only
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
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 2.2
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: API for golf product data from UK retailers
  name: Golf Product API
  slug: golf-product-api
artifact_total: 4
common:
- group: auth
  href: https://artifacts.apis.io/caddence-golf/security/caddence-golf-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/caddence-golf-vulnerability-disclosure.yml
- group: design
  href: https://artifacts.apis.io/caddence-golf/conformance/caddence-golf-conformance.yml
  title: ''
  type: Conformance
  url: conformance/caddence-golf-conformance.yml
- group: agent
  href: https://artifacts.apis.io/caddence-golf/llms/caddence-golf-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/caddence-golf-llms.txt
- group: agent
  href: https://artifacts.apis.io/caddence-golf/mcp/caddence-golf-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/caddence-golf-mcp.yml
- group: auth
  href: https://artifacts.apis.io/caddence-golf/well-known/caddence-golf-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/caddence-golf-security.txt
- group: agent
  href: https://artifacts.apis.io/caddence-golf/well-known/caddence-golf-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/caddence-golf-well-known.yml
- group: other
  href: https://artifacts.apis.io/caddence-golf/hosts/caddence-golf-hosts.yml
  title: ''
  type: Hosts
  url: hosts/caddence-golf-hosts.yml
- group: other
  href: https://artifacts.apis.io/caddence-golf/vendors/caddence-golf-vendors.yml
  title: ''
  type: Vendors
  url: vendors/caddence-golf-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://caddence.golf/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://caddence.golf/privacy
- group: auth
  href: https://artifacts.apis.io/caddence-golf/security/caddence-golf-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/caddence-golf-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/caddence-golf/security/caddence-golf-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/caddence-golf-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://caddence.golf/
- group: commercial
  href: https://artifacts.apis.io/caddence-golf/terms/caddence-golf-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/caddence-golf-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/caddence-golf/privacy/caddence-golf-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/caddence-golf-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/caddence-golf/eligibility/caddence-golf-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/caddence-golf-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/caddence-golf/ai-preferences/caddence-golf-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/caddence-golf-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/caddence-golf/data-license/caddence-golf-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/caddence-golf-data-license.yml
created: '2026-11-03'
description: Caddence provides a platform to compare golf equipment prices and price history across UK retailers. It aggregates data from over 40 retailers, covering new and used clubs, and updates daily to help golfers find the best deals. The service offers price tracking, historical trends, and alerts, aiming to simplify equipment shopping for enthusiasts and professionals alike.
image: https://caddence.golf/og/home.png
layout: provider
mcp_servers:
- description: Remote MCP server at caddence.golf.
  name: Caddence MCP Server
  slug: caddence-golf-mcp-yml
modified: '2026-11-03'
name: Caddence
nav: Providers
network: true
overview: Caddence is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Golf, Price Comparison, Retail, Data Analytics, and United Kingdom.
random_paper: 36
score:
  band: emerging
  composite: 17.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.2
      facet: regulatory
      mean: 15.1
      score: 23.1
      weight: 0.15
    base: 16.65
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 17.85
  coverage:
    artifact_dirs: 15
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 31.9
    contract_governance: 4.5
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 85.0
    operational_transparency: 9.5
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-kingdom
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - united-kingdom-ireland
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 17.9
  provenance:
    conformance: derived
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 23.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/caddence-golf/caddence-golf-2026-12-08T195137.png
security:
- kind: domain-security
  name: Caddence Domain Security
  slug: caddence-golf-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Caddence Vulnerability Disclosure
  slug: caddence-golf-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: caddence-golf
tags:
- Golf
- Price Comparison
- Retail
- Data Analytics
- United Kingdom
website: https://caddence.golf/
---
