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
- description: API for NameIdeaBox services as referenced on the website.
  name: NameIdeaBox API
  slug: nameideabox-api
artifact_total: 2
common:
- group: other
  href: https://artifacts.apis.io/nameideabox-com/hosts/nameideabox-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/nameideabox-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/nameideabox-com/vendors/nameideabox-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/nameideabox-com-vendors.yml
- group: company
  title: ''
  type: Blog
  url: https://www.nameideabox.com/blog
- group: auth
  href: https://artifacts.apis.io/nameideabox-com/security/nameideabox-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/nameideabox-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.nameideabox.com/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.nameideabox.com/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.nameideabox.com/terms
coverage:
  checked: '2026-11-19'
  detail: The provider's website lists an API reference page but no OpenAPI, AsyncAPI, GraphQL, or other machine‑readable contract is available.
  evidence:
  - status: 200
    url: https://www.nameideabox.com/api
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-19'
description: Explore focused name generators, practical naming tools, and clear guides for people, businesses, products, characters, and creative projects. NameIdeaBox provides AI-powered suggestions for business names, product names, baby names, pet names, usernames, and more, helping users quickly find memorable and brand‑ready options. The platform also offers tutorials, naming strategies, and a community forum for feedback and inspiration.
image: https://www.nameideabox.com/name-idea-box-og.png
layout: provider
modified: '2026-11-19'
name: NameIdeaBox
nav: Providers
network: true
overview: 'NameIdeaBox is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Naming, Tools, Generator, and Creative.


  NameIdeaBox''s developer surface includes engineering blog and 6 more developer resources.'
random_paper: 33
score:
  band: minimal
  composite: 8.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.91
      facet: regulatory
      mean: 15.1
      score: 9.0
      weight: 0.15
    base: 9.57
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.66
  coverage:
    artifact_dirs: 8
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 57.1
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 8.7
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 9.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: NameIdeaBox Domain Security
  slug: nameideabox-com-domain-security
  summary_line: TLSv1.3 · HSTS
slug: nameideabox-com
tags:
- Artificial Intelligence
- Naming
- Tools
- Generator
- Creative
website: https://www.nameideabox.com/
---
