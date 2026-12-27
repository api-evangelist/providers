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
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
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
  score: 13.4
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: SphereNet provides a settlement fabric for regulated global finance, offering privacy‑preserving, compliance‑native solutions for institutions, markets, and sovereign systems.
  name: Sphere API
  slug: sphere-api
artifact_total: 2
common:
- group: other
  href: https://artifacts.apis.io/sphere/a2a/sphere-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/sphere-a2a.yml
- group: agent
  href: https://artifacts.apis.io/sphere/llms/sphere-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/sphere-llms.txt
- group: agent
  href: https://artifacts.apis.io/sphere/well-known/sphere-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/sphere-well-known.yml
- group: other
  href: https://artifacts.apis.io/sphere/hosts/sphere-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/sphere-hosts.yml
- group: other
  href: https://artifacts.apis.io/sphere/vendors/sphere-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/sphere-vendors.yml
- group: company
  title: ''
  type: Newsroom
  url: https://sphere.net/newsroom
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.spherepay.co/introduction
- group: auth
  href: https://artifacts.apis.io/sphere/security/sphere-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/sphere-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://sphere.net/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.sphere.net/
- group: start
  title: ''
  type: GettingStarted
  url: https://sphere.net/register
- group: company
  title: ''
  type: Blog
  url: https://sphere.net/blog
- group: commercial
  title: ''
  type: TermsOfService
  url: https://sphere.net/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://sphere.net/privacy
coverage:
  checked: '2026-12-22'
  detail: Docs at https://docs.sphere.net redirect to an OAuth login, preventing spec retrieval.
  evidence:
  - status: 302
    url: https://docs.sphere.net/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-22'
description: SphereNet provides a settlement fabric for regulated global finance, offering privacy‑preserving, compliance‑native solutions for institutions, markets, and sovereign systems. The platform enables real‑time cross‑border value transfer, native interoperability among banking systems, stablecoins, and market infrastructure, and supports treasury and liquidity management across multiple jurisdictions.
image: https://cdn.prod.website-files.com/695d5fd617d7899155365641/697fd63e08e3c000e31db92e_SphereNet_OpenGraph.png
layout: provider
modified: '2026-12-22'
name: SphereNet
nav: Providers
network: true
overview: 'SphereNet is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Settlement, Cross-Border Payments, Compliance, Tokenization, and Treasury Management.


  SphereNet''s developer surface includes documentation, getting-started guide, engineering blog, and 11 more developer resources.'
random_paper: 7
score:
  band: emerging
  composite: 15.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.84
      facet: regulatory
      mean: 19.5
      score: 13.9
      weight: 0.15
    base: 16.53
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 15.69
  coverage:
    artifact_dirs: 9
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 32.6
    discoverability: 66.1
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 13.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: SphereNet Domain Security
  slug: sphere-domain-security
  summary_line: TLSv1.3 · HSTS
slug: sphere
tags:
- Settlement
- Cross-Border Payments
- Compliance
- Tokenization
- Treasury Management
- Stablecoins
- Financial Infrastructure
website: https://sphere.net/
---
