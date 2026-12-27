---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Free · Open access
  onboarding: open
  pricing: free
  public: true
  source:
  - plans
  - authentication
  - rate-limits
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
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
    error_semantics: verified
    event_surface_described: false
    idempotency: derived
    markdown_negotiation: na
    mcp_registry_listing: hosted
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: true
    openapi_examples: partial
    operation_distinctiveness: distinct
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
    well_known_catalog: true
  schema_version: '0.2'
  score: 41.8
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://flatin.pt/api/v1
  baseurl_source: declared
  conformant_ops: 0
  description: 'Keyless public endpoints: IMI rates and IMT calculation.'
  name: flatin.pt Public API
  phrasing_intents:
  - id: imi_rates_api_v1_imi_rates_get
    intent: List IMI rates for all municipalities
    question: What is the yearly urban IMI rate for every Portuguese municipality?
  - id: imi_rates_csv_api_v1_imi_rates_csv_get
    intent: Download all IMI rates as CSV
    question: Can I download every municipality's IMI rate as a CSV file?
  - id: imi_rate_api_v1_imi_rates__codigo__get
    intent: Get the IMI rate for one municipality
    question: What is the IMI rate for a specific municipality?
  - id: imt_calculate_api_v1_imt_calculate_post
    intent: Calculate IMT, stamp duty and deed costs for a purchase
    question: How much extra do I pay on top of a property's price for IMT and stamp duty in Portugal?
  phrasing_ops: 4
  slug: flatin-pt-public-api
- baseURL: https://flatin.pt
  baseurl_source: declared
  description: 'Acting on a person''s behalf: a request to a licensed agency (only after the person agrees to the consent text) and an email subscription (double opt-in).'
  name: flatin.pt Actions API
  phrasing_intents:
  - id: consultation_api_v1_consultation_post
    intent: Request a consultation with a licensed agency
    question: How do I get a licensed real estate agency to contact me about a property in Portugal?
  - id: subscriptions_api_v1_subscriptions_post
    intent: Subscribe an email to development or construction alerts
    question: Can I get an email when new property developments are listed in a city?
  phrasing_ops: 2
  slug: flatin-pt-actions-api
- baseURL: https://flatin.pt
  baseurl_source: declared
  conformant_ops: 0
  description: Where to live, municipality figures, construction barometer and the glossary — the same answers as the MCP tools.
  name: flatin.pt Places API
  phrasing_intents:
  - id: where_to_live_index_api_v1_where_to_live_get
    intent: List where-to-live guides
    question: Which cities and regions have a flatin.pt where-to-live guide?
  - id: where_to_live_api_v1_where_to_live__city__get
    intent: Get a city's where-to-live verdict
    question: Is it good to live in a particular area of a city?
  - id: municipalities_compare_api_v1_municipalities_compare_get
    intent: Compare municipalities side by side
    question: How do two municipalities compare on key figures?
  - id: municipality_stats_api_v1_municipalities__municipality__stats_get
    intent: Get everything flatin.pt publishes about a municipality
    question: What does flatin.pt publish about one municipality?
  - id: construction_barometer_api_v1_construction_barometer_get
    intent: Get the construction barometer
    question: How many building-works cases are there in a municipality?
  - id: glossary_index_api_v1_glossary_get
    intent: List the home-buying glossary terms
    question: What terms are in the flatin.pt home-buying glossary?
  - id: glossary_term_api_v1_glossary__term__get
    intent: Look up one glossary term
    question: What does a specific home-buying term mean?
  phrasing_ops: 7
  slug: flatin-pt-places-api
artifact_total: 13
common:
- group: other
  href: https://artifacts.apis.io/flatin-pt/capabilities/flatin-pt-capability-edges.yml
  title: flatin.pt Business Capability Map
  type: CapabilityMap
  url: capabilities/flatin-pt-capability-edges.yml
- group: commercial
  href: https://artifacts.apis.io/flatin-pt/plans/flatin-pt-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/flatin-pt-plans-pricing.yml
- group: company
  title: ''
  type: Blog
  url: https://flatin.pt/en/articles/
- group: other
  href: https://artifacts.apis.io/flatin-pt/overlays/flatin-pt-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/flatin-pt-openapi-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/flatin-pt/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: company
  title: ''
  type: Website
  url: https://flatin.pt/en/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://flatin.pt/en/tools/api-and-data/
- group: docs
  title: ''
  type: Documentation
  url: https://flatin.pt/en/tools/api-and-data/
- group: start
  title: ''
  type: GettingStarted
  url: https://flatin.pt/en/tools/api-and-data/#rest
- group: docs
  title: ''
  type: APIReference
  url: https://flatin.pt/api/openapi.json
- group: commercial
  title: ''
  type: Pricing
  url: https://flatin.pt/api/plans.json
- group: operate
  href: https://artifacts.apis.io/flatin-pt/rate-limits/flatin-pt-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/flatin-pt-rate-limits.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://flatin.pt/status/
- group: operate
  href: https://artifacts.apis.io/flatin-pt/changelog/flatin-pt-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/flatin-pt-changelog.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://flatin.pt/en/legal/termos-utilizacao/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://flatin.pt/en/legal/privacidade/
- group: auth
  href: https://artifacts.apis.io/flatin-pt/security/flatin-pt-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/flatin-pt-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/flatin-pt/well-known/flatin-pt-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/flatin-pt-security.txt
