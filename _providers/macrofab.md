---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - scopes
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
    auth_clarity: served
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
    mcp_server: false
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
  score: 6.3
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 3
common:
- group: auth
  href: https://artifacts.apis.io/macrofab/security/macrofab-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/macrofab-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.macrofab.com/
- group: docs
  title: ''
  type: Documentation
  url: https://support.macrofab.com
- group: operate
  title: ''
  type: Support
  url: https://support.macrofab.com
- group: company
  title: ''
  type: Blog
  url: https://www.macrofab.com/blog
- group: start
  title: ''
  type: SignUp
  url: https://factory.macrofab.com/login
- group: start
  title: ''
  type: Login
  url: https://factory.macrofab.com/login
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.macrofab.com/legal/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.macrofab.com/legal/msa
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/MacroFab
- group: agent
  href: https://artifacts.apis.io/macrofab/llms/macrofab-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/macrofab-llms.txt
- group: agent
  href: https://artifacts.apis.io/macrofab/well-known/macrofab-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/macrofab-well-known.yml
- group: auth
  href: https://artifacts.apis.io/macrofab/authentication/macrofab-authentication.yml
  title: ''
  type: Authentication
  url: authentication/macrofab-authentication.yml
- group: other
  href: https://artifacts.apis.io/macrofab/well-known/macrofab-openid-configuration.json
  title: ''
  type: OpenIDConnect
  url: well-known/macrofab-openid-configuration.json
- group: auth
  href: https://artifacts.apis.io/macrofab/scopes/macrofab-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/macrofab-scopes.yml
- group: design
  href: https://artifacts.apis.io/macrofab/conformance/macrofab-conformance.yml
  title: ''
  type: Conformance
  url: conformance/macrofab-conformance.yml
- group: commercial
  href: https://artifacts.apis.io/macrofab/terms/macrofab-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/macrofab-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/macrofab/privacy/macrofab-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/macrofab-privacy-policy.yml
created: '2026-07-17'
description: 'MacroFab is a US-based electronics manufacturing services (EMS) company operating a digital manufacturing platform for PCB assembly, from prototype to production. Its platform is powered by FabIQ, a manufacturing AI that automates instant quoting, component sourcing, and supply-chain intelligence: engineers upload design files (Gerbers, ODB++, native EDA formats) and receive itemized quotes with live BOM pricing against distributor inventory, component alternate suggestions, tariff impact analysis, consigned inventory management, and real-time order tracking. Founded in 2013 and headquartered in Houston, TX, MacroFab runs ITAR-registered, ISO 9001:2015 certified, DPAS-rated US manufacturing lines serving industrial, defense, autonomous systems, and test-and-measurement customers. The customer platform (factory.macrofab.com) is authenticated via OpenID Connect / OAuth2; MacroFab does not publish an open API specification.'
image: https://www.macrofab.com/
layout: provider
modified: '2026-07-20'
name: MacroFab
nav: Providers
network: true
overview: 'MacroFab is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Hardware, Electronics Manufacturing, PCB Assembly, and Contract Manufacturing.


  MacroFab''s developer surface includes documentation, support, engineering blog, signup flow, authentication, and 13 more developer resources.'
random_paper: 27
scopes:
- name: MacroFab Scopes
  scope_count: 2
  slug: macrofab-scopes
  summary_line: 2 scopes · authorizationCode
score:
  band: emerging
  composite: 22.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.1
      facet: regulatory
      mean: 15.1
      score: 29.1
      weight: 0.15
    base: 20.11
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 22.21
  coverage:
    artifact_dirs: 12
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 30.9
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 27.9
    discoverability: 55.4
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 22.2
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 29.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/macrofab/macrofab-2026-07-25T225819.png
security:
- kind: authentication
  name: MacroFab Authentication
  slug: macrofab-authentication
  summary_line: oauth2/openIdConnect · 2 schemes
- kind: domain-security
  name: MacroFab Domain Security
  slug: macrofab-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: macrofab
tags:
- Company
- Hardware
- Electronics Manufacturing
- PCB Assembly
- Contract Manufacturing
- Supply Chain
- Manufacturing AI
- ITAR
website: https://www.macrofab.com/
---
