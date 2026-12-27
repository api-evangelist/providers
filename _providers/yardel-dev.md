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
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 14.8
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Yardel provides a secure cloud platform for AI‑generated presentations, dashboards, and reports with granular sharing controls.
  name: Yardel API
  slug: yardel-api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/yardel-dev/llms/yardel-dev-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/yardel-dev-llms.txt
- group: agent
  href: https://artifacts.apis.io/yardel-dev/well-known/yardel-dev-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/yardel-dev-well-known.yml
- group: other
  href: https://artifacts.apis.io/yardel-dev/hosts/yardel-dev-hosts.yml
  title: ''
  type: Hosts
  url: hosts/yardel-dev-hosts.yml
- group: other
  href: https://artifacts.apis.io/yardel-dev/vendors/yardel-dev-vendors.yml
  title: ''
  type: Vendors
  url: vendors/yardel-dev-vendors.yml
- group: auth
  href: https://artifacts.apis.io/yardel-dev/security/yardel-dev-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/yardel-dev-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://yardel.dev/
- group: docs
  title: ''
  type: Documentation
  url: https://yardel.dev/docs
- group: docs
  title: ''
  type: APIReference
  url: https://app.yardel.dev/apps
- group: start
  title: ''
  type: GettingStarted
  url: https://yardel.dev/docs
- group: operate
  title: ''
  type: Support
  url: https://yardel.dev/agents
- group: commercial
  title: ''
  type: TermsOfService
  url: https://yardel.dev/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://yardel.dev/privacy
coverage:
  checked: '2026-11-29'
  detail: Documentation is available but no OpenAPI, AsyncAPI, GraphQL, gRPC, or WSDL contract could be found.
  evidence:
  - status: 200
    url: https://yardel.dev/docs
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-28'
description: Yardel provides a secure cloud platform for small software teams to create, share, and manage AI‑generated presentations, dashboards, and reports. Users can deploy private pages, control access, and integrate with agents like Claude, ChatGPT, and Codex. The service emphasizes privacy, granular sharing controls, and audit‑ready logs, targeting collaborative AI‑assisted workflows.
image: https://yardel.dev/og.png?v=2
layout: provider
modified: '2026-11-28'
name: Yardel
nav: Providers
network: true
overview: 'Yardel is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Collaboration, Privacy, and Secure Cloud.


  Yardel''s developer surface includes documentation, API reference, getting-started guide, support, and 8 more developer resources.'
random_paper: 5
score:
  band: emerging
  composite: 16.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.15
      facet: regulatory
      mean: 15.1
      score: 14.1
      weight: 0.15
    base: 16.35
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 16.2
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
    developer_ergonomics: 32.6
    discoverability: 64.3
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 16.2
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
security:
- kind: domain-security
  name: Yardel Domain Security
  slug: yardel-dev-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: yardel-dev
tags:
- Company
- Artificial Intelligence
- Collaboration
- Privacy
- Secure Cloud
website: https://yardel.dev/
---
