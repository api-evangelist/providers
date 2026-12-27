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
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 0.0
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: agent
  href: https://artifacts.apis.io/reforged-labs/llms/reforged-labs-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/reforged-labs-llms.txt
- group: other
  href: https://artifacts.apis.io/reforged-labs/a2a/reforged-labs-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/reforged-labs-a2a.yml
- group: agent
  href: https://artifacts.apis.io/reforged-labs/well-known/reforged-labs-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/reforged-labs-well-known.yml
- group: other
  href: https://artifacts.apis.io/reforged-labs/hosts/reforged-labs-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/reforged-labs-hosts.yml
- group: other
  href: https://artifacts.apis.io/reforged-labs/vendors/reforged-labs-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/reforged-labs-vendors.yml
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.reforgedlabs.com/getting-started/audience
- group: docs
  title: ''
  type: APIReference
  url: https://docs.reforgedlabs.com/llms.txt
- group: auth
  href: https://artifacts.apis.io/reforged-labs/security/reforged-labs-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/reforged-labs-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://reforgedlabs.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.reforgedlabs.com/
- group: operate
  title: ''
  type: ChangeLog
  url: https://docs.reforgedlabs.com/whats-new
- group: operate
  title: ''
  type: Support
  url: https://docs.reforgedlabs.com/support/contact
coverage:
  checked: '2026-12-23'
  detail: reforgedlabs.com now serves a closure notice saying services were shut down in July 2026, and the only contract on the surviving Boa docs site (docs.reforgedlabs.com/api-reference/openapi.json) is the unmodified Mintlify "OpenAPI Plant Store" template pointing at sandbox.mintlify.com, not a Reforged Labs API.
  evidence:
  - status: 200
    url: https://reforgedlabs.com/
  - status: 200
    url: https://docs.reforgedlabs.com/api-reference/openapi.json
  - status: 0
    url: https://app.reforgedlabs.com/
  reason: defunct
  state: none
created: '2026-12-23'
description: 'Reforged Labs was a Y Combinator-backed company that built AI creative tools for mobile game studios, including Boa, an assistant for creative directors, performance marketers and creative producers to analyse ad creative, generate briefs and reports, and forecast trends. The company announced on its website that it has closed: its services were shut down in July 2026 and all billing has stopped. Its Boa documentation site remains online.'
layout: provider
modified: '2026-12-23'
name: Reforged Labs
nav: Providers
network: true
overview: 'Reforged Labs is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Advertising, Creative Analytics, and Mobile Games.


  Reforged Labs'' developer surface includes getting-started guide, API reference, documentation, changelog, support, and 7 more developer resources.'
random_paper: 29
score:
  band: minimal
  composite: 0.0
  coverage:
    artifact_dirs: 7
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 0.0
    operational_transparency: 0.0
  lifecycle: defunct
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 2.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Reforged Labs Domain Security
  slug: reforged-labs-domain-security
  summary_line: TLSv1.3 · DMARC
slug: reforged-labs
tags:
- Company
- Artificial Intelligence
- Advertising
- Creative Analytics
- Mobile Games
- Marketing
- Defunct
website: https://reforgedlabs.com/
---
