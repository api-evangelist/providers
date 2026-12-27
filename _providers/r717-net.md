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
- group: other
  href: https://artifacts.apis.io/r717-net/hosts/r717-net-hosts.yml
  title: ''
  type: Hosts
  url: hosts/r717-net-hosts.yml
- group: start
  title: ''
  type: Login
  url: https://epsm.r717.net/index.php/auth/login
- group: auth
  href: https://artifacts.apis.io/r717-net/security/r717-net-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/r717-net-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://epsm.r717.net/
- group: docs
  title: ''
  type: Documentation
  url: https://epsm.r717.net/docs
- group: docs
  title: ''
  type: APIReference
  url: https://epsm.r717.net/api
- group: operate
  title: ''
  type: Support
  url: https://epsm.r717.net/support
- group: company
  title: ''
  type: Blog
  url: https://epsm.r717.net/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://epsm.r717.net/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://epsm.r717.net/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://epsm.r717.net/privacy
coverage:
  checked: '2026-11-09'
  detail: No OpenAPI, AsyncAPI, GraphQL, gRPC, or WSDL contracts were discoverable despite public documentation pages.
  evidence:
  - status: 200
    url: https://epsm.r717.net/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-09'
description: ePSM provides Process Safety Management (PSM) software for online service and maintenance, offering tools for Process Safety Information, Compliance Audits, Incident Investigation, Management of Change, Employee Training, Emergency Planning, Contractor Safety and more. The platform helps organizations ensure safety compliance and operational excellence across industrial processes.
image: https://epsm.r717.net/favicon-32x32.png?v=m2dbvpxzsad
layout: provider
modified: '2026-11-09'
name: ePSM
nav: Providers
network: true
overview: 'ePSM is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Process Safety, Software, Compliance, and Industrial.


  ePSM''s developer surface includes documentation, API reference, support, engineering blog, pricing, and 6 more developer resources.'
random_paper: 5
score:
  band: minimal
  composite: 5.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.93
      facet: regulatory
      mean: 15.1
      score: 2.2
      weight: 0.15
    base: 6.94
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 5.01
  coverage:
    artifact_dirs: 8
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 10.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 48.2
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 5.0
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 2.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: ePSM Domain Security
  slug: r717-net-domain-security
  summary_line: TLSv1.3 · DMARC
slug: r717-net
tags:
- Company
- Process Safety
- Software
- Compliance
- Industrial
website: https://epsm.r717.net/
---
