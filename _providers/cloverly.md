---
access_model:
  confidence: medium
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
  - security
  trial: false
  try_now: true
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
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 28.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 9
  human_in_the_loop: 0
  name: Cloverly Agentic Access
  operation_count: 22
  slug: cloverly-agentic-access
  summary_line: 22 operations · 9 acting
api_count: 4
apis:
- baseURL: https://api.cloverly.com
  baseurl_source: declared
  description: Create and retrieve carbon-offset estimates without committing a purchase. Supports shipping (distance + weight), vehicle (distance + fuel efficiency), flights (passenger-miles), electricity (kWh), di
  name: Cloverly Estimates API
  slug: cloverly-estimates-api
- baseURL: https://api.cloverly.com
  baseurl_source: declared
  description: Purchase and retire carbon offsets from Cloverly's curated marketplace. Mirrors the Estimates shape (shipping, vehicle, flight, electricity, carbon, currency) but immediately reserves and retires cred
  name: Cloverly Purchases API
  slug: cloverly-purchases-api
- baseURL: https://api.cloverly.com
  baseurl_source: declared
  description: List the carbon-offset project types and individual offset sources available through Cloverly — including reforestation, biochar, direct air capture, renewable energy, methane abatement, and other reg
  name: Cloverly Offset Types API
  slug: cloverly-offset-types-api
