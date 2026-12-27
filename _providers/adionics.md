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
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: derived
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: platform
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: documented
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 25.2
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: 'The public WordPress REST API (wp-json) of the Adionics website at www.adionics.com: the route index of the site''s content management system, catalogued as one site surface rather than as separate API'
  name: Adionics Website (WordPress REST)
  slug: adionics-com-website-wordpress-rest
- description: A live Model Context Protocol endpoint registered on the adionics.com WordPress install by the WordPress MCP Adapter, at https://www.adionics.com/wp-json/mcp/mcp-adapter-default-server. The route is s
  name: Adionics MCP Server
  slug: adionics-mcp-server
artifact_total: 9
common:
- group: auth
  href: https://artifacts.apis.io/adionics/security/adionics-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/adionics-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.adionics.com/
- group: company
  title: ''
  type: About
  url: https://www.adionics.com/in-few-words/
- group: company
  title: ''
  type: Blog
  url: https://www.adionics.com/news/
- group: company
  title: ''
  type: BlogRSS
  url: https://www.adionics.com/feed/
- group: operate
  title: ''
  type: Contact
  url: https://www.adionics.com/contact/
- group: company
  title: ''
  type: Careers
  url: https://www.adionics.com/in-few-words/careers/
- group: other
  title: ''
  type: Products
  url: https://www.adionics.com/our-offer/
- group: other
  title: ''
  type: Technology
  url: https://www.adionics.com/our-technology/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.adionics.com/credits-terms-conditions/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.adionics.com/politique-de-confidentialite/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/adionics/
- group: company
  title: ''
  type: Twitter
  url: https://twitter.com/Adionics
- group: auth
  href: https://artifacts.apis.io/adionics/authentication/adionics-authentication.yml
  title: ''
  type: Authentication
  url: authentication/adionics-authentication.yml
- group: design
  href: https://artifacts.apis.io/adionics/errors/adionics-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/adionics-problem-types.yml
- group: design
  href: https://artifacts.apis.io/adionics/conventions/adionics-conventions.yml
  title: ''
  type: Conventions
  url: conventions/adionics-conventions.yml
- group: design
  href: https://artifacts.apis.io/adionics/data-model/adionics-data-model.yml
  title: ''
  type: DataModel
  url: data-model/adionics-data-model.yml
- group: design
  href: https://artifacts.apis.io/adionics/conformance/adionics-conformance.yml
  title: ''
  type: Conformance
  url: conformance/adionics-conformance.yml
- group: design
  href: https://artifacts.apis.io/adionics/lifecycle/adionics-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/adionics-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/adionics/rate-limits/adionics-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/adionics-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/adionics/plans/adionics-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/adionics-plans-pricing.yml
- group: build
  href: https://artifacts.apis.io/adionics/packages/adionics-packages.yml
  title: ''
  type: Packages
  url: packages/adionics-packages.yml
- group: agent
  href: https://artifacts.apis.io/adionics/llms/adionics-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/adionics-llms.txt
- group: agent
  href: https://artifacts.apis.io/adionics/mcp/adionics-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/adionics-mcp.yml
- group: build
  href: https://artifacts.apis.io/adionics/mcp/adionics-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/adionics-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/adionics/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: build
  href: https://artifacts.apis.io/adionics/examples/adionics-examples.yml
  title: ''
  type: Examples
  url: examples/adionics-examples.yml
- group: commercial
  href: https://artifacts.apis.io/adionics/terms/adionics-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/adionics-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/adionics/privacy/adionics-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/adionics-privacy-policy.yml
- group: commercial
  href: https://artifacts.apis.io/adionics/data-license/adionics-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/adionics-data-license.yml
created: '2026-09-07'
description: Adionics is a French cleantech company founded in 2012 in Paris by Guillaume de Souza, out of research into liquid-liquid salt extraction started in 2007. It develops and licenses a patented Direct Lithium Extraction (DLE) process built on Flionex, a proprietary, thermally regenerated and highly selective liquid salt absorbent that captures lithium salts from brine at ambient temperature and releases them at higher temperature in a closed loop, with no traditional reagents and more than 90% less water than evaporation ponds. The company sells a staged engagement to mining operators — a proprietary modeling study, a lab-scale bench test, an on-site pilot plant, and basic engineering plus commissioning support for a commercial plant — targeting lithium-rich salars, geothermal brines, oil-and-gas produced water, industrial effluents and battery recycling streams. It has run 1,500 hours of continuous lithium extraction in the Salar de Atacama, opened a pilot test centre in Salta
  Province, Argentina, and raised roughly $40M across four rounds. Adionics is a process-technology and engineering company, not a software vendor, and publishes no developer portal, no product API, no SDKs and no OpenAPI. The only machine-readable interface it exposes is the WordPress REST content API behind www.adionics.com, which is anonymously readable, read-only for the public, and captured here for discovery.
image: https://www.adionics.com/wp-content/uploads/2022/05/clean-lithium-adionics-1024x393.jpg
layout: provider
mcp_servers:
- description: Remote MCP server at www.adionics.com over HTTP requiring an API key.
  name: Adionics MCP Server
  slug: mcp-adapter-default-server
modified: '2026-09-07'
name: Adionics
nav: Providers
network: true
overview: 'Adionics is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Cleantech, Lithium, Direct Lithium Extraction, and Mining.


  Adionics'' developer surface includes engineering blog, authentication, code examples, and 27 more developer resources.'
plans:
- name: Adionics Plans Pricing
  plan_count: 0
  slug: adionics-plans-pricing
random_paper: 2
rate_limits:
- limit_count: 0
  name: Adionics Rate Limits
  slug: adionics-rate-limits
score:
  band: emerging
  composite: 19.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.87
      facet: regulatory
      mean: 15.1
      score: 20.9
      weight: 0.15
    base: 19.03
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 19.9
  coverage:
    artifact_dirs: 24
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 4.5
    contract_quality: 7.8
    developer_ergonomics: 25.0
    discoverability: 60.0
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - france
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  previous_composite: 19.9
  provenance:
    conformance: derived
    mcp: site-plugin
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 20.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/adionics/adionics-2026-10-11T092806.png
security:
- kind: authentication
  name: Adionics Authentication
  slug: adionics-authentication
  summary_line: none/http · 1 scheme
- kind: domain-security
  name: Adionics Domain Security
  slug: adionics-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC
skill_count: 2
skills:
- name: Harvest the Adionics site content and media
  slug: adionics-harvest-site-content
  url: https://artifacts.apis.io/adionics/skills/adionics-harvest-site-content.md
- name: Read the Adionics newsroom
  slug: adionics-read-newsroom
  url: https://artifacts.apis.io/adionics/skills/adionics-read-newsroom.md
slug: adionics
tags:
- Company
- Cleantech
- Lithium
- Direct Lithium Extraction
- Mining
- Battery Materials
- Water Treatment
- Desalination
- Geothermal
- Industrial Process Technology
- Sustainability
website: https://www.adionics.com/
---
