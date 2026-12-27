---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - security
  trial: false
  try_now: false
agent_readiness:
  band: human-only
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: false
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
  score: 0.0
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Developer portal for Grassroots Cannabis offering product information and integration details.
  name: Grassroots Cannabis API
  slug: grassroots-cannabis-api
artifact_total: 2
common:
- group: design
  href: https://artifacts.apis.io/grassroots-cannabis/conformance/grassroots-cannabis-conformance.yml
  title: ''
  type: Conformance
  url: conformance/grassroots-cannabis-conformance.yml
- group: agent
  href: https://artifacts.apis.io/grassroots-cannabis/llms/grassroots-cannabis-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/grassroots-cannabis-llms.txt
- group: other
  href: https://artifacts.apis.io/grassroots-cannabis/hosts/grassroots-cannabis-hosts.yml
  title: ''
  type: Hosts
  url: hosts/grassroots-cannabis-hosts.yml
- group: other
  href: https://artifacts.apis.io/grassroots-cannabis/vendors/grassroots-cannabis-vendors.yml
  title: ''
  type: Vendors
  url: vendors/grassroots-cannabis-vendors.yml
- group: start
  title: ''
  type: SignUp
  url: https://grassrootscannabis.com/signup/
- group: operate
  title: ''
  type: ChangeLog
  url: https://dev.grassrootscannabis.com/our-products/whats-new/
- group: docs
  title: ''
  type: Documentation
  url: https://dev.grassrootscannabis.com/
- group: auth
  href: https://artifacts.apis.io/grassroots-cannabis/security/grassroots-cannabis-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/grassroots-cannabis-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://grassrootscannabis.com/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://grassrootscannabis.com/privacy-policy/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://grassrootscannabis.com/terms-of-service/
coverage:
  checked: '2026-12-03'
  detail: The provider's developer portal at https://dev.grassrootscannabis.com/ contains only HTML pages with no machine‑readable OpenAPI, AsyncAPI, GraphQL or other contract files.
  evidence:
  - status: 404
    url: https://dev.grassrootscannabis.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-02'
description: Grassroots Cannabis is a Chicago‑based premium cannabis brand offering flower, pre‑rolls, concentrates and accessories. The company emphasizes craft genetics, sustainable cultivation, and community engagement, providing a curated selection of strains and products for adult consumers. As a brand of Curaleaf, Grassroots operates dispensaries and an online presence, sharing its story, product details, and compliance information openly on its website.
image: https://grassrootscannabis.com/wp-content/uploads/2023/01/grassroots-logo.png
layout: provider
modified: '2026-12-02'
name: Grassroots Cannabis
nav: Providers
network: true
overview: 'Grassroots Cannabis is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Cannabis, Retail, Chicago, and Curaleaf.


  Grassroots Cannabis'' developer surface includes signup flow, changelog, documentation, and 8 more developer resources.'
random_paper: 27
score:
  band: emerging
  composite: 17.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.3
      facet: regulatory
      mean: 15.1
      score: 13.1
      weight: 0.15
    base: 17.87
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 17.57
  coverage:
    artifact_dirs: 10
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 9.3
    discoverability: 64.3
    operational_transparency: 14.3
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 17.6
  provenance:
    conformance: first-party
    mcp: unknown
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: US
      standard: ccpa
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 13.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/grassroots-cannabis/grassroots-cannabis-2026-12-08T213137.png
security:
- kind: domain-security
  name: Grassroots Cannabis Domain Security
  slug: grassroots-cannabis-domain-security
  summary_line: TLSv1.3 · DMARC
slug: grassroots-cannabis
tags:
- Company
- Cannabis
- Retail
- Chicago
- Curaleaf
website: https://grassrootscannabis.com/
---