- baseURL: https://api.cloverly.com
  baseurl_source: declared
  description: Retrieve the authenticated account record including the configured currency, default offset type preferences, and the public/private API key context. Useful for confirming which environment (sandbox v
  name: Cloverly Account API
  slug: cloverly-account-api
artifact_total: 26
collections:
- collection_type: open
  name: Cloverly Account API
  slug: open-cloverly-account-api
- collection_type: open
  name: Cloverly Account Estimates API
  slug: open-cloverly-estimates-api
- collection_type: open
  name: Cloverly Account Offset Types API
  slug: open-cloverly-offset-types-api
- collection_type: open
  name: Cloverly Account Purchases API
  slug: open-cloverly-purchases-api
common:
- group: agent
  href: https://artifacts.apis.io/cloverly/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.cloverly.com/#quick-start
- group: design
  href: https://artifacts.apis.io/cloverly/rules/cloverly-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/cloverly-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/cloverly/data-model/cloverly-data-model.yml
  title: ''
  type: DataModel
  url: data-model/cloverly-data-model.yml
- group: design
  href: https://artifacts.apis.io/cloverly/errors/cloverly-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/cloverly-problem-types.yml
- group: design
  href: https://artifacts.apis.io/cloverly/conformance/cloverly-conformance.yml
  title: ''
  type: Conformance
  url: conformance/cloverly-conformance.yml
- group: other
  href: https://artifacts.apis.io/cloverly/hosts/cloverly-hosts.yml
  title: ''
  type: Hosts
  url: hosts/cloverly-hosts.yml
- group: build
  href: https://artifacts.apis.io/cloverly/integrations/cloverly-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/cloverly-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/cloverly/vendors/cloverly-vendors.yml
  title: ''
  type: Vendors
  url: vendors/cloverly-vendors.yml
- group: build
  href: https://artifacts.apis.io/cloverly/packages/cloverly-packages.yml
  title: ''
  type: Packages
  url: packages/cloverly-packages.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://cloverly.com/terms-of-service
- group: operate
  title: ''
  type: Support
  url: https://help.cloverly.com/knowledge
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://cloverly.com/privacy-policy
- group: company
  title: ''
  type: Newsroom
  url: https://cloverly.com/news
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/cloverly/overview
- group: other
  href: https://artifacts.apis.io/cloverly/capabilities/cloverly-capability-edges.yml
  title: Cloverly Business Capability Map
  type: CapabilityMap
  url: capabilities/cloverly-capability-edges.yml
- group: company
  title: ''
  type: Website
  url: https://www.cloverly.com/
- group: agent
  href: https://artifacts.apis.io/cloverly/agentic-access/cloverly-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/cloverly-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/cloverly/security/cloverly-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/cloverly-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/cloverly/authentication/cloverly-authentication.yml
  title: ''
  type: Authentication
  url: authentication/cloverly-authentication.yml
- group: start
  title: ''
  type: Portal
  url: https://cloverly.com
- group: docs
  title: ''
  type: Documentation
  url: https://docs.cloverly.com
- group: start
  title: ''
  type: Signup
  url: https://dashboard.cloverly.com
- group: other
  title: ''
  type: Registration
  url: https://dashboard.cloverly.com/user/new
- group: other
  title: ''
  type: ProductPage
  url: https://cloverly.com/api
- group: other
  title: ''
  type: ProductPage
  url: https://cloverly.com/catalyst
- group: other
  title: ''
  type: Marketplace
  url: https://supply.cloverly.com
- group: company
  title: ''
  type: Blog
  url: https://cloverly.com/blog
- group: other
  title: ''
  type: CaseStudies
  url: https://cloverly.com/case-studies
- group: other
  title: ''
  type: WhitePapers
  url: https://cloverly.com/white-papers
- group: operate
  title: ''
  type: ContactUs
  url: https://cloverly.com/contact
- group: company
  title: ''
  type: Careers
  url: https://cloverly.com/careers
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/cloverly/
- group: company
  title: ''
  type: Twitter
  url: https://twitter.com/getcloverly
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/@getcloverly
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/cloverly
- group: build
  title: Ruby Gem
  type: SDKs
  url: https://github.com/cloverly/cloverly-ruby-gem
- group: build
  title: Python Module
  type: SDKs
  url: https://github.com/cloverly/cloverly-python-module
- group: start
  title: RubyGems
  type: PackageRegistry
  url: https://rubygems.org/gems/cloverly
- group: start
  title: PyPI
  type: PackageRegistry
  url: https://pypi.org/project/cloverly-python-module/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.cloverly.com
- group: commercial
  href: https://artifacts.apis.io/cloverly/plans/cloverly-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/cloverly-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/cloverly/rate-limits/cloverly-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/cloverly-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/cloverly/finops/cloverly-finops.yml
  title: ''
  type: FinOps
  url: finops/cloverly-finops.yml
- group: design
  href: https://artifacts.apis.io/cloverly/vocabulary/cloverly-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/cloverly-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/cloverly/json-ld/cloverly-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/cloverly-context.jsonld
- group: design
  href: https://artifacts.apis.io/cloverly/rules/cloverly-rules.yml
  title: ''
  type: Spectral
  url: rules/cloverly-rules.yml
coverage:
  checked: '2026-12-08'
  detail: Docs at https://docs.cloverly.com are rendered via Stoplight and provide no downloadable OpenAPI spec.
  evidence:
  - status: 200
    url: https://docs.cloverly.com
  reason: js-rendered-docs
  state: unreadable
created: '2026-05-24'
description: Cloverly is an Atlanta-headquartered climate technology company that operates a developer‑first carbon‑credit infrastructure platform. The Cloverly API estimates and purchases verified carbon offsets in real time across a curated portfolio of reforestation, biochar, direct‑air‑capture, renewable energy, and methane‑abatement projects sourced from registries such as Verra, Gold Standard, ACR, Climate Action Reserve, and Puro.earth. The Catalyst product extends the same platform to project developers managing inventory, pricing, content, payments, and omnichannel distribution. In 2024 Cloverly was acquired by Climate Impact X (CIX), the Singapore‑based carbon exchange, and has since operated as the technology arm powering CIX‑aligned voluntary carbon market infrastructure. Cloverly’s services enable businesses to automatically calculate, offset, and report their carbon footprints, supporting sustainability goals and compliance with emerging ESG regulations while providing transparent,
  verifiable impact data to end‑users.
examples:
- key_count: 2
  name: Cloverly Estimate Shipping Example
  slug: cloverly-estimate-shipping-example
- key_count: 2
  name: Cloverly List Offsets Example
  slug: cloverly-list-offsets-example
- key_count: 2
  name: Cloverly Purchase Conversion Example
  slug: cloverly-purchase-conversion-example
finops:
- has_sources: true
  method: generated
  name: Cloverly Finops
  primary_unit: kilogram-co2e
  service_category: Sustainability and Carbon Markets
  slug: cloverly-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/cloverly.png
json_schemas:
- name: Account
  property_count: 7
  slug: cloverly-account
- name: Cloverly Estimate
  property_count: 9
  slug: cloverly-estimate
- name: Offset
  property_count: 13
  slug: cloverly-offset
- name: Cloverly Purchase
  property_count: 11
  slug: cloverly-purchase
json_structures:
- name: Cloverly Estimate Structure
  property_count: 0
  slug: cloverly-estimate-structure
jsonld:
- class_count: 0
  name: Cloverly Context
  property_count: 5
  slug: cloverly-context
layout: provider
modified: '2026-05-24'
name: Cloverly
nav: Providers
network: true
overview: 'Cloverly is listed with 4 APIs on the [APIs.io](https://apis.io/) network, including Estimates API, Purchases API, Offset Types API, and 1 more. Tagged areas include Carbon, Carbon Credits, Carbon Offsets, Catalyst, and Climate.


  The Cloverly catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  Cloverly''s developer surface includes getting-started guide, support, authentication, developer portal, documentation, signup flow, engineering blog, and 40 more developer resources.'
plans:
- name: Cloverly Plans Pricing
  plan_count: 3
  slug: cloverly-plans-pricing
random_paper: 0
rate_limits:
- limit_count: 2
  name: Cloverly Rate Limits
  slug: cloverly-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Cloverly — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 4
  slug: cloverly-jsonschema-spectral-rules
- authorship: unmarked
  effective_rule_count: 45
  extends:
  - spectral:oas
  name: Cloverly API Rules
  rule_count: 4
  severity_counts:
    error: 0
    hint: 1
    info: 0
    warn: 3
  slug: cloverly-rules
score:
  band: developing
  composite: 50.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.39
      facet: regulatory
      mean: 13.2
      score: 15.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 50.62
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 50.3
  coverage:
    artifact_dirs: 35
    catalog_earned: 67.4
    catalog_earned_first_party: 0.0
    catalog_gap: 47.6
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 40.4
    contract_governance: 31.8
    contract_quality: 68.1
    developer_ergonomics: 65.7
    discoverability: 73.2
    operational_transparency: 9.5
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 50.3
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 4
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
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/cloverly/cloverly-2026-06-20T174623.png
security:
- kind: authentication
  name: Cloverly Authentication
  slug: cloverly-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Cloverly Domain Security
  slug: cloverly-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
skill_count: 1
skills:
- name: cloverly-estimate-carbon
  slug: cloverly-estimate-carbon
  url: https://artifacts.apis.io/cloverly/skills/cloverly-estimate-carbon.md
slug: cloverly
tags:
- Carbon
- Carbon Credits
- Carbon Offsets
- Catalyst
- Climate
- Climate Action
- Climate Impact X
- CIX
- Decarbonization
- ESG
- Greenhouse Gas
- Net Zero
- Project Developers
- Registries
- Sustainability
- Voluntary Carbon Market
- VCM
website: https://www.cloverly.com/
---
