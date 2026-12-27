---
access_model:
  confidence: low
  label: Open access
  onboarding: open
  pricing: unknown
  public: true
  source:
  - security
  trial: false
  try_now: false
agent_readiness:
  band: human-only
  dimensions:
    agent_card: flavored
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
  score: 1.4
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: agent
  href: https://artifacts.apis.io/john11-app/llms/john11-app-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/john11-app-llms.txt
- group: other
  href: https://artifacts.apis.io/john11-app/a2a/john11-app-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/john11-app-a2a.yml
- group: other
  href: https://artifacts.apis.io/john11-app/hosts/john11-app-hosts.yml
  title: ''
  type: Hosts
  url: hosts/john11-app-hosts.yml
- group: other
  href: https://artifacts.apis.io/john11-app/vendors/john11-app-vendors.yml
  title: ''
  type: Vendors
  url: vendors/john11-app-vendors.yml
- group: auth
  href: https://artifacts.apis.io/john11-app/security/john11-app-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/john11-app-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://john11.app/
- group: company
  title: ''
  type: About
  url: https://john11.app/about
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://john11.app/privacy
- group: other
  title: ''
  type: AppStore
  url: https://apps.apple.com/app/id6795276365?pt=129228795&ct=site_home&mt=8
coverage:
  checked: '2026-11-13'
  detail: No OpenAPI, AsyncAPI, GraphQL, or other machine-readable contract was found on the provider's API host.
  evidence:
  - status: 0
    url: https://api.john11.app/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-13'
description: John 11 App provides a minimalist Bible reading application for iPhone, allowing users to explore Scripture connections both linearly and laterally. The app offers offline access, no ads, no accounts, and respects privacy by collecting only anonymous usage analytics. It presents verses with contextual links, enabling readers to discover relationships across the biblical text, enhancing study and personal reflection.
layout: provider
modified: '2026-11-13'
name: John 11 App
nav: Providers
network: true
overview: John 11 App is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Bible, iOS, Reading, and Offline.
random_paper: 15
score:
  band: minimal
  composite: 5.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.38
      facet: regulatory
      mean: 15.1
      score: 5.9
      weight: 0.15
    base: 6.88
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 5.5
  coverage:
    artifact_dirs: 10
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 51.8
    operational_transparency: 0.0
  previous_composite: 5.5
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 5.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/john11-app/john11-app-2026-12-08T221938.png
security:
- kind: domain-security
  name: John 11 App Domain Security
  slug: john11-app-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC
slug: john11-app
tags:
- Company
- Bible
- iOS
- Reading
- Offline
website: https://john11.app/
---
