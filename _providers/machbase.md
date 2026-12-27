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
    agent_skills: verified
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 10.6
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Machbase provides a time‑series database and AI platform with REST, MQTT, and WebSocket interfaces as documented.
  name: Machbase API
  slug: machbase-api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/machbase/llms/machbase-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/machbase-llms.txt
- group: agent
  href: https://artifacts.apis.io/machbase/well-known/machbase-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/machbase-well-known.yml
- group: other
  href: https://artifacts.apis.io/machbase/hosts/machbase-hosts.yml
  title: ''
  type: Hosts
  url: hosts/machbase-hosts.yml
- group: other
  href: https://artifacts.apis.io/machbase/vendors/machbase-vendors.yml
  title: ''
  type: Vendors
  url: vendors/machbase-vendors.yml
- group: build
  href: https://artifacts.apis.io/machbase/packages/machbase-packages.yml
  title: ''
  type: SDKs
  url: packages/machbase-packages.yml
- group: build
  href: https://artifacts.apis.io/machbase/packages/machbase-packages.yml
  title: ''
  type: Packages
  url: packages/machbase-packages.yml
- group: operate
  title: ''
  type: ChangeLog
  url: https://docs.machbase.com/kr/neo/releases/
- group: company
  title: ''
  type: Blog
  url: https://www.machbase.com/blog
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.machbase.com/dbms/getting-started/
- group: docs
  title: ''
  type: Documentation
  url: https://doc.machbase.com/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/machbase
- group: auth
  href: https://artifacts.apis.io/machbase/security/machbase-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/machbase-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.machbase.com
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/machbase/codex-skills
coverage:
  checked: '2026-12-06'
  detail: Documentation pages exist but no machine‑readable OpenAPI, AsyncAPI, GraphQL, gRPC, or WSDL contracts were found.
  evidence:
  - status: 200
    url: https://docs.machbase.com/kr/neo/getting-started/start-stop/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-06'
description: Machbase provides a time‑series database‑based industrial AI data platform. Built on the Machbase Neo engine, it enables real‑time collection, compression, storage and analytics of massive sensor and equipment data. Users can query via SQL, visualize dashboards, and integrate with AI applications for predictive maintenance, quality improvement, and operational insights. The platform offers Docker‑based deployment, REST, MQTT, and WebSocket APIs, along with extensive documentation and SDKs for multiple languages.
image: https://static.wixstatic.com/media/4912df_b168008f7c2248e3b678bcaa024ce0d2~mv2.png/v1/fill/w_601,h_601,al_c/4912df_b168008f7c2248e3b678bcaa024ce0d2~mv2.png
layout: provider
modified: '2026-12-06'
name: Machbase
nav: Providers
network: true
overview: 'Machbase is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Time Series Database, Industrial AI, Real-Time Analytics, Docker Deployment, and MultiLanguageSDK.


  Machbase''s developer surface includes changelog, engineering blog, getting-started guide, documentation, and 10 more developer resources.'
random_paper: 20
score:
  band: emerging
  composite: 14.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.93
      facet: regulatory
      mean: 15.1
      score: 2.2
      weight: 0.15
    base: 16.2
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.27
  coverage:
    artifact_dirs: 12
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 36.5
    discoverability: 64.3
    operational_transparency: 19.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 14.3
  provenance:
    mcp: derived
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
screenshot: https://apis.io/screenshots/machbase/machbase-2026-12-08T225656.png
security:
- kind: domain-security
  name: Machbase Domain Security
  slug: machbase-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: machbase
tags:
- Time Series Database
- Industrial AI
- Real-Time Analytics
- Docker Deployment
- MultiLanguageSDK
website: https://www.machbase.com
---
