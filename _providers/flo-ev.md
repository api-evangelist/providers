---
access_model:
  confidence: high
  label: No public developer program - partner/commercial integration only
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - website
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: documented
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: platform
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
  score: 19.4
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: The only live, anonymously callable machine-readable surface in FLO's estate. FLO's hardware and accessories store runs on Shopify, and that platform serves a Model Context Protocol server at https://
  name: FLO Store (Shopify Storefront MCP)
  slug: flo-store-shopify-storefront-mcp
artifact_total: 8
common:
- group: auth
  href: https://artifacts.apis.io/flo-ev/security/flo-ev-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/flo-ev-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/flo-ev/mcp/flo-ev-mcp.yml
  title: FLO Store MCP server
  type: MCPServer
  url: mcp/flo-ev-mcp.yml
- group: agent
  href: https://artifacts.apis.io/flo-ev/skills/_index.yml
  title: Agent skills
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/flo-ev/well-known/flo-ev-well-known.yml
  title: Well-known discovery index
  type: WellKnown
  url: well-known/flo-ev-well-known.yml
- group: auth
  href: https://artifacts.apis.io/flo-ev/authentication/flo-ev-authentication.yml
  title: ''
  type: Authentication
  url: authentication/flo-ev-authentication.yml
- group: auth
  href: https://artifacts.apis.io/flo-ev/scopes/flo-ev-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/flo-ev-scopes.yml
- group: design
  href: https://artifacts.apis.io/flo-ev/errors/flo-ev-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/flo-ev-problem-types.yml
- group: design
  href: https://artifacts.apis.io/flo-ev/conformance/flo-ev-conformance.yml
  title: ''
  type: Conformance
  url: conformance/flo-ev-conformance.yml
- group: auth
  title: FLO Trust Center
  type: Compliance
  url: https://trust.flo.com/
- group: auth
  href: https://artifacts.apis.io/flo-ev/security/flo-ev-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/flo-ev-trust-center.yml
- group: design
  href: https://artifacts.apis.io/flo-ev/lifecycle/flo-ev-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/flo-ev-lifecycle.yml
- group: agent
  href: https://artifacts.apis.io/flo-ev/llms/flo-ev-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/flo-ev-llms.txt
- group: operate
  title: FLO Help Desk
  type: HelpCenter
  url: https://helpdesk.flo.com/support/home
- group: other
  title: FLO Store
  type: Store
  url: https://store.flo.com/
- group: company
  title: ''
  type: Website
  url: https://www.flo.com/
- group: company
  title: ''
  type: Blog
  url: https://www.flo.com/ev-charging-insights/
- group: company
  title: ''
  type: BlogRSS
  url: https://www.flo.com/feed/
- group: company
  title: ''
  type: PressRoom
  url: https://www.flo.com/news-press/
- group: other
  title: ''
  type: MediaRoom
  url: https://www.flo.com/media-room/
- group: operate
  title: ''
  type: Support
  url: https://www.flo.com/support/
- group: docs
  title: Product Documentation
  type: Documentation
  url: https://www.flo.com/business/product-documentation/
- group: start
  title: FLO Account
  type: Login
  url: https://account.flo.com/
- group: company
  title: Partner Networks
  type: Partners
  url: https://www.flo.com/company/partner-networks/
- group: docs
  title: EV Charging Roaming
  type: Documentation
  url: https://www.flo.com/insights/ev-charging-roaming/
- group: docs
  title: FLO for Utilities
  type: Documentation
  url: https://www.flo.com/business/utilities/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.flo.com/privacy-policy/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.flo.com/terms-conditions/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/floevcharging/
- group: company
  title: ''
  type: Twitter
  url: https://twitter.com/FLOevcharging
- group: other
  title: ''
  type: Patents
  url: https://www.flo.com/patents/
- group: design
  title: ''
  type: SpectralRules
  url: https://github.com/floevcharging/lint-configurations/blob/295a04f23c35acde97ad94433c898329d0f8fc67/spectral/spectral-public.yml
- group: commercial
  href: https://artifacts.apis.io/flo-ev/terms/flo-ev-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/flo-ev-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/flo-ev/privacy/flo-ev-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/flo-ev-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/flo-ev/eligibility/flo-ev-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/flo-ev-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/flo-ev/ai-preferences/flo-ev-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/flo-ev-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/flo-ev/data-license/flo-ev-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/flo-ev-data-license.yml
