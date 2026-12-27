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
- description: MateMCP platform API as described on the website.
  name: MateMCP API
  slug: matemcp-api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/matemcp-com/well-known/matemcp-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/matemcp-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/matemcp-com/hosts/matemcp-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/matemcp-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/matemcp-com/vendors/matemcp-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/matemcp-com-vendors.yml
- group: start
  title: ''
  type: Login
  url: https://api.matemcp.com/login
- group: auth
  href: https://artifacts.apis.io/matemcp-com/security/matemcp-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/matemcp-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://matemcp.com/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://matemcp.com/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://matemcp.com/terms
- group: operate
  title: ''
  type: Support
  url: https://matemcp.com/support
coverage:
  checked: '2026-11-18'
  detail: No OpenAPI, AsyncAPI, GraphQL, or other machine‑readable contract was found despite public docs.
  evidence:
  - status: 404
    url: https://api.matemcp.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-18'
description: MateMCP provides a platform that lets AI agents continue working when built‑in tools hit usage limits by securely connecting the AI to users' own computers and projects. It offers scoped local execution, approval‑aware actions, secret management, and audit trails, enabling controlled, auditable access to local resources while keeping the AI chat available.
image: https://matemcp.com/brand/social-card.svg
layout: provider
modified: '2026-11-18'
name: MateMCP
nav: Providers
network: true
overview: 'MateMCP is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Platform, Local Execution, Security, and Automation.


  MateMCP''s developer surface includes support and 8 more developer resources.'
random_paper: 27
score:
  band: emerging
  composite: 12.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.15
      facet: regulatory
      mean: 15.1
      score: 14.1
      weight: 0.15
    base: 12.19
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.04
  coverage:
    artifact_dirs: 8
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 4.7
    discoverability: 57.1
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 12.0
  provenance:
    mcp: derived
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
screenshot: https://apis.io/screenshots/matemcp-com/matemcp-com-2026-12-08T230323.png
security:
- kind: domain-security
  name: MateMCP Domain Security
  slug: matemcp-com-domain-security
  summary_line: TLSv1.3 · HSTS
slug: matemcp-com
tags:
- Artificial Intelligence
- Platform
- Local Execution
- Security
- Automation
website: https://matemcp.com/
---
