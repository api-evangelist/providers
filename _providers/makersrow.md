---
access_model:
  confidence: low
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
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
- description: Makersrow provides a manufacturing marketplace API documented on their developer portal.
  name: Makersrow API
  slug: makersrow-api
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/makersrow/plans/makersrow-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/makersrow-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/makersrow/llms/makersrow-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/makersrow-llms.txt
- group: other
  href: https://artifacts.apis.io/makersrow/hosts/makersrow-hosts.yml
  title: ''
  type: Hosts
  url: hosts/makersrow-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://app.makersrow.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://app.makersrow.com/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://app.makersrow.com/plans
- group: company
  title: ''
  type: Newsroom
  url: https://app.makersrow.com/press
- group: start
  title: ''
  type: Login
  url: https://app.makersrow.com/login
- group: company
  title: ''
  type: Blog
  url: https://makersrow.com/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/MakersRow
- group: auth
  href: https://artifacts.apis.io/makersrow/security/makersrow-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/makersrow-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://makersrow.com
coverage:
  checked: '2026-12-15'
  detail: No OpenAPI, AsyncAPI, GraphQL, or other machine‑readable contract was found on the provider’s documented hosts.
  evidence:
  - status: timeout
    url: https://api.makersrow.com/openapi.json
  - status: 404
    url: https://app.makersrow.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-15'
description: Makersrow operates a manufacturing marketplace connecting buyers with over 10,000 verified U.S. manufacturers across multiple industries. The platform enables users to compare quotes, request proposals, and find trusted partners for custom production, offering tools for sourcing, communication, and order management to streamline the manufacturing process.
image: https://makersrow.com/wp-content/uploads/2024/11/Screenshot-2024-11-18-205943.png
layout: provider
modified: '2026-12-15'
name: Makersrow
nav: Providers
network: true
overview: 'Makersrow is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Manufacturing, Marketplace, B2B, Suppliers, and USA.


  Makersrow''s developer surface includes pricing, engineering blog, and 10 more developer resources.'
plans:
- name: Makersrow Plans Pricing
  plan_count: 11
  slug: makersrow-plans-pricing
random_paper: 27
score:
  band: emerging
  composite: 19.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.74
      facet: regulatory
      mean: 15.1
      score: 10.2
      weight: 0.15
    base: 20.03
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 19.3
  coverage:
    artifact_dirs: 8
    catalog_earned: 44.0
    catalog_earned_first_party: 12.0
    catalog_gap: 71.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 66.1
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 19.3
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Makersrow Domain Security
  slug: makersrow-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: makersrow
tags:
- Manufacturing
- Marketplace
- B2B
- Suppliers
- USA
website: https://makersrow.com
---
