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
api_count: 0
artifact_total: 1
common:
- group: agent
  href: https://artifacts.apis.io/esimsos-net/llms/esimsos-net-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/esimsos-net-llms.txt
- group: other
  href: https://artifacts.apis.io/esimsos-net/hosts/esimsos-net-hosts.yml
  title: ''
  type: Hosts
  url: hosts/esimsos-net-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://esimsos.net/terms
- group: operate
  title: ''
  type: Roadmap
  url: https://esimsos.net/roadmap
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://esimsos.net/privacy
- group: company
  title: ''
  type: Blog
  url: https://esimsos.net/blog
- group: auth
  href: https://artifacts.apis.io/esimsos-net/security/esimsos-net-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/esimsos-net-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://esimsos.net/
coverage:
  checked: '2026-11-07'
  detail: The provider's website serves only a JavaScript shell with no machine‑readable API documentation.
  evidence:
  - status: 200
    url: https://esimsos.net/
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-07'
description: eSIM SOS provides a global eSIM service covering 198+ countries, allowing users to purchase mobile data plans using Russian cards or SBP, receive QR codes via email, and manage refunds or replacements. The platform offers multilingual support, a wide range of travel data packages, and integrates with popular messaging bots for assistance. It targets worldwide travelers seeking convenient, instant mobile connectivity without physical SIM cards.
image: https://esimsos.net/ru/opengraph-image?5f1f339e1637bd6a
layout: provider
modified: '2026-11-07'
name: eSIM SOS
nav: Providers
network: true
overview: 'eSIM SOS is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, eSIM, Travel, Telecommunications, and Mobile.


  eSIM SOS''s developer surface includes engineering blog and 7 more developer resources.'
random_paper: 23
score:
  band: minimal
  composite: 8.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.81
      facet: regulatory
      mean: 20.4
      score: 8.3
      weight: 0.15
    base: 10.02
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.21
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
    developer_ergonomics: 2.3
    discoverability: 55.4
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 8.2
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Telecommunications
    regime_id: telecommunications
    score: 8.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: eSIM SOS Domain Security
  slug: esimsos-net-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC
slug: esimsos-net
tags:
- Company
- eSIM
- Travel
- Telecommunications
- Mobile
website: https://esimsos.net/
---
