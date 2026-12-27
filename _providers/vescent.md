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
    auth_clarity: false
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: documented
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 5.3
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: ASCII-based serial command interfaces for controlling Vescent instruments over USB, published as PDF API guides for the RUBRIComb frequency comb and the SLICE-DLC (Dual Laser Controller), SLICE-DCC (D
  name: Vescent Instrument Serial APIs
  slug: vescent-instrument-serial-apis
artifact_total: 4
common:
- group: design
  href: https://artifacts.apis.io/vescent/conventions/vescent-conventions.yml
  title: ''
  type: Conventions
  url: conventions/vescent-conventions.yml
- group: design
  href: https://artifacts.apis.io/vescent/lifecycle/vescent-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/vescent-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/vescent/errors/vescent-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/vescent-error-codes.yml
- group: agent
  href: https://artifacts.apis.io/vescent/llms/vescent-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/vescent-llms.txt
- group: other
  href: https://artifacts.apis.io/vescent/hosts/vescent-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/vescent-hosts.yml
- group: other
  title: ''
  type: Leadership
  url: https://vescent.com/team
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Vescent
- group: auth
  href: https://artifacts.apis.io/vescent/security/vescent-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/vescent-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://vescent.com/
- group: docs
  title: ''
  type: Documentation
  url: https://vescent.com/api-guides
- group: operate
  title: ''
  type: Support
  url: https://vescent.com/connect?tab=tech-support
- group: company
  title: ''
  type: Blog
  url: https://vescent.com/news
- group: company
  title: ''
  type: Careers
  url: https://vescent.com/careers
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://vescent.com/privacy
- group: other
  title: ''
  type: NasdaqPrivateMarket
  url: https://www.nasdaqprivatemarket.com/
coverage:
  checked: '2026-12-24'
  detail: Vescent's only API documentation is the vescent.com/api-guides page linking six PDF serial (USB ASCII command) API guides for RUBRIComb and SLICE controllers; no OpenAPI, AsyncAPI, GraphQL, proto or WSDL is published on vescent.com or in the github.com/vescent org, and there is no HTTP API.
  evidence:
  - status: 200
    url: https://vescent.com/api-guides
  - status: 200
    url: https://vescent-production-media.s3.us-west-2.amazonaws.com/files/67523515883975273c5a4af6.pdf
  - status: 200
    url: https://vescent.com/llms.txt
  reason: pdf-only-docs
  state: unreadable
created: '2026-12-24'
description: Vescent (legal entity Vescent Technologies, Inc., formerly Vescent Photonics, headquartered in Golden, Colorado) designs and manufactures rugged, low-SWaP lasers, optical frequency combs and laser control electronics that enable quantum-scale timing, sensing, navigation and computing. Its SLICE controller family and RUBRIComb frequency comb are driven over USB via documented ASCII serial command APIs published as PDF API guides; the company does not publish a web/HTTP API.
image: https://vescent.com/images/og-default.jpg
layout: provider
modified: '2026-12-24'
name: Vescent
nav: Providers
network: true
overview: 'Vescent is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Photonics, Lasers, Optical Frequency Combs, and Quantum Technology.


  Vescent''s developer surface includes documentation, support, engineering blog, and 12 more developer resources.'
plans:
- name: Vescent Plans Pricing
  plan_count: 0
  slug: vescent-plans-pricing
random_paper: 0
rate_limits:
- limit_count: 0
  name: Vescent Rate Limits
  slug: vescent-rate-limits
score:
  band: emerging
  composite: 12.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.21
      facet: regulatory
      mean: 15.1
      score: 7.0
      weight: 0.15
    base: 13.59
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.38
  coverage:
    artifact_dirs: 14
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 23.3
    discoverability: 66.1
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 7.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Vescent Domain Security
  slug: vescent-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: vescent
tags:
- Company
- Photonics
- Lasers
- Optical Frequency Combs
- Quantum Technology
- Hardware
- Instrument Control
- Serial API
website: https://vescent.com/
---
