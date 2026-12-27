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
- description: UDSLib provides a portable ISO 14229 UDS stack for embedded ECUs. Documentation and examples are available on the website and GitHub repository. No public machine‑readable API contract was found.
  name: UDSLib API
  slug: udslib-api
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/udslib-com/plans/udslib-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/udslib-com-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/udslib-com/llms/udslib-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/udslib-com-llms.txt
- group: other
  href: https://artifacts.apis.io/udslib-com/hosts/udslib-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/udslib-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/udslib-com/vendors/udslib-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/udslib-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://udslib.com/terms.html
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://udslib.com/privacy.html
- group: docs
  title: ''
  type: Documentation
  url: https://github.com/w1ne/udslib/blob/develop/docs/MISRA.md
- group: auth
  href: https://artifacts.apis.io/udslib-com/security/udslib-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/udslib-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://udslib.com/
- group: commercial
  title: ''
  type: Pricing
  url: https://udslib.com/pricing.html
- group: build
  title: ''
  type: SourceCode
  url: https://github.com/w1ne/udslib
- group: other
  title: ''
  type: Whitepaper
  url: https://udslib.com/whitepaper.html
coverage:
  checked: '2026-11-27'
  detail: Website provides documentation but no OpenAPI, AsyncAPI, GraphQL, or other machine‑readable contract was found despite probing known paths.
  evidence:
  - status: 0
    url: https://api.udslib.com/openapi.json
  - status: 404
    url: https://udslib.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-27'
description: UDSLib provides a portable ISO 14229 UDS stack for embedded ECUs, written in C99. It supports ISO‑TP over classic CAN and CAN‑FD, offers zero malloc operation, 27 application services, and is MISRA‑C:2012 aligned. The library is free for non‑commercial use under a PolyForm Non‑commercial license, with a commercial license available for enterprises. Documentation includes examples, a trace viewer, FAQ, and a whitepaper, and the source code is hosted on GitHub.
image: https://udslib.com/images/banner.jpg
layout: provider
modified: '2026-11-27'
name: UDSLib
nav: Providers
network: true
overview: 'UDSLib is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Embedded, ECU, Diagnostics, CAN, and ISO‑TP.


  UDSLib''s developer surface includes documentation, pricing, and 10 more developer resources.'
plans:
- name: UDSLib Plans Pricing
  plan_count: 2
  slug: udslib-com-plans-pricing
random_paper: 7
score:
  band: emerging
  composite: 16.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.83
      facet: regulatory
      mean: 15.1
      score: 9.6
      weight: 0.15
    base: 17.43
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 16.61
  coverage:
    artifact_dirs: 10
    catalog_earned: 40.0
    catalog_earned_first_party: 8.0
    catalog_gap: 75.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 9.3
    discoverability: 64.3
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 16.6
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 9.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: UDSLib Domain Security
  slug: udslib-com-domain-security
  summary_line: TLSv1.3 · DMARC
slug: udslib-com
tags:
- Embedded
- ECU
- Diagnostics
- CAN
- ISO‑TP
- Open Source
- Licensing
website: https://udslib.com/
---
