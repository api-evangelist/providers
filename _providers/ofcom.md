---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Self-serve signup
  onboarding: self-serve
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - rate-limits
  - security
  - sandbox
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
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
    dry_run_mode: na
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: false
    idempotency: na
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 29.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Ofcom Agentic Access
  operation_count: 2
  slug: ofcom-agentic-access
  summary_line: 2 operations
api_count: 2
apis:
- baseURL: https://api-proxy.ofcom.org.uk/broadband
  baseurl_source: declared
  description: The Coverage API from Ofcom — 1 operation(s) for coverage.
  name: Ofcom Coverage API
  slug: ofcom-coverage-api
arazzos:
- description: Build a complete connectivity picture for one UK postcode by calling both Ofcom Connected Nations APIs — fixed broadband availability and mobile coverage across all four UK operators — and joining the
  name: Ofcom postcode connectivity profile
  slug: ofcom-postcode-connectivity-profile
artifact_total: 13
collections:
- collection_type: open
  name: Ofcom Connected Nations Broadband API
  slug: open-ofcom-connected-nations-broadband-api
- collection_type: open
  name: Ofcom Connected Nations Mobile API
  slug: open-ofcom-connected-nations-mobile-api
common:
- group: other
  href: https://artifacts.apis.io/ofcom/capabilities/ofcom-capability-edges.yml
  title: Ofcom Business Capability Map
  type: CapabilityMap
  url: capabilities/ofcom-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/ofcom/overlays/ofcom-connected-nations-broadband-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/ofcom-connected-nations-broadband-api-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/ofcom/skills/ofcom-check-broadband-coverage.md
  title: ''
  type: AgentSkill
  url: skills/ofcom-check-broadband-coverage.md
- group: other
  href: https://artifacts.apis.io/ofcom/overlays/ofcom-connected-nations-mobile-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/ofcom-connected-nations-mobile-api-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/ofcom/skills/ofcom-check-mobile-coverage.md
  title: ''
  type: AgentSkill
  url: skills/ofcom-check-mobile-coverage.md
- group: agent
  href: https://artifacts.apis.io/ofcom/mcp/ofcom-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/ofcom-mcp.yml
- group: agent
  href: https://artifacts.apis.io/ofcom/agentic-access/ofcom-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/ofcom-agentic-access.yml
- group: build
  href: https://artifacts.apis.io/ofcom/mcp/ofcom-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/ofcom-tool-crosswalk.yml
- group: build
  href: https://artifacts.apis.io/ofcom/packages/ofcom-packages.yml
  title: ''
  type: Packages
  url: packages/ofcom-packages.yml
- group: agent
  href: https://artifacts.apis.io/ofcom/llms/ofcom-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/ofcom-llms.txt
- group: design
  href: https://artifacts.apis.io/ofcom/conformance/ofcom-conformance.yml
  title: ''
  type: Conformance
  url: conformance/ofcom-conformance.yml
- group: design
  href: https://artifacts.apis.io/ofcom/errors/ofcom-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/ofcom-problem-types.yml
- group: design
  href: https://artifacts.apis.io/ofcom/lifecycle/ofcom-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/ofcom-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/ofcom/conventions/ofcom-conventions.yml
  title: ''
  type: Conventions
  url: conventions/ofcom-conventions.yml
- group: design
  href: https://artifacts.apis.io/ofcom/data-model/ofcom-data-model.yml
  title: ''
  type: DataModel
  url: data-model/ofcom-data-model.yml
- group: operate
  href: https://artifacts.apis.io/ofcom/rate-limits/ofcom-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/ofcom-rate-limits.yml
- group: start
  href: https://artifacts.apis.io/ofcom/sandbox/ofcom-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/ofcom-sandbox.yml
- group: agent
  href: https://artifacts.apis.io/ofcom/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/ofcom/arazzo/ofcom-postcode-connectivity-profile.yml
  title: Ofcom postcode connectivity profile
  type: Arazzo
  url: arazzo/ofcom-postcode-connectivity-profile.yml
- group: auth
  href: https://artifacts.apis.io/ofcom/security/ofcom-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ofcom-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/ofcom/authentication/ofcom-authentication.yml
  title: ''
  type: Authentication
  url: authentication/ofcom-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://www.ofcom.org.uk/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://api.ofcom.org.uk/
- group: docs
  title: ''
  type: Documentation
  url: https://api.ofcom.org.uk/apis
- group: start
  title: ''
  type: SignUp
  url: https://api.ofcom.org.uk/signup
- group: other
  title: ''
  type: SignIn
  url: https://api.ofcom.org.uk/signin
- group: docs
  title: ''
  type: APIReference
  url: https://api.ofcom.org.uk/api-details
- group: start
  title: ''
  type: Console
  url: https://api.ofcom.org.uk/api-details