- group: auth
  href: https://artifacts.apis.io/flatin-pt/security/flatin-pt-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/flatin-pt-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/flatin-pt/security/flatin-pt-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/flatin-pt-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/flatin-pt/well-known/flatin-pt-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/flatin-pt-well-known.yml
- group: other
  href: https://artifacts.apis.io/flatin-pt/well-known/flatin-pt-api-catalog.json
  title: ''
  type: APICatalog
  url: well-known/flatin-pt-api-catalog.json
- group: design
  href: https://artifacts.apis.io/flatin-pt/rules/flatin-pt-spectral.yaml
  title: ''
  type: SpectralRules
  url: rules/flatin-pt-spectral.yaml
- group: agent
  href: https://artifacts.apis.io/flatin-pt/llms/flatin-pt-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/flatin-pt-llms.txt
- group: agent
  href: https://artifacts.apis.io/flatin-pt/mcp/flatin-pt-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/flatin-pt-mcp.yml
- group: build
  href: https://artifacts.apis.io/flatin-pt/packages/flatin-pt-packages.yml
  title: ''
  type: SDKs
  url: packages/flatin-pt-packages.yml
- group: build
  href: https://artifacts.apis.io/flatin-pt/packages/flatin-pt-packages.yml
  title: ''
  type: Packages
  url: packages/flatin-pt-packages.yml
- group: commercial
  title: ''
  type: License
  url: https://creativecommons.org/licenses/by/4.0/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/flatinpt
- group: build
  title: ''
  type: GitHubRepository
  url: https://github.com/flatinpt/mcp
- group: operate
  title: ''
  type: Support
  url: mailto:info@flatin.pt
- group: commercial
  href: https://artifacts.apis.io/flatin-pt/terms/flatin-pt-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/flatin-pt-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/flatin-pt/privacy/flatin-pt-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/flatin-pt-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/flatin-pt/eligibility/flatin-pt-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/flatin-pt-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/flatin-pt/data-license/flatin-pt-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/flatin-pt-data-license.yml
created: '2026-09-16'
description: Portuguese property-tax APIs providing keyless access to IMI rates for all 308 municipalities and IMT/stamp duty purchase-cost calculations, sourced from official Autoridade Tributária tables. flatin.pt serves the same numbers as a REST API with an OpenAPI schema, a remote MCP server exposing four agent tools, an llms.txt for agent discovery, and a CC BY 4.0 open CSV dataset — no key and no sign-up.
finops:
- has_sources: true
  method: derived
  name: flatin.pt Finops
  primary_unit: '1'
  service_category: ''
  slug: flatin-pt-finops
  template: false
image: https://flatin.pt/assets/brand/raster/icon-256.png
layout: provider
mcp_servers:
- description: Remote Model Context Protocol server for Portuguese property taxes — IMT/stamp duty on a purchase and IMI rates for all 308 municipalities. Keyless, stateless Streamable HTTP.
  name: flatin.pt Property Taxes MCP
  slug: flatin-pt-property-taxes-mcp
modified: '2026-10-06'
name: flatin.pt
nav: Providers
network: true
overview: 'flatin.pt publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 3 APIs: Public API, Actions API, and Places API. Tagged areas include Real Estate, Property Tax, Tax, IMI, and IMT.


  The flatin.pt catalog on APIs.io includes 1 Spectral governance ruleset.


  flatin.pt''s developer surface includes engineering blog, documentation, getting-started guide, API reference, pricing, changelog, support, and 28 more developer resources.'
plans:
- name: flatin.pt Plans Pricing
  plan_count: 1
  slug: flatin-pt-plans-pricing
random_paper: 31
rate_limits:
- limit_count: 2
  name: flatin.pt Rate Limits
  slug: flatin-pt-rate-limits
rules:
- authorship: unmarked
  effective_rule_count: 50
  extends:
  - spectral:oas
  name: flatin.pt — spectral rules
  rule_count: 9
  severity_counts:
    error: 3
    hint: 0
    info: 2
    warn: 4
  slug: flatin-pt-spectral
score:
  band: strong
  composite: 59.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.81
      facet: regulatory
      mean: 13.3
      score: 32.0
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 57.69
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 59.79
  coverage:
    artifact_dirs: 33
    catalog_earned: 60.5
    catalog_earned_first_party: 16.0
    catalog_gap: 54.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 18.2
    contract_quality: 56.2
    developer_ergonomics: 64.5
    discoverability: 81.7
    operational_transparency: 61.9
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - portugal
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
  previous_composite: 59.8
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 33.3
      total: 3
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Government & Public Sector
    regime_id: government
    score: 32.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/flatin-pt/flatin-pt-2026-10-11T104521.png
security:
- kind: authentication
  name: flatin.pt Authentication
  slug: flatin-pt-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: flatin.pt Domain Security
  slug: flatin-pt-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: flatin.pt Vulnerability Disclosure
  slug: flatin-pt-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 2
skills:
- name: calculate-portugal-purchase-cost
  slug: flatin-pt-calculate-purchase-cost
  url: https://artifacts.apis.io/flatin-pt/skills/flatin-pt-calculate-purchase-cost.md
- name: lookup-imi-rate
  slug: flatin-pt-lookup-imi-rate
  url: https://artifacts.apis.io/flatin-pt/skills/flatin-pt-lookup-imi-rate.md
slug: flatin-pt
tags:
- Real Estate
- Property Tax
- Tax
- IMI
- IMT
- Stamp Duty
- Portugal
- Open Data
- Government Data
- Fiscal Data
- MCP
- AI Agents
website: https://flatin.pt/en/
---
