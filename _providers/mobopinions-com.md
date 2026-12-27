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
- description: The Sample API provides programmatic access to the MOBOPINIONS panel for agencies to retrieve survey respondents and results.
  name: MOBOPINIONS Sample API
  slug: mobopinions-sample-api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/mobopinions-com/llms/mobopinions-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/mobopinions-com-llms.txt
- group: other
  href: https://artifacts.apis.io/mobopinions-com/hosts/mobopinions-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/mobopinions-com-hosts.yml
- group: auth
  href: https://artifacts.apis.io/mobopinions-com/security/mobopinions-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/mobopinions-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://mobopinions.com/
- group: docs
  title: ''
  type: Documentation
  url: https://mobopinions.com/about/
- group: docs
  title: ''
  type: APIReference
  url: https://mobopinions.com/mcp/
- group: company
  title: ''
  type: Blog
  url: https://mobopinions.com/blog/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://mobopinions.com/privacy/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://mobopinions.com/client-terms/
coverage:
  checked: '2026-11-18'
  detail: No OpenAPI, AsyncAPI, GraphQL, or other contract was found despite probing API hosts and docs.
  evidence:
  - status: 404
    url: https://api.mobopinions.com/openapi.json
  - status: 404
    url: https://mobopinions.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-18'
description: MOBOPINIONS is a mobile‑first market research platform founded in 2014, offering brand, political and agency research across 100+ countries. It provides AI‑secured surveys, real‑human respondents, and a Sample API for agencies to programmatically access its panel. The company operates offices in London, New York and Washington, serving leading brands and research firms with fast, editable AI‑generated reports.
layout: provider
modified: '2026-11-18'
name: MOBOPINIONS
nav: Providers
network: true
overview: 'MOBOPINIONS is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Market Research, Mobile, Artificial Intelligence, Surveys, and Global.


  MOBOPINIONS''s developer surface includes documentation, API reference, engineering blog, and 6 more developer resources.'
random_paper: 1
score:
  band: emerging
  composite: 12.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.08
      facet: regulatory
      mean: 15.1
      score: 7.9
      weight: 0.15
    base: 13.19
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.11
  coverage:
    artifact_dirs: 10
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
    developer_ergonomics: 18.6
    discoverability: 60.7
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - global
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 12.1
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 7.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: MOBOPINIONS Domain Security
  slug: mobopinions-com-domain-security
  summary_line: TLSv1.3 · DMARC
slug: mobopinions-com
tags:
- Market Research
- Mobile
- Artificial Intelligence
- Surveys
- Global
website: https://mobopinions.com/
---
