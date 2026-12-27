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
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 19.4
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: agent
  href: https://artifacts.apis.io/home365/llms/home365-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/home365-llms.txt
- group: agent
  href: https://artifacts.apis.io/home365/well-known/home365-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/home365-well-known.yml
- group: other
  href: https://artifacts.apis.io/home365/hosts/home365-hosts.yml
  title: ''
  type: Hosts
  url: hosts/home365-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.home365.co/terms-of-service/
- group: operate
  title: ''
  type: Support
  url: https://www.home365.co/help/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.home365.co/privacy-policy/
- group: company
  title: ''
  type: Newsroom
  url: https://www.home365.co/news/
- group: company
  title: ''
  type: Blog
  url: https://www.home365.co/blog/
- group: auth
  href: https://artifacts.apis.io/home365/security/home365-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/home365-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.home365.co
coverage:
  checked: '2026-12-03'
  detail: All discovered hosts return only HTML pages with no machine‑readable OpenAPI, AsyncAPI, GraphQL, or other contract files.
  evidence:
  - status: 404
    url: https://api.home365.co/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-03'
description: Home365 provides full‑service property management combining AI and human expertise to deliver predictable, passive rental income for investors. The platform offers owner portals, resident services, vendor coordination, and a guarantee on rent, operating across multiple U.S. states. Home365 emphasizes transparent fees, AI‑driven efficiency, and 24/7 support, aiming to simplify real‑estate investment for landlords and property owners.
layout: provider
modified: '2026-12-03'
name: Home365
nav: Providers
network: true
overview: 'Home365 is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Property Management, Real Estate, Artificial Intelligence, Rental Income, and Software-as-a-Service.


  Home365''s developer surface includes support, engineering blog, and 8 more developer resources.'
random_paper: 23
score:
  band: minimal
  composite: 10.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.15
      facet: regulatory
      mean: 15.1
      score: 14.1
      weight: 0.15
    base: 10.16
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.01
  coverage:
    artifact_dirs: 11
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 53.6
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 10.0
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 14.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/home365/home365-2026-12-08T214855.png
security:
- kind: domain-security
  name: Home365 Domain Security
  slug: home365-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: home365
tags:
- Property Management
- Real Estate
- Artificial Intelligence
- Rental Income
- Software-as-a-Service
website: https://www.home365.co
---
