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
    auth_clarity: false
    cli: na
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 5.1
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/905trades-ca/llms/905trades-ca-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/905trades-ca-llms.txt
- group: agent
  href: https://artifacts.apis.io/905trades-ca/mcp/905trades-ca-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/905trades-ca-mcp.yml
- group: other
  href: https://artifacts.apis.io/905trades-ca/hosts/905trades-ca-hosts.yml
  title: ''
  type: Hosts
  url: hosts/905trades-ca-hosts.yml
- group: other
  href: https://artifacts.apis.io/905trades-ca/vendors/905trades-ca-vendors.yml
  title: ''
  type: Vendors
  url: vendors/905trades-ca-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://905trades.ca/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://905trades.ca/privacy/
- group: auth
  href: https://artifacts.apis.io/905trades-ca/security/905trades-ca-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/905trades-ca-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://905trades.ca/
- group: commercial
  href: https://artifacts.apis.io/905trades-ca/terms/905trades-ca-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/905trades-ca-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/905trades-ca/privacy/905trades-ca-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/905trades-ca-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/905trades-ca/eligibility/905trades-ca-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/905trades-ca-eligibility.yml
coverage:
  checked: '2026-10-31'
  detail: MCP endpoint only accepts POST, no GET spec available
  evidence:
  - status: 405
    url: https://905trades.ca/mcp
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-10-31'
description: 905 Trades is a Canadian platform that connects homeowners in the Greater Toronto Area with vetted residential trade professionals such as flooring installers, garage door specialists, carpet cleaners, and renovation contractors. The service operates on a referral fee model where contractors pay for leads, ensuring homeowners receive quotes directly from the tradespeople without additional charges from the platform. The site provides detailed service area coverage, partner information, and transparent terms and privacy policies.
image: https://905trades.ca/img/og-905-trades.png
layout: provider
mcp_servers:
- description: Remote MCP server at 905trades.ca.
  name: 905 Trades MCP Server
  slug: 905trades-ca-mcp-yml
modified: '2026-10-31'
name: 905 Trades
nav: Providers
network: true
overview: 905 Trades is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Home Services, Trade, Canada, and GTA.
random_paper: 2
score:
  band: minimal
  composite: 10.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.99
      facet: regulatory
      mean: 15.1
      score: 8.5
      weight: 0.15
    base: 11.37
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.38
  coverage:
    artifact_dirs: 10
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 58.3
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - canada
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 10.4
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 8.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: 905 Trades Domain Security
  slug: 905trades-ca-domain-security
  summary_line: TLSv1.3
slug: 905trades-ca
tags:
- Company
- Home Services
- Trade
- Canada
- GTA
website: https://905trades.ca/
---
