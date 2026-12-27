---
access_model:
  confidence: medium
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
  - rate-limits
  - security
  - sandbox
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: na
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: documented
    idempotency: na
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: false
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: paginated
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 40.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Car Check Agentic Access
  operation_count: 8
  slug: carcheck-app-agentic-access
  summary_line: 8 operations
api_count: 1
apis:
- baseURL: https://carcheck.app/api/v1
  baseurl_source: declared
  description: Public read-only REST API for Car Check product facts, UK coverage and package prices, vehicle-history review workflows in Markdown or JSON, and simulated sample reports in JSON and PDF. No API key is
  name: Car Check API
  slug: car-check-api
- description: Remote MCP server over Streamable HTTP. Sample report tools work without sign-in; starting a UK registration check, using a report credit and opening owned reports require OAuth through an approved cl
  name: Car Check MCP Server
  slug: car-check-mcp
artifact_total: 8
common:
- group: agent
  href: https://artifacts.apis.io/carcheck-app/agentic-access/carcheck-app-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/carcheck-app-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/carcheck-app/rate-limits/carcheck-app-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/carcheck-app-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/carcheck-app/rules/carcheck-app-rules.yml
  title: ''
  type: Spectral
  url: rules/carcheck-app-rules.yml
- group: design
  href: https://artifacts.apis.io/carcheck-app/conventions/carcheck-app-conventions.yml
  title: ''
  type: Conventions
  url: conventions/carcheck-app-conventions.yml
- group: start
  href: https://artifacts.apis.io/carcheck-app/sandbox/carcheck-app-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/carcheck-app-sandbox.yml
- group: design
  href: https://artifacts.apis.io/carcheck-app/errors/carcheck-app-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/carcheck-app-problem-types.yml
- group: design
  href: https://artifacts.apis.io/carcheck-app/conformance/carcheck-app-conformance.yml
  title: ''
  type: Conformance
  url: conformance/carcheck-app-conformance.yml
- group: build
  href: https://artifacts.apis.io/carcheck-app/mcp/carcheck-app-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/carcheck-app-tool-crosswalk.yml
- group: design
  title: ''
  type: Webhooks
  url: https://carcheck.app/integrations/webhooks
- group: commercial
  href: https://artifacts.apis.io/carcheck-app/plans/carcheck-app-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/carcheck-app-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/carcheck-app/llms/carcheck-app-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/carcheck-app-llms.txt
- group: agent
  href: https://artifacts.apis.io/carcheck-app/well-known/carcheck-app-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/carcheck-app-well-known.yml
- group: other
  href: https://artifacts.apis.io/carcheck-app/hosts/carcheck-app-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/carcheck-app-hosts.yml
- group: other
  href: https://artifacts.apis.io/carcheck-app/vendors/carcheck-app-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/carcheck-app-vendors.yml
- group: auth
  title: ''
  type: TrustCenter
  url: https://carcheck.app/trust-center
- group: auth
  href: https://artifacts.apis.io/carcheck-app/security/carcheck-app-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/carcheck-app-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://carcheck.app
- group: docs
  title: ''
  type: Documentation
  url: https://carcheck.app/ai/mcp
- group: commercial
  title: ''
  type: Pricing
  url: https://carcheck.app/pricing
- group: start
  title: ''
  type: Login
  url: https://carcheck.app/login
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://carcheck.app/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://carcheck.app/terms-of-use
- group: start
  title: ''
  type: DeveloperPortal
  url: https://carcheck.app/developers
- group: docs
  title: ''
  type: APIReference
  url: https://carcheck.app/developers
- group: operate
  title: ''
  type: Support
  url: https://carcheck.app/help
created: '2026-12-16'
description: Car Check is an independent UK used-car history product operated by SHARK INTELLIGENCE - FZCO. From a UK registration or VIN it returns a free summary (vehicle details, MOT and tax status, recorded mileage) and a paid full report adding finance, theft, write-off and mileage records with a PDF download. It publishes a public read-only REST API under /api/v1 (product facts, review workflows and a sample-report sandbox) described by its own OpenAPI, and a remote MCP server over Streamable HTTP at carcheck.app/api/mcp whose account tools use OAuth.
image: https://carcheck.app/optimized-images/search-landscape-09-026af600507c90da-1983.jpg
layout: provider
mcp_servers:
- description: Car Check's own remote MCP server over Streamable HTTP, documented at https://carcheck.app/ai/mcp and published in the MCP Registry as app.carcheck/mcp. Sample-report tools work without sign-in; regis
  name: Car Check MCP
  slug: car-check-mcp
modified: '2026-12-21'
name: Car Check
nav: Providers
network: true
overview: 'Car Check publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs. Tagged areas include Automotive, Vehicle History, Used Cars, United Kingdom, and Consumer.


  The Car Check catalog on APIs.io includes 1 Spectral governance ruleset.


  Car Check''s developer surface includes sandbox, documentation, pricing, API reference, support, and 20 more developer resources.'
plans:
- name: Car Check Plans Pricing
  plan_count: 4
  slug: carcheck-app-plans-pricing
random_paper: 26
rate_limits:
- limit_count: 3
  name: Car Check Rate Limits
  slug: carcheck-app-rate-limits
rules:
- authorship: generated
  effective_rule_count: 78
  extends:
  - spectral:oas
  name: Car Check API Rules
  rule_count: 37
  severity_counts:
    error: 34
    hint: 0
    info: 2
    warn: 1
  slug: carcheck-app-rules
score:
  band: developing
  composite: 52.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.74
      facet: regulatory
      mean: 15.1
      score: 26.7
      weight: 0.15
    base: 50.71
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 52.45
  coverage:
    artifact_dirs: 17
    catalog_earned: 65.5
    catalog_earned_first_party: 24.0
    catalog_gap: 49.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 31.0
  facets:
    access_clarity: 68.1
    contract_governance: 18.2
    contract_quality: 48.0
    developer_ergonomics: 48.8
    discoverability: 85.0
    operational_transparency: 35.7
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
  previous_composite: 21.4
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 1
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 26.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: rising
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
security:
- kind: domain-security
  name: Car Check Domain Security
  slug: carcheck-app-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: carcheck-app
tags:
- Automotive
- Vehicle History
- Used Cars
- United Kingdom
- Consumer
- MCP
website: https://carcheck.app
---
