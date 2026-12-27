---
access_model:
  confidence: low
  label: Paid
  onboarding: unknown
  pricing: paid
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
api_count: 0
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/cinapse/plans/cinapse-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/cinapse-plans-pricing.yml
- group: auth
  href: https://artifacts.apis.io/cinapse/security/cinapse-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/cinapse-vulnerability-disclosure.yml
- group: design
  href: https://artifacts.apis.io/cinapse/conformance/cinapse-conformance.yml
  title: ''
  type: Conformance
  url: conformance/cinapse-conformance.yml
- group: agent
  href: https://artifacts.apis.io/cinapse/llms/cinapse-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/cinapse-llms.txt
- group: other
  href: https://artifacts.apis.io/cinapse/hosts/cinapse-hosts.yml
  title: ''
  type: Hosts
  url: hosts/cinapse-hosts.yml
- group: other
  href: https://artifacts.apis.io/cinapse/vendors/cinapse-vendors.yml
  title: ''
  type: Vendors
  url: vendors/cinapse-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://cinapse.io/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://cinapse.io/privacy-policy
- group: commercial
  title: ''
  type: Pricing
  url: https://www.cinapse.io/pricing
- group: start
  title: ''
  type: Login
  url: https://app.cinapse.io/login
- group: start
  title: ''
  type: GettingStarted
  url: https://help.cinapse.io/article/how-do-i-book-a-demo-or-onboarding-call-with-cinapse-7s5bsvxutm6f7nn1c8kldr5r
- group: docs
  title: ''
  type: Documentation
  url: https://help.cinapse.io/
- group: auth
  href: https://artifacts.apis.io/cinapse/security/cinapse-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/cinapse-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/cinapse/security/cinapse-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/cinapse-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://cinapse.io
coverage:
  checked: '2026-12-14'
  detail: No OpenAPI or other machine‑readable contract found despite probing common spec URLs.
  evidence:
  - status: 530
    url: https://api.cinapse.io/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-13'
description: Cinapse provides a collaborative film and TV scheduling platform that streamlines production planning for movies, television series, commercials, music videos, and more. Trusted by assistant directors and production managers from industry bodies such as the DGA, DGC, AD Guild UK, and AIARSE, it offers tools for crew coordination, calendar management, and resource allocation, helping teams stay organized and meet deadlines efficiently. The service is built for the entertainment industry and integrates with existing workflows to improve communication and reduce scheduling conflicts.
image: https://cdn.prod.website-files.com/683460a42eed8e76f173ad99/6846fe9cf894276e5e0797fa_og-cover.jpg
layout: provider
modified: '2026-12-13'
name: Cinapse
nav: Providers
network: true
overview: 'Cinapse is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Film, TV, Scheduling, Production, and Collaboration.


  Cinapse''s developer surface includes pricing, getting-started guide, documentation, and 12 more developer resources.'
plans:
- name: Cinapse Plans Pricing
  plan_count: 8
  slug: cinapse-plans-pricing
random_paper: 19
score:
  band: thin
  composite: 27.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.04
      facet: regulatory
      mean: 15.1
      score: 28.7
      weight: 0.15
    base: 25.48
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 27.52
  coverage:
    artifact_dirs: 10
    catalog_earned: 39.0
    catalog_earned_first_party: 12.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 20.9
    discoverability: 55.4
    operational_transparency: 9.5
  previous_composite: 27.5
  provenance:
    conformance: first-party
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 28.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Cinapse Domain Security
  slug: cinapse-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Cinapse Vulnerability Disclosure
  slug: cinapse-vulnerability-disclosure
  summary_line: no policy recorded
slug: cinapse
tags:
- Film
- TV
- Scheduling
- Production
- Collaboration
- Company
website: https://cinapse.io
---
