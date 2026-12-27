---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Paid · Open access
  onboarding: open
  pricing: paid
  public: true
  source:
  - finops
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
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: documented
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: documented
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
  score: 11.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: APA Agentic Access
  operation_count: 28
  slug: apa-agentic-access
  summary_line: 28 operations
api_count: 2
apis:
- description: 'The public WordPress REST API (wp-json) of the APA Corporation website at apacorp.com: the route index of the site''s content management system, catalogued as one site surface rather than as separate A'
  name: APA Corporation Website (WordPress REST)
  slug: apacorp-com-website-wordpress-rest
artifact_total: 20
common:
- group: commercial
  href: https://artifacts.apis.io/apa/finops/apa-finops.yml
  title: ''
  type: FinOps
  url: finops/apa-finops.yml
- group: auth
  href: https://artifacts.apis.io/apa/security/apa-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/apa-domain-security.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/apa-corporation
- group: company
  title: ''
  type: Website
  url: https://apacorp.com
- group: operate
  title: ''
  type: Support
  url: https://apacorp.com/newsroom/contact-media-relations/
- group: company
  title: ''
  type: Blog
  url: https://apacorp.com/feed/
- group: auth
  href: https://artifacts.apis.io/apa/authentication/apa-authentication.yml
  title: ''
  type: Authentication
  url: authentication/apa-authentication.yml
- group: design
  href: https://artifacts.apis.io/apa/conventions/apa-conventions.yml
  title: ''
  type: Conventions
  url: conventions/apa-conventions.yml
- group: design
  href: https://artifacts.apis.io/apa/errors/apa-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/apa-problem-types.yml
- group: design
  href: https://artifacts.apis.io/apa/conformance/apa-conformance.yml
  title: ''
  type: Conformance
  url: conformance/apa-conformance.yml
- group: design
  href: https://artifacts.apis.io/apa/lifecycle/apa-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/apa-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/apa/data-model/apa-data-model.yml
  title: ''
  type: DataModel
  url: data-model/apa-data-model.yml
- group: operate
  href: https://artifacts.apis.io/apa/rate-limits/apa-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/apa-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/apa/plans/apa-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/apa-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/apa/llms/apa-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/apa-llms.txt
- group: agent
  href: https://artifacts.apis.io/apa/mcp/apa-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/apa-mcp.yml
- group: agent
  href: https://artifacts.apis.io/apa/agentic-access/apa-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/apa-agentic-access.yml
- group: agent
  href: https://artifacts.apis.io/apa/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: build
  href: https://artifacts.apis.io/apa/examples/apa-examples.yml
  title: ''
  type: Examples
  url: examples/apa-examples.yml
- group: build
  href: https://artifacts.apis.io/apa/packages/apa-packages.yml
  title: ''
  type: Packages
  url: packages/apa-packages.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://apacorp.com/privacy-policy/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://apacorp.com/terms-of-use/
- group: other
  title: ''
  type: Sustainability
  url: https://apacorp.com/sustainability/
- group: company
  title: ''
  type: Careers
  url: https://apacorp.com/careers/
- group: company
  title: ''
  type: InvestorRelations
  url: https://investor.apacorp.com/
- group: build
  href: https://artifacts.apis.io/apa/examples/apa-ticker-quote.json
  title: ''
  type: Examples
  url: examples/apa-ticker-quote.json
- group: commercial
  href: https://artifacts.apis.io/apa/terms/apa-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/apa-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/apa/privacy/apa-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/apa-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/apa/eligibility/apa-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/apa-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/apa/data-license/apa-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/apa-data-license.yml
created: '2026-03-21'
description: APA Corporation is an independent energy company that explores for, develops, and produces natural gas, crude oil, and natural gas liquids, with operations in the United States, Egypt, the United Kingdom, and Suriname. Organized in Delaware and headquartered in Houston, Texas, APA is listed on Nasdaq (APA) and listed on Nasdaq Texas since March 2026.
examples:
- key_count: 6
  name: APA Ticker Quote
  slug: apa-ticker-quote
features:
- description: Exploration and production activities in the Permian Basin and other US basins through the Apache Corporation subsidiary.
  name: United States Operations
- description: Long-standing operations in Egypt's Western Desert through Apache Corporation, one of the largest private natural gas producers in Egypt.
  name: Egypt Operations
- description: North Sea oil and gas operations through Apache Corporation's UK subsidiary.
  name: United Kingdom Operations
- description: Offshore exploration in Suriname Block 58 through the APA Suriname subsidiary, with significant oil discoveries including the GranMorgu project.
  name: Suriname Exploration
- description: Exploration activities on Alaska's North Slope including the Sockeye-2 well oil discovery in partnership with Lagniappe Alaska and Santos.
  name: Alaska Exploration
finops:
- has_sources: false
  method: generated
  name: APA Finops
  primary_unit: request
  service_category: API
  slug: apa-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/apa.png
integrations:
- description: 'APA Corporation is listed on Nasdaq (ticker: APA) and Nasdaq Texas, enabling trading and investor relations integrations.'
  name: Nasdaq
layout: provider
mcp_servers:
- description: APA Corporation ships no MCP server. This is a CANDIDATE manifest derived from the eleven OpenAPI documents in this repository, showing what an MCP server over the public apacorp.com REST surface woul
  name: APA MCP Server
  slug: apa-mcp-yml
modified: '2026-09-14'
name: APA
nav: Providers
network: true
overview: 'APA publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 1 API. Tagged areas include Oil and Gas, Energy, Exploration, Production, and WordPress.


  APA''s developer surface includes support, engineering blog, authentication, code examples, and 26 more developer resources.'
plans:
- name: APA Plans Pricing
  plan_count: 0
  slug: apa-plans-pricing
random_paper: 26
rate_limits:
- limit_count: 0
  name: APA Rate Limits
  slug: apa-rate-limits
score:
  band: emerging
  composite: 22.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.39
      facet: regulatory
      mean: 13.2
      score: 15.8
      weight: 0.15
    base: 22.46
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 22.85
  coverage:
    artifact_dirs: 27
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 29.8
    contract_governance: 18.2
    contract_quality: 7.8
    developer_ergonomics: 29.7
    discoverability: 64.3
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 22.9
  provenance:
    agentic_access: derived
    conformance: first-party
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 15.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/apa/apa-2026-06-20T172039.png
security:
- kind: authentication
  name: APA Authentication
  slug: apa-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: APA Domain Security
  slug: apa-domain-security
  summary_line: TLSv1.3
skill_count: 3
skills:
- name: apa-read-leadership-roster
  slug: apa-read-leadership-roster
  url: https://artifacts.apis.io/apa/skills/apa-read-leadership-roster.md
- name: apa-read-share-price
  slug: apa-read-share-price
  url: https://artifacts.apis.io/apa/skills/apa-read-share-price.md
- name: apa-track-newsroom
  slug: apa-track-newsroom
  url: https://artifacts.apis.io/apa/skills/apa-track-newsroom.md
slug: apa
tags:
- Oil and Gas
- Energy
- Exploration
- Production
- WordPress
- REST
- Newsroom
- Investor Relations
- Energy Production
use_cases:
- description: Access financial results, stock information, SEC filings, and corporate governance information for APA Corporation shareholders.
  name: Investor Relations
- description: Track oil, natural gas, and natural gas liquids production data across APA's operational regions.
  name: Energy Production Data
website: https://apacorp.com
---
