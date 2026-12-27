---
access_model:
  confidence: low
  label: Free
  onboarding: unknown
  pricing: free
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
    consent_identity: signal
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
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 1.7
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Prenica provides a free press‑release distribution service. The API surface is not publicly documented; only an MCP endpoint is available but no OpenAPI spec was found.
  name: Prenica API
  slug: prenica-api
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/prenica-jp/plans/prenica-jp-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/prenica-jp-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/prenica-jp/llms/prenica-jp-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/prenica-jp-llms.txt
- group: other
  href: https://artifacts.apis.io/prenica-jp/hosts/prenica-jp-hosts.yml
  title: ''
  type: Hosts
  url: hosts/prenica-jp-hosts.yml
- group: other
  href: https://artifacts.apis.io/prenica-jp/vendors/prenica-jp-vendors.yml
  title: ''
  type: Vendors
  url: vendors/prenica-jp-vendors.yml
- group: company
  title: ''
  type: Newsroom
  url: https://www.prenica.jp/news/
- group: auth
  href: https://artifacts.apis.io/prenica-jp/security/prenica-jp-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/prenica-jp-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://prenica.jp/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://www.prenica.jp/
- group: docs
  title: ''
  type: Documentation
  url: https://www.prenica.jp/
- group: start
  title: ''
  type: Login
  url: https://www.prenica.jp/login/
- group: start
  title: ''
  type: SignUp
  url: https://www.prenica.jp/register/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.prenica.jp/pricing/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.prenica.jp/privacy/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.prenica.jp/terms/
coverage:
  checked: '2026-11-21'
  detail: No OpenAPI, AsyncAPI, GraphQL, or other machine‑readable contract was found despite probing API hosts.
  evidence:
  - status: 0
    url: https://api.prenica.jp/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-21'
description: Prenica is a Japanese free press‑release distribution service that allows companies and organizations to publish their news releases at no cost. The platform verifies corporate identity, checks content before publishing, and offers categories such as IT, AI, finance, healthcare, and more. Users can sign up for free, browse releases, and receive updates via the site or AI‑driven MCP server.
image: https://www.prenica.jp/images/logo-og-v3.png
layout: provider
modified: '2026-11-21'
name: Prenica
nav: Providers
network: true
overview: 'Prenica is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Press Release, Distribution, Japan, and News.


  Prenica''s developer surface includes documentation, signup flow, pricing, and 11 more developer resources.'
plans:
- name: Prenica Plans Pricing
  plan_count: 1
  slug: prenica-jp-plans-pricing
random_paper: 1
score:
  band: emerging
  composite: 19.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.99
      facet: regulatory
      mean: 15.1
      score: 8.5
      weight: 0.15
    base: 20.07
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 19.08
  coverage:
    artifact_dirs: 10
    catalog_earned: 35.0
    catalog_earned_first_party: 8.0
    catalog_gap: 80.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 53.2
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 18.6
    discoverability: 57.1
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - japan
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - japan-korea
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 19.1
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 8.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Prenica Domain Security
  slug: prenica-jp-domain-security
  summary_line: TLSv1.3 · DMARC
slug: prenica-jp
tags:
- Press Release
- Distribution
- Japan
- News
website: https://prenica.jp/
---
