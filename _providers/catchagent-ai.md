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
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 19.4
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Catch provides AI‑powered admin assistance via its API. Documentation is not publicly machine‑readable.
  name: Catch API
  slug: catch-api
artifact_total: 3
common:
- group: auth
  title: ''
  type: Compliance
  url: https://www.catchagent.ai/security
- group: agent
  href: https://artifacts.apis.io/catchagent-ai/llms/catchagent-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/catchagent-ai-llms.txt
- group: agent
  href: https://artifacts.apis.io/catchagent-ai/well-known/catchagent-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/catchagent-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/catchagent-ai/hosts/catchagent-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/catchagent-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/catchagent-ai/vendors/catchagent-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/catchagent-ai-vendors.yml
- group: auth
  title: ''
  type: Security
  url: https://www.catchagent.ai/security
- group: company
  title: ''
  type: Blog
  url: https://www.catchagent.ai/blog
- group: auth
  href: https://artifacts.apis.io/catchagent-ai/security/catchagent-ai-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/catchagent-ai-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/catchagent-ai/security/catchagent-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/catchagent-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://catchagent.ai
coverage:
  checked: '2026-12-14'
  detail: Provider's documentation pages are JavaScript‑rendered and no machine‑readable spec was found on the API host (the OpenAPI file appears unrelated).
  evidence:
  - status: 200
    url: https://api.catchagent.ai/openapi.json
  reason: js-rendered-docs
  state: unreadable
created: '2026-12-13'
description: Catch is an AI‑powered admin assistant that automates scheduling, email handling, phone calls, and calendar management. By streamlining routine office tasks, Catch helps teams move from swamped to sorted in seconds, improving productivity and reducing manual overhead for businesses of all sizes.
image: https://www.catchagent.ai/og-image.png
layout: provider
modified: '2026-12-13'
name: Catch
nav: Providers
network: true
overview: 'Catch is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Admin, Automation, and Scheduling.


  Catch''s developer surface includes engineering blog and 9 more developer resources.'
random_paper: 9
score:
  band: emerging
  composite: 11.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.71
      facet: regulatory
      mean: 15.1
      score: 19.8
      weight: 0.15
    base: 10.69
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.39
  coverage:
    artifact_dirs: 8
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 12.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 64.3
    operational_transparency: 9.5
  previous_composite: 11.4
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 19.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Catch Domain Security
  slug: catchagent-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: trust-center
  name: Catch Trust Center
  slug: catchagent-ai-trust-center
  summary_line: SOC 2
slug: catchagent-ai
tags:
- Company
- Artificial Intelligence
- Admin
- Automation
- Scheduling
- Productivity
website: https://catchagent.ai
---
