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
    well_known_catalog: true
  schema_version: '0.2'
  score: 2.8
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Public API providing unit conversion, JSON formatting, password generation and other utilities accessible via HTTP GET requests. Documented at the developer portal.
  name: SantyVV Tools API
  slug: santyvv-tools-api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/santyvv-com/llms/santyvv-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/santyvv-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/santyvv-com/well-known/santyvv-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/santyvv-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/santyvv-com/hosts/santyvv-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/santyvv-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/santyvv-com/vendors/santyvv-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/santyvv-com-vendors.yml
- group: auth
  href: https://artifacts.apis.io/santyvv-com/security/santyvv-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/santyvv-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://santyvv.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://tools.santyvv.com
- group: docs
  title: ''
  type: Documentation
  url: https://tools.santyvv.com
- group: docs
  title: ''
  type: APIReference
  url: https://tools.santyvv.com/api/v1
- group: start
  title: ''
  type: GettingStarted
  url: https://santyvv.com/sobre
- group: operate
  title: ''
  type: Support
  url: https://wa.me/593982602232
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/santyvv1993
- group: commercial
  title: ''
  type: TermsOfService
  url: https://tools.santyvv.com/terminos
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://tools.santyvv.com/privacidad
coverage:
  checked: '2026-11-24'
  detail: The provider's developer portal lists API endpoints but no OpenAPI or other machine-readable contract was found despite probing common spec locations.
  evidence:
  - status: 0
    url: https://api.santyvv.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-23'
description: SantyVV provides custom tools and systems to automate manual processes. Based in Quito, Ecuador, founder Santiago Valencia leverages over ten years of experience in central banking systems to build integrations, data pipelines, and cloud infrastructure. The company offers online utilities such as unit converters, JSON formatters, password generators, and more, all running in the browser without requiring registration. It focuses on connecting legacy IBM i/AS400 environments with modern APIs, microservices, and AI agents to reduce manual effort and operational costs.
layout: provider
modified: '2026-11-23'
name: SantyVV
nav: Providers
network: true
overview: 'SantyVV is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company.


  SantyVV''s developer surface includes documentation, API reference, getting-started guide, support, and 10 more developer resources.'
random_paper: 39
score:
  band: emerging
  composite: 18.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.48
      facet: regulatory
      mean: 15.1
      score: 11.9
      weight: 0.15
    base: 18.47
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 17.99
  coverage:
    artifact_dirs: 9
    catalog_earned: 30.0
    catalog_earned_first_party: 0.0
    catalog_gap: 85.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 41.9
    discoverability: 60.7
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - ecuador
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - latin-america
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 18.0
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 11.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: SantyVV Domain Security
  slug: santyvv-com-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: santyvv-com
tags:
- Company
website: https://santyvv.com/
---
