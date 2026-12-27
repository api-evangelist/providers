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
- description: API documentation is publicly available but no machine‑readable contract (OpenAPI/GraphQL/AsyncAPI) could be found.
  name: GMV Chargeback & Dispute Ops MCP (Offline) API
  slug: gmv-chargeback-dispute-ops-mcp-offline-api
artifact_total: 2
common:
- group: operate
  href: https://artifacts.apis.io/gmv-dev/changelog/gmv-dev-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/gmv-dev-changelog.yml
- group: agent
  href: https://artifacts.apis.io/gmv-dev/llms/gmv-dev-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/gmv-dev-llms.txt
- group: other
  href: https://artifacts.apis.io/gmv-dev/hosts/gmv-dev-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/gmv-dev-hosts.yml
- group: other
  href: https://artifacts.apis.io/gmv-dev/vendors/gmv-dev-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/gmv-dev-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://gmv.dev/terms
- group: operate
  title: ''
  type: Support
  url: https://gmv.dev/categories/support
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://gmv.dev/privacy
- group: operate
  title: ''
  type: ChangeLog
  url: https://gmv.dev/changelog
- group: auth
  href: https://artifacts.apis.io/gmv-dev/security/gmv-dev-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/gmv-dev-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://gmv.dev/
coverage:
  detail: API documentation is publicly available but no machine‑readable contract was found.
  evidence:
  - status: 200
    url: https://gmv.dev/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-24'
description: GMV Chargeback & Dispute Ops MCP (Offline) provides a platform for managing chargebacks and dispute operations in e‑commerce. It aggregates verified AI tools, autonomous agent skills, and MCP servers, offering merchants a centralized hub to handle payment disputes, automate resolution workflows, and integrate with e‑commerce platforms. The service emphasizes compliance, transparency, and streamlined dispute management, helping businesses reduce chargeback costs and improve customer satisfaction.
image: https://gmv.dev/og-default.png
layout: provider
modified: '2026-12-24'
name: GMV Chargeback & Dispute Ops MCP (Offline)
nav: Providers
network: true
overview: 'GMV Chargeback & Dispute Ops MCP (Offline) is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Payments, Dispute Management, E-Commerce, and AI Tools.


  GMV Chargeback & Dispute Ops MCP (Offline)''s developer surface includes changelog, support, and 8 more developer resources.'
random_paper: 14
score:
  band: minimal
  composite: 11.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.6
      facet: regulatory
      mean: 19.5
      score: 8.8
      weight: 0.15
    base: 12.63
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.02
  coverage:
    artifact_dirs: 8
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 4.7
    discoverability: 64.3
    operational_transparency: 14.3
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
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 8.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: GMV Chargeback & Dispute Ops MCP (Offline) Domain Security
  slug: gmv-dev-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: gmv-dev
tags:
- Company
- Payments
- Dispute Management
- E-Commerce
- AI Tools
website: https://gmv.dev/
---
