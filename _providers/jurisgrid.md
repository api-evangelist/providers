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
  band: agent-aware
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
    markdown_negotiation: true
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
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 13.3
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: JurisGrid API as documented publicly. Contract generated from the documentation by API Evangelist (2026-12-15); not the provider's own document.
  name: JurisGrid API
  slug: jurisgrid-api
artifact_total: 3
common:
- group: design
  href: https://artifacts.apis.io/jurisgrid/rules/jurisgrid-rules.yml
  title: ''
  type: Spectral
  url: rules/jurisgrid-rules.yml
- group: design
  href: https://artifacts.apis.io/jurisgrid/vocabulary/jurisgrid-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/jurisgrid-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/jurisgrid/conformance/jurisgrid-conformance.yml
  title: ''
  type: Conformance
  url: conformance/jurisgrid-conformance.yml
- group: agent
  href: https://artifacts.apis.io/jurisgrid/llms/jurisgrid-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/jurisgrid-llms.txt
- group: other
  href: https://artifacts.apis.io/jurisgrid/hosts/jurisgrid-hosts.yml
  title: ''
  type: Hosts
  url: hosts/jurisgrid-hosts.yml
- group: other
  href: https://artifacts.apis.io/jurisgrid/vendors/jurisgrid-vendors.yml
  title: ''
  type: Vendors
  url: vendors/jurisgrid-vendors.yml
- group: auth
  href: https://artifacts.apis.io/jurisgrid/security/jurisgrid-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/jurisgrid-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://jurisgrid.com/
- group: docs
  title: ''
  type: Documentation
  url: https://jurisgrid.com/apis/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://jurisgrid.com/providers/privacyshield/
- group: start
  title: ''
  type: SignUp
  url: https://jurisgrid.com/providers/registerkaro/
coverage:
  checked: '2026-12-14'
  detail: Provider's documentation is served as markdown via llms.txt but no machine‑readable OpenAPI/AsyncAPI/GraphQL spec is available.
  evidence:
  - status: 200
    url: https://jurisgrid.com/apis/
  reason: js-rendered-docs
  state: unreadable
created: '2026-12-14'
description: JurisGrid aggregates and compares Indian legal, corporate, and land data APIs, providing rankings, methodology, and detailed provider profiles. The platform curates court records, company information, GST data, property records, and background verification services, offering developers a centralized hub to discover, evaluate, and integrate Indian data APIs. It includes scoring criteria, pricing transparency, and self‑serve sign‑up links, aiming to streamline access to public data sources across multiple sectors.
image: https://jurisgrid.com/assets/og.png
layout: provider
modified: '2026-12-14'
name: JurisGrid
nav: Providers
network: true
overview: 'JurisGrid is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Data, Legal Tech, India, and Marketplace.


  The JurisGrid catalog on APIs.io includes 1 Spectral governance ruleset.


  JurisGrid''s developer surface includes documentation, signup flow, and 9 more developer resources.'
random_paper: 19
rules:
- authorship: generated
  effective_rule_count: 70
  extends:
  - spectral:oas
  name: JurisGrid API Rules
  rule_count: 29
  severity_counts:
    error: 26
    hint: 0
    info: 1
    warn: 2
  slug: jurisgrid-rules
score:
  band: emerging
  composite: 15.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.6
      facet: regulatory
      mean: 15.1
      score: 11.1
      weight: 0.15
    base: 16.24
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 15.64
  coverage:
    artifact_dirs: 13
    catalog_earned: 32.8
    catalog_earned_first_party: 0.0
    catalog_gap: 82.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 19.1
    contract_governance: 22.0
    contract_quality: 9.5
    developer_ergonomics: 9.3
    discoverability: 55.4
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - india
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - india-south-asia
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 15.6
  provenance:
    conformance: derived
    contracts:
      callable: 0.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 11.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: JurisGrid Domain Security
  slug: jurisgrid-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: jurisgrid
tags:
- Data
- Legal Tech
- India
- Marketplace
website: https://jurisgrid.com/
---
