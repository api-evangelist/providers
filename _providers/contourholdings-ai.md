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
- description: API reference not publicly documented
  name: Contour Holdings API
  slug: contour-holdings-api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/contourholdings-ai/llms/contourholdings-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/contourholdings-ai-llms.txt
- group: other
  href: https://artifacts.apis.io/contourholdings-ai/hosts/contourholdings-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/contourholdings-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/contourholdings-ai/vendors/contourholdings-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/contourholdings-ai-vendors.yml
- group: auth
  href: https://artifacts.apis.io/contourholdings-ai/security/contourholdings-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/contourholdings-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://contourholdings.ai/
coverage:
  checked: '2026-12-15'
  detail: No OpenAPI, AsyncAPI, GraphQL, or other machine‑readable contract is publicly available despite the site being reachable.
  evidence:
  - status: 0
    url: https://api.contourholdings.ai/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-14'
description: Contour Holdings is a permanent holding company that acquires environmental permitting and compliance consultancies and builds artificial intelligence into their operations. Based in San Francisco and backed by Y Combinator, Contour focuses on integrating AI to enhance regulatory compliance, environmental consulting services, and operational efficiency across its portfolio companies. The company aims to drive sustainable outcomes through technology-driven solutions for complex environmental challenges.
image: https://contourholdings.ai/icons/og.png
layout: provider
modified: '2026-12-14'
name: Contour Holdings
nav: Providers
network: true
overview: Contour Holdings is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Environmental, Compliance, and Holding.
random_paper: 1
score:
  band: minimal
  composite: 4.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.88
      facet: regulatory
      mean: 15.1
      score: 2.6
      weight: 0.15
    base: 6.43
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 4.56
  coverage:
    artifact_dirs: 7
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 64.3
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 4.6
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 2.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Contour Holdings Domain Security
  slug: contourholdings-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: contourholdings-ai
tags:
- Company
- Artificial Intelligence
- Environmental
- Compliance
- Holding
website: https://contourholdings.ai/
---