- group: commercial
  title: ''
  type: Plans
  url: https://api.ofcom.org.uk/products
- group: commercial
  href: https://artifacts.apis.io/ofcom/plans/ofcom-plans.yml
  title: ''
  type: Plans
  url: plans/ofcom-plans.yml
- group: operate
  title: ''
  type: Support
  url: mailto:cnapisupport@ofcom.org.uk
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.ofcom.org.uk/siteassets/ofcom/phones-telecoms-and-internet/advice-for-consumers-/broadband-and-mobile-coverage-checker/ofcom-api-terms-of-use-2025.pdf?v=399736
- group: other
  title: ''
  type: MobileAndBroadbandChecker
  url: https://checker.ofcom.org.uk/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/ofcom
created: '2026-07-25'
description: Ofcom is the Office of Communications, the United Kingdom's independent regulator and competition authority for telecommunications, spectrum, broadcasting, post, and online safety. It licenses UK spectrum, administers the national numbering plan, publishes the Connected Nations reports on fixed and mobile coverage, and supervises the operators (EE, VMO2, Vodafone, Three) rather than selling connectivity itself. Its position in the telecom value chain is therefore upstream of the market it measures — it is a data producer and rule-setter, not a network or a CPaaS aggregator. Its API posture is unusually good for a regulator and unusually narrow in scope. Ofcom runs a real, Ofcom-branded Azure API Management developer portal at api.ofcom.org.uk with open sign-up, an interactive console, published rate-limit tiers, and anonymously downloadable OpenAPI 3.0.1 documents for two APIs — the Connected Nations Broadband API and the Connected Nations Mobile API — both served from the live
  gateway at api-proxy.ofcom.org.uk and authenticated with an Azure APIM subscription key. Everything else Ofcom publishes (spectrum licence registers, numbering data, market research) is documents and datasets, not APIs, and the community has repeatedly built third-party APIs on top of those files. Ofcom appears once in the CAMARA project participant register but exposes no CAMARA network APIs and is not a GSMA Open Gateway participant — Open Gateway is an operator commitment programme and Ofcom is the regulator, not an operator.
finops:
- has_sources: true
  method: derived
  name: Ofcom Finops
  primary_unit: ''
  service_category: ''
  slug: ofcom-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/apis-json-logo.jpg
layout: provider
modified: '2026-07-25'
name: Ofcom
nav: Providers
network: true
overview: 'Ofcom publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 1 API: Coverage API. Tagged areas include Telecommunications, United Kingdom, Regulator, Broadband, and Mobile Network Coverage.


  The Ofcom catalog on APIs.io includes 1 Spectral governance ruleset.


  Ofcom''s developer surface includes sandbox, authentication, documentation, signup flow, API reference, developer console, support, and 27 more developer resources.'
plans:
- name: Ofcom Plans
  plan_count: 4
  slug: ofcom-plans
random_paper: 12
rate_limits:
- limit_count: 8
  name: Ofcom Rate Limits
  slug: ofcom-rate-limits
rules:
- authorship: generated
  effective_rule_count: 91
  extends:
  - spectral:oas
  name: Ofcom API Rules
  rule_count: 50
  severity_counts:
    error: 48
    hint: 0
    info: 1
    warn: 1
  slug: ofcom-rules
score:
  band: developing
  composite: 43.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.99
      facet: regulatory
      mean: 20.4
      score: 13.8
      weight: 0.15
    base: 44.75
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 43.76
  coverage:
    artifact_dirs: 31
    catalog_earned: 65.5
    catalog_earned_first_party: 24.0
    catalog_gap: 49.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 44.7
    contract_governance: 18.2
    contract_quality: 52.7
    developer_ergonomics: 50.6
    discoverability: 66.1
    operational_transparency: 28.6
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-kingdom
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - united-kingdom-ireland
  previous_composite: 43.8
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 1
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Telecommunications
    regime_id: telecommunications
    score: 13.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/ofcom/ofcom-2026-08-07T190010.png
security:
- kind: authentication
  name: Ofcom Authentication
  slug: ofcom-authentication
  summary_line: apiKey · 2 schemes
- kind: domain-security
  name: Ofcom Domain Security
  slug: ofcom-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 2
skills:
- name: Check UK fixed broadband coverage for a postcode
  slug: ofcom-check-broadband-coverage
  url: https://artifacts.apis.io/ofcom/skills/ofcom-check-broadband-coverage.md
- name: Check UK mobile network coverage for a postcode
  slug: ofcom-check-mobile-coverage
  url: https://artifacts.apis.io/ofcom/skills/ofcom-check-mobile-coverage.md
slug: ofcom
tags:
- Telecommunications
- United Kingdom
- Regulator
- Broadband
- Mobile Network Coverage
- Spectrum
- Open Data
- Connected Nations
website: https://www.ofcom.org.uk/
---
