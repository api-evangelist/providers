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
api_count: 1
apis:
- description: Turnale API provides endpoints for tournament management, player handling, and game formats as documented.
  name: Turnale API
  slug: turnale-api
artifact_total: 2
common:
- group: design
  href: https://artifacts.apis.io/turnale-app/conformance/turnale-app-conformance.yml
  title: ''
  type: Conformance
  url: conformance/turnale-app-conformance.yml
- group: agent
  href: https://artifacts.apis.io/turnale-app/llms/turnale-app-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/turnale-app-llms.txt
- group: other
  href: https://artifacts.apis.io/turnale-app/hosts/turnale-app-hosts.yml
  title: ''
  type: Hosts
  url: hosts/turnale-app-hosts.yml
- group: other
  href: https://artifacts.apis.io/turnale-app/vendors/turnale-app-vendors.yml
  title: ''
  type: Vendors
  url: vendors/turnale-app-vendors.yml
- group: auth
  href: https://artifacts.apis.io/turnale-app/security/turnale-app-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/turnale-app-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.turnale.app/
- group: docs
  title: ''
  type: Documentation
  url: https://www.turnale.app/docs
- group: docs
  title: ''
  type: APIReference
  url: https://www.turnale.app/docs
- group: start
  title: ''
  type: GettingStarted
  url: https://www.turnale.app/organise
- group: operate
  title: ''
  type: Support
  url: https://www.turnale.app/support
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.turnale.app/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.turnale.app/terms
- group: agent
  title: ''
  type: llms.txt
  url: https://www.turnale.app/llms.txt
coverage:
  checked: '2026-11-27'
  detail: No OpenAPI or other machine‑readable contract was found despite public documentation.
  evidence:
  - status: 0
    url: https://api.turnale.app/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-27'
description: Turnale provides AI‑powered tournament management for sports and games. Leveraging large language models like Claude and ChatGPT, it automates match‑making, scheduling, player sign‑up, and live standings. Users can create tournaments via a chat interface, share links with participants, and receive AI‑driven assistance throughout the event. The platform supports multiple sports such as tennis, padel, pickleball, badminton, squash, and table tennis, offering free tiers for small events and secure data handling with a 90‑day message retention policy.
layout: provider
modified: '2026-11-27'
name: Turnale
nav: Providers
network: true
overview: 'Turnale is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Sports, Tournament, Management, and Automation.


  Turnale''s developer surface includes documentation, API reference, getting-started guide, support, and 9 more developer resources.'
random_paper: 9
score:
  band: emerging
  composite: 17.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.27
      facet: regulatory
      mean: 15.1
      score: 13.3
      weight: 0.15
    base: 18.17
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 17.9
  coverage:
    artifact_dirs: 10
    catalog_earned: 30.0
    catalog_earned_first_party: 0.0
    catalog_gap: 85.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 32.6
    discoverability: 60.7
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 17.9
  provenance:
    conformance: first-party
    mcp: unknown
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 13.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Turnale Domain Security
  slug: turnale-app-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC
slug: turnale-app
tags:
- Artificial Intelligence
- Sports
- Tournament
- Management
- Automation
website: https://www.turnale.app/
---
