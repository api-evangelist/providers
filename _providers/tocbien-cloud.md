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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 18.3
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: agent
  href: https://artifacts.apis.io/tocbien-cloud/llms/tocbien-cloud-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/tocbien-cloud-llms.txt
- group: agent
  href: https://artifacts.apis.io/tocbien-cloud/well-known/tocbien-cloud-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/tocbien-cloud-well-known.yml
- group: other
  href: https://artifacts.apis.io/tocbien-cloud/hosts/tocbien-cloud-hosts.yml
  title: ''
  type: Hosts
  url: hosts/tocbien-cloud-hosts.yml
- group: other
  href: https://artifacts.apis.io/tocbien-cloud/vendors/tocbien-cloud-vendors.yml
  title: ''
  type: Vendors
  url: vendors/tocbien-cloud-vendors.yml
- group: start
  title: ''
  type: Sandbox
  url: https://tocbien.cloud/console
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://tocbien.cloud/privacy/
- group: start
  title: ''
  type: Login
  url: https://tocbien.cloud/login
- group: auth
  href: https://artifacts.apis.io/tocbien-cloud/security/tocbien-cloud-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/tocbien-cloud-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://tocbien.cloud/
coverage:
  checked: '2026-11-26'
  detail: No OpenAPI, AsyncAPI, GraphQL, or other machine‑readable contract was found at the provider's API host.
  evidence:
  - status: error
    url: https://api.tocbien.cloud/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-26'
description: Tốc Biến is a cloud platform targeting developers who want to quickly deploy AI‑enhanced web and application code. It offers a Vibe Cloud service where users receive a unique connection code, can upload code, and run it on dedicated servers with AI‑assisted editing tools. The platform integrates popular development environments such as VS Code, Node.js, Python/FastAPI, and Docker, and provides a marketplace of sample libraries, pricing plans, and MLOps features. Users can manage connections via the MCP portal and benefit from AI‑driven code generation and modification directly within their preferred tools.
image: https://tocbien.cloud/img/vibe-host/social.png?v=4
layout: provider
modified: '2026-11-26'
name: Tốc Biến
nav: Providers
network: true
overview: 'Tốc Biến is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Cloud, Artificial Intelligence, Development, Platform, and Vibe.


  Tốc Biến''s developer surface includes sandbox and 8 more developer resources.'
random_paper: 0
score:
  band: minimal
  composite: 10.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.51
      facet: regulatory
      mean: 15.1
      score: 11.7
      weight: 0.15
    base: 10.76
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.25
  coverage:
    artifact_dirs: 8
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 19.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 10.3
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 11.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Tốc Biến Domain Security
  slug: tocbien-cloud-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: tocbien-cloud
tags:
- Cloud
- Artificial Intelligence
- Development
- Platform
- Vibe
website: https://tocbien.cloud/
---
