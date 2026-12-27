---
access_model:
  confidence: low
  label: Self-serve signup
  onboarding: self-serve
  pricing: unknown
  public: false
  source:
  - authentication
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
    well_known_catalog: false
  schema_version: '0.2'
  score: 0.0
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 3
common:
- group: auth
  href: https://artifacts.apis.io/webhound/authentication/webhound-authentication.yml
  title: ''
  type: Authentication
  url: authentication/webhound-authentication.yml
- group: auth
  href: https://artifacts.apis.io/webhound/scopes/webhound-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/webhound-scopes.yml
- group: agent
  href: https://artifacts.apis.io/webhound/well-known/webhound-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/webhound-well-known.yml
- group: other
  href: https://artifacts.apis.io/webhound/hosts/webhound-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/webhound-hosts.yml
- group: other
  href: https://artifacts.apis.io/webhound/vendors/webhound-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/webhound-vendors.yml
- group: auth
  href: https://artifacts.apis.io/webhound/security/webhound-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/webhound-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://webhound.ai
coverage:
  checked: '2026-12-24'
  detail: Y Combinator lists Webhound (S23) as Inactive and every path on webhound.ai and www.webhound.ai answers HTTP 402 with a Vercel DEPLOYMENT_DISABLED body, so no docs, contract or developer surface remains.
  evidence:
  - status: 402
    url: https://webhound.ai
  - status: 402
    url: https://www.webhound.ai
  - status: 402
    url: https://webhound.ai/llms.txt
  - status: 200
    url: https://www.ycombinator.com/companies/webhound
  reason: defunct
  state: none
created: '2026-12-24'
description: Webhound was a Y Combinator Summer 2023 company in San Francisco that built long-horizon AI research agents, described on its Y Combinator listing as agents that 'scale quality with time and budget' and produce either structured datasets or fully cited research reports. Y Combinator now lists the company as Inactive, and its website webhound.ai returns a Vercel DEPLOYMENT_DISABLED page, so no public API, documentation or developer program is reachable.
layout: provider
modified: '2026-12-24'
name: Webhound
nav: Providers
network: true
overview: 'Webhound is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Research Agents, Generative AI, and Search.


  Webhound''s developer surface includes authentication and 6 more developer resources.'
random_paper: 20
scopes:
- name: Webhound Scopes
  scope_count: 2
  slug: webhound-scopes
  summary_line: 2 scopes
score:
  band: minimal
  composite: 0.0
  coverage:
    artifact_dirs: 8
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
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 14.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Webhound Authentication
  slug: webhound-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Webhound Domain Security
  slug: webhound-domain-security
  summary_line: TLSv1.3 · DMARC
slug: webhound
tags:
- Company
- Artificial Intelligence
- Research Agents
- Generative AI
- Search
- Defunct
website: https://webhound.ai
---
