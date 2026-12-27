---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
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
    auth_clarity: open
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 16.9
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: MCP server exposing Argentine oil & gas data via the Model Context Protocol.
  name: Energética MCP API
  slug: energ-tica-mcp-api
artifact_total: 6
common:
- group: operate
  href: https://artifacts.apis.io/energetica-ar/rate-limits/energetica-ar-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/energetica-ar-rate-limits.yml
- group: auth
  href: https://artifacts.apis.io/energetica-ar/security/energetica-ar-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/energetica-ar-vulnerability-disclosure.yml
- group: agent
  href: https://artifacts.apis.io/energetica-ar/mcp/energetica-ar-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/energetica-ar-mcp.yml
- group: auth
  href: https://artifacts.apis.io/energetica-ar/well-known/energetica-ar-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/energetica-ar-security.txt
- group: agent
  href: https://artifacts.apis.io/energetica-ar/well-known/energetica-ar-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/energetica-ar-well-known.yml
- group: other
  href: https://artifacts.apis.io/energetica-ar/hosts/energetica-ar-hosts.yml
  title: ''
  type: Hosts
  url: hosts/energetica-ar-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://energetica.ar/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://energetica.ar/privacy
- group: start
  title: ''
  type: Login
  url: https://energetica.ar/login
- group: docs
  title: ''
  type: Documentation
  url: https://energetica.ar/mcp/docs
- group: auth
  href: https://artifacts.apis.io/energetica-ar/security/energetica-ar-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/energetica-ar-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/energetica-ar/security/energetica-ar-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/energetica-ar-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://energetica.ar/
- group: commercial
  href: https://artifacts.apis.io/energetica-ar/terms/energetica-ar-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/energetica-ar-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/energetica-ar/privacy/energetica-ar-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/energetica-ar-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/energetica-ar/eligibility/energetica-ar-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/energetica-ar-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/energetica-ar/ai-preferences/energetica-ar-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/energetica-ar-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/energetica-ar/data-license/energetica-ar-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/energetica-ar-data-license.yml
coverage:
  checked: '2026-11-07'
  detail: MCP tools/list endpoint requires authentication, preventing contract discovery.
  evidence:
  - status: 406
    url: https://energetica.ar/api/mcp
  reason: auth-required
  state: gated
created: '2026-11-06'
description: Energética provides intelligent access to data from Vaca Muerta and the Argentine oil & gas sector. Users can ask questions in natural language and generate reports, graphics, and analyses with real, verified data. The platform integrates official sources to deliver accurate KPIs, visualizations, and traceable results for energy intelligence.
image: https://energetica.ar/brand/logo-energetica-landing.svg
layout: provider
mcp_servers:
- description: Remote MCP server at energetica.ar.
  name: Energética MCP Server
  slug: energetica-ar-mcp-yml
modified: '2026-11-06'
name: Energética
nav: Providers
network: true
overview: 'Energética is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Oil and Gas, Energy Data, Argentina, Artificial Intelligence, and Natural-Language.


  Energética''s developer surface includes documentation and 17 more developer resources.'
random_paper: 23
rate_limits:
- limit_count: 1
  name: Energética Rate Limits
  slug: energetica-ar-rate-limits
score:
  band: emerging
  composite: 22.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.5
      facet: regulatory
      mean: 13.2
      score: 16.5
      weight: 0.15
    base: 21.93
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 22.42
  coverage:
    artifact_dirs: 14
    catalog_earned: 45.0
    catalog_earned_first_party: 8.0
    catalog_gap: 70.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 9.3
    discoverability: 78.3
    operational_transparency: 28.6
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - argentina
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - latin-america
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 22.4
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 16.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Energética Authentication
  slug: energetica-ar-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Energética Domain Security
  slug: energetica-ar-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: vulnerability-disclosure
  name: Energética Vulnerability Disclosure
  slug: energetica-ar-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: energetica-ar
tags:
- Oil and Gas
- Energy Data
- Argentina
- Artificial Intelligence
- Natural-Language
website: https://energetica.ar/
---
