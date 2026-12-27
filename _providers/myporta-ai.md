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
    consent_identity: deployed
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
  score: 2.1
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: agent
  href: https://artifacts.apis.io/myporta-ai/llms/myporta-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/myporta-ai-llms.txt
- group: agent
  href: https://artifacts.apis.io/myporta-ai/well-known/myporta-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/myporta-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/myporta-ai/hosts/myporta-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/myporta-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/myporta-ai/vendors/myporta-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/myporta-ai-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.myporta.co.uk/terms
- group: start
  title: ''
  type: Sandbox
  url: https://www.myporta.co.uk/console
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.myporta.co.uk/privacy
- group: auth
  href: https://artifacts.apis.io/myporta-ai/security/myporta-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/myporta-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://myporta.ai/
coverage:
  checked: '2026-11-18'
  detail: No OpenAPI, AsyncAPI, GraphQL, or other machine‑readable contract was found on any discovered host.
  evidence:
  - status: 404
    url: https://api.myporta.ai/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-18'
description: MyPorta is a UK‑based property search platform that uses AI to help users find homes to buy or rent that match their lifestyle preferences. By describing the desired neighbourhood, commute, budget and amenities, users receive curated listings and area overviews across the United Kingdom. The service is free to browse, with optional account features for saving briefs and accessing advanced AI‑driven insights. MyPorta emphasizes data privacy and transparency, providing clear policies on data use and user rights.
image: https://www.myporta.co.uk/img/brand/MyPorta-Wordmark-Black.png
layout: provider
modified: '2026-11-18'
name: MyPorta
nav: Providers
network: true
overview: 'MyPorta is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Real Estate, Artificial Intelligence, Property Search, United Kingdom, and Platform.


  MyPorta''s developer surface includes sandbox and 8 more developer resources.'
random_paper: 27
score:
  band: minimal
  composite: 9.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.08
      facet: regulatory
      mean: 15.1
      score: 7.9
      weight: 0.15
    base: 10.34
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.26
  coverage:
    artifact_dirs: 9
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-kingdom
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - united-kingdom-ireland
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 9.3
  provenance:
    mcp: derived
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
  name: MyPorta Domain Security
  slug: myporta-ai-domain-security
  summary_line: TLSv1.3 · DMARC
slug: myporta-ai
tags:
- Real Estate
- Artificial Intelligence
- Property Search
- United Kingdom
- Platform
website: https://myporta.ai/
---