created: '2026-07-27'
description: 'FLO is a Quebec City headquartered electric vehicle charging company, founded in 2009 as AddEnergie (addenergie.com now redirects to flo.com), that designs and manufactures its own Level 2 and DC fast charging hardware and operates one of the largest public charging networks in North America. FLO sits on the demand side of the electricity value chain rather than inside the regulated utility layer: it is a charge point operator and e-mobility service provider, not a distributor, transmitter or retailer, so Canada''s energy-data obligations do not reach it. Ontario''s Green Button regulation binds Ontario electricity and natural gas utilities, and Australia''s Consumer Data Right for energy is a different jurisdiction entirely; neither applies to FLO, and FLO publishes no consumer energy data API of any kind. Its API posture is closed and partner-mediated. flo.com has no developer subdomain and no published API reference: developer.flo.com, developers.flo.com, api.flo.com, docs.flo.com
  and data.flo.com all fail to resolve, and /developers, /api, /openapi.json, /swagger.json and /api-docs all return 404. FLO does name real interoperability standards on its own pages - OCPP 1.6J on the station-to-network side, OCPI for roaming with partner networks, and OpenADR 2.0 alongside "FLO''s flexible API" for utility demand response and smart grid integration - but each of those is reached through a commercial agreement rather than a signup form. Customer charging and session data is reachable only by the account holder through the account.flo.com login, and FLO publishes no open market, grid or station-location data feed under its own name. A second enrichment round in July 2026 did find live machine-readable surfaces on flo.com hosts, but all of them are platform-provided rather than FLO-authored: a Shopify storefront MCP server with five tools at store.flo.com/api/mcp plus public products.json and collections.json feeds, RFC 8414/9728 and OIDC discovery documents on store.flo.com,
  Salesforce Experience Cloud OIDC discovery on network.flo.com, and a Vanta trust center at trust.flo.com carrying FLO''s SOC 2 Type 2. FLO also runs real but entirely private API infrastructure - auth.flo.com is an AWS API Gateway that answers every path with 403 Missing Authentication Token, alongside csnms.flo.com and an EMS host - so the charging network itself remains closed.'
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/flo-ev.png
layout: provider
mcp_servers:
- description: Remote MCP server at store.flo.com over HTTP; 5 tools listed.
  name: FLO Store MCP server
  slug: flo-store
modified: '2026-07-27'
name: FLO
nav: Providers
network: true
overview: 'FLO is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Energy, Canada, EV Charging, Electricity, and Grid.


  The FLO catalog on APIs.io includes 1 Spectral governance ruleset.


  FLO''s developer surface includes authentication, engineering blog, support, documentation, and 32 more developer resources.'
random_paper: 25
rules:
- authorship: provider
  effective_rule_count: 68
  extends:
  - spectral:oas
  - spectral:asyncapi
  - https://raw.githubusercontent.com/floevcharging/lint-configurations/main/spectral/standard-ruleset.yml
  name: FLO — lint configurations rules
  rule_count: 0
  severity_counts:
    error: 15
    hint: 0
    info: 0
    warn: 0
  slug: flo-ev-lint-configurations-spectral-rules
scopes:
- name: FLO Scopes
  scope_count: 38
  slug: flo-ev-scopes
  summary_line: 38 scopes · authorizationCode
score:
  band: thin
  composite: 29.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.85
      facet: regulatory
      mean: 13.2
      score: 25.5
      weight: 0.15
    base: 27.22
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 29.06
  coverage:
    artifact_dirs: 21
    catalog_earned: 42.0
    catalog_earned_first_party: 5.0
    catalog_gap: 73.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 48.9
    contract_governance: 33.3
    contract_quality: 0.0
    developer_ergonomics: 29.7
    discoverability: 75.0
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - canada
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 29.1
  provenance:
    conformance: first-party
    mcp: platform-generated
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 25.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/flo-ev/flo-ev-2026-08-07T165350.png
security:
- kind: authentication
  name: FLO Authentication
  slug: flo-ev-authentication
  summary_line: openIdConnect/oauth2 · 2 schemes
- kind: domain-security
  name: FLO Domain Security
  slug: flo-ev-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: FLO Trust Center
  slug: flo-ev-trust-center
  summary_line: SOC 2 Type 2, SOC 2 Type 1, PCI DSS
skill_count: 1
skills:
- name: Shop the FLO store with MCP
  slug: flo-ev-shop-flo-store
  url: https://artifacts.apis.io/flo-ev/skills/flo-ev-shop-flo-store.md
slug: flo-ev
tags:
- Energy
- Canada
- EV Charging
- Electricity
- Grid
- Demand Response
- Interoperability
- OCPP
- OCPI
- OpenADR
- Charge Point Operator
- Quebec
website: https://www.flo.com/
---
