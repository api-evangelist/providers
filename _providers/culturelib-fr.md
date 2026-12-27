---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - plans
  - authentication
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: documented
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
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 25.9
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://www.culturelib.fr/api/v1
  baseurl_source: declared
  description: Public read-only JSON API (v1, no key, 60 requests/minute/IP) over the CultureLib Discover catalogue of French live performances, with search and cursor pagination (GET /api/v1/shows), show detail wit
  name: CultureLib Discover API
  slug: culturelib-discover-api
artifact_total: 10
common:
- group: build
  href: https://artifacts.apis.io/culturelib-fr/integrations/culturelib-fr-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/culturelib-fr-integration-edges.yml
- group: operate
  href: https://artifacts.apis.io/culturelib-fr/rate-limits/culturelib-fr-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/culturelib-fr-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/culturelib-fr/plans/culturelib-fr-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/culturelib-fr-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/culturelib-fr/rules/culturelib-fr-rules.yml
  title: ''
  type: Spectral
  url: rules/culturelib-fr-rules.yml
- group: design
  href: https://artifacts.apis.io/culturelib-fr/vocabulary/culturelib-fr-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/culturelib-fr-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/culturelib-fr/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/culturelib-fr/conventions/culturelib-fr-conventions.yml
  title: ''
  type: Conventions
  url: conventions/culturelib-fr-conventions.yml
- group: design
  href: https://artifacts.apis.io/culturelib-fr/lifecycle/culturelib-fr-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/culturelib-fr-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/culturelib-fr/conformance/culturelib-fr-conformance.yml
  title: ''
  type: Conformance
  url: conformance/culturelib-fr-conformance.yml
- group: other
  href: https://artifacts.apis.io/culturelib-fr/overlays/culturelib-fr-culturelib-discover-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/culturelib-fr-culturelib-discover-api-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/culturelib-fr/llms/culturelib-fr-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/culturelib-fr-llms.txt
- group: build
  href: https://artifacts.apis.io/culturelib-fr/mcp/culturelib-fr-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/culturelib-fr-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/culturelib-fr/mcp/culturelib-fr-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/culturelib-fr-mcp.yml
- group: other
  href: https://artifacts.apis.io/culturelib-fr/hosts/culturelib-fr-hosts.yml
  title: ''
  type: Hosts
  url: hosts/culturelib-fr-hosts.yml
- group: other
  href: https://artifacts.apis.io/culturelib-fr/vendors/culturelib-fr-vendors.yml
  title: ''
  type: Vendors
  url: vendors/culturelib-fr-vendors.yml
- group: auth
  href: https://artifacts.apis.io/culturelib-fr/security/culturelib-fr-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/culturelib-fr-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.culturelib.fr/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://www.culturelib.fr/developers
- group: docs
  title: ''
  type: Documentation
  url: https://www.culturelib.fr/developers
- group: agent
  title: ''
  type: LLMsTxt
  url: https://www.culturelib.fr/llms.txt
- group: start
  title: ''
  type: Login
  url: https://www.culturelib.fr/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.culturelib.fr/cgu
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.culturelib.fr/confidentialite
- group: operate
  title: ''
  type: Support
  url: mailto:tbalcinha@culturelib.fr
- group: commercial
  href: https://artifacts.apis.io/culturelib-fr/terms/culturelib-fr-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/culturelib-fr-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/culturelib-fr/privacy/culturelib-fr-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/culturelib-fr-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/culturelib-fr/eligibility/culturelib-fr-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/culturelib-fr-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/culturelib-fr/data-license/culturelib-fr-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/culturelib-fr-data-license.yml
created: '2026-11-04'
description: 'CultureLib (culturelib.fr) is a French cultural-benefits platform for employers, works councils (CSE) and HR: companies allocate a monthly culture budget per employee, who books theatre, concerts, exhibitions, museums and creative workshops from its catalogue. Its CultureLib Discover service aggregates and reconciles the French cultural offer with multi-reseller offers (Fnac Spectacles, BilletReduc, L''Officiel des spectacles...), prices, availability and freshness, exposed read-only without a key through a REST API v1 (/api/v1, 60 requests/min/IP) and a remote MCP server (culturelib-discover).'
examples:
- key_count: 6
  name: CultureLib Get Meta Response
  slug: culturelib-fr-get-meta-response
- key_count: 4
  name: CultureLib Get Shows Response
  slug: culturelib-fr-get-shows-response
image: https://www.culturelib.fr/logocl.png
layout: provider
mcp_servers:
- description: Official remote MCP server (streamable HTTP, no key) for the CultureLib Discover catalogue of French cultural events, advertised on https://www.culturelib.fr/developers and https://www.culturelib.fr/l
  name: CultureLib Discover MCP Server
  slug: culturelib-discover-mcp-server
modified: '2026-11-04'
name: CultureLib
nav: Providers
network: true
overview: 'CultureLib is listed with 1 API on the [APIs.io](https://apis.io/) network: Discover API. Tagged areas include Company, Culture, Event, Ticketing, and Employee Benefits.


  The CultureLib catalog on APIs.io includes 1 Spectral governance ruleset.


  CultureLib''s developer surface includes documentation, support, and 26 more developer resources.'
plans:
- name: CultureLib Plans Pricing
  plan_count: 1
  slug: culturelib-fr-plans-pricing
random_paper: 24
rate_limits:
- limit_count: 1
  name: CultureLib Rate Limits
  slug: culturelib-fr-rate-limits
rules:
- authorship: generated
  effective_rule_count: 68
  extends:
  - spectral:oas
  name: CultureLib API Rules
  rule_count: 27
  severity_counts:
    error: 25
    hint: 0
    info: 1
    warn: 1
  slug: culturelib-fr-rules
score:
  band: thin
  composite: 27.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.81
      facet: regulatory
      mean: 15.1
      score: 9.7
      weight: 0.15
    base: 28.21
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 27.4
  coverage:
    artifact_dirs: 27
    catalog_earned: 58.8
    catalog_earned_first_party: 16.0
    catalog_gap: 56.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 48.9
    contract_governance: 22.0
    contract_quality: 10.7
    developer_ergonomics: 15.7
    discoverability: 75.0
    operational_transparency: 19.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - france
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - france-iberia
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 27.4
  provenance:
    conformance: derived
    contracts:
      callable: 0.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 9.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: CultureLib Authentication
  slug: culturelib-fr-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: CultureLib Domain Security
  slug: culturelib-fr-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
skill_count: 1
skills:
- name: culturelib-search-shows
  slug: culturelib-fr-search-shows
  url: https://artifacts.apis.io/culturelib-fr/skills/culturelib-fr-search-shows.md
slug: culturelib-fr
tags:
- Company
- Culture
- Event
- Ticketing
- Employee Benefits
- France
- MCP
- Entertainment
website: https://www.culturelib.fr/
---
