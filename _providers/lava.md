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
    consent_identity: signal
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
  score: 1.1
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: API surface not publicly documented; no machine-readable contract found.
  name: Lava API
  slug: lava-api
artifact_total: 3
common:
- group: auth
  title: ''
  type: Security
  url: https://clarity.com/vdp
- group: agent
  href: https://artifacts.apis.io/lava/llms/lava-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/lava-llms.txt
- group: other
  href: https://artifacts.apis.io/lava/hosts/lava-hosts.yml
  title: ''
  type: Hosts
  url: hosts/lava-hosts.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.lava.xyz/privacypolicy
- group: company
  title: ''
  type: Blog
  url: https://www.lava.xyz/blog
- group: auth
  href: https://artifacts.apis.io/lava/security/lava-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/lava-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/lava/security/lava-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/lava-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.lava.xyz/
coverage:
  checked: '2026-12-06'
  detail: No OpenAPI, AsyncAPI, GraphQL, or other contract could be retrieved; only HTML pages are available.
  evidence:
  - status: 403
    url: https://api.lava.xyz/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-05'
description: 'Lava is a company surfaced via the API Evangelist harvest backlog (source: secondary-market) and added to the network as a stub for full-pipeline profiling.'
image: https://framerusercontent.com/images/C8qVd2N27WGLFjRSIS5jpTfGOA.png
layout: provider
modified: '2026-12-05'
name: Lava
nav: Providers
network: true
overview: 'Lava is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Bitcoin, Lending, Cards, Exchange, and Yield.


  Lava''s developer surface includes engineering blog and 7 more developer resources.'
random_paper: 20
score:
  band: minimal
  composite: 8.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.59
      facet: regulatory
      mean: 19.5
      score: 15.6
      weight: 0.15
    base: 8.94
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.35
  coverage:
    artifact_dirs: 11
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 55.4
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 8.4
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 15.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/lava/lava-2026-12-08T224025.png
security:
- kind: domain-security
  name: Lava Domain Security
  slug: lava-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Lava Vulnerability Disclosure
  slug: lava-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: lava
tags:
- Bitcoin
- Lending
- Cards
- Exchange
- Yield
website: https://www.lava.xyz/
---
