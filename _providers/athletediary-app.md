---
access_model:
  confidence: low
  label: Open access
  onboarding: open
  pricing: unknown
  public: true
  source:
  - authentication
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
    mcp_registry_listing: hosted
    mcp_server: documented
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
    well_known_catalog: true
  schema_version: '0.2'
  score: 25.6
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 3
common:
- group: agent
  href: https://artifacts.apis.io/athletediary-app/llms/athletediary-app-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/athletediary-app-llms.txt
- group: agent
  href: https://artifacts.apis.io/athletediary-app/mcp/athletediary-app-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/athletediary-app-mcp.yml
- group: agent
  href: https://artifacts.apis.io/athletediary-app/well-known/athletediary-app-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/athletediary-app-well-known.yml
- group: other
  href: https://artifacts.apis.io/athletediary-app/hosts/athletediary-app-hosts.yml
  title: ''
  type: Hosts
  url: hosts/athletediary-app-hosts.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://athletediary.app/privacy?lang=en
- group: auth
  href: https://artifacts.apis.io/athletediary-app/security/athletediary-app-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/athletediary-app-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://athletediary.app/
- group: docs
  title: ''
  type: Documentation
  url: https://athletediary.app/en/guides
- group: other
  href: https://artifacts.apis.io/athletediary-app/privacy/athletediary-app-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/athletediary-app-privacy-policy.yml
coverage:
  checked: '2026-11-02'
  detail: Public documentation exists but no machine‑readable OpenAPI, GraphQL, or AsyncAPI spec is published.
  evidence:
  - status: 200
    url: https://athletediary.app/en/guides
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-01'
description: Athlete Diary is a free workout diary with an AI coach available in Telegram and on iPhone. Users type a set like "100 8" and the AI logs the set, counts tonnage, records, and estimates 1RM, builds personalized programs, and reviews form from video. The service is free with daily caps on AI questions and video reviews. It supports multiple languages and integrates with iOS and Telegram.
image: https://athletediary.app/og/en/home.png
layout: provider
mcp_servers:
- description: Remote MCP server at athletediary.app.
  name: Athlete Diary MCP Server
  slug: athletediary-app-mcp-yml
modified: '2026-11-01'
name: Athlete Diary
nav: Providers
network: true
overview: 'Athlete Diary is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Fitness, Health, Artificial Intelligence, Telegram, and iOS.


  Athlete Diary''s developer surface includes documentation and 8 more developer resources.'
random_paper: 6
score:
  band: minimal
  composite: 9.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.51
      facet: regulatory
      mean: 12.1
      score: 8.7
      weight: 0.15
    base: 10.25
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.74
  coverage:
    artifact_dirs: 20
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 12.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 9.3
    discoverability: 58.3
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 9.7
  provenance:
    conformance: unknown
    mcp: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 8.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/athletediary-app/athletediary-app-2026-12-08T193137.png
security:
- kind: authentication
  name: Athlete Diary Authentication
  slug: athletediary-app-authentication
  summary_line: 0 schemes
- kind: domain-security
  name: Athlete Diary Domain Security
  slug: athletediary-app-domain-security
  summary_line: TLSv1.3 · DMARC
slug: athletediary-app
tags:
- Fitness
- Health
- Artificial Intelligence
- Telegram
- iOS
website: https://athletediary.app/
---
