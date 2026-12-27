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
api_count: 0
artifact_total: 1
common:
- group: other
  href: https://artifacts.apis.io/plugins-works/hosts/plugins-works-hosts.yml
  title: ''
  type: Hosts
  url: hosts/plugins-works-hosts.yml
- group: operate
  title: ''
  type: Support
  url: https://plugins.works/pipeline-pal/support
- group: auth
  href: https://artifacts.apis.io/plugins-works/security/plugins-works-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/plugins-works-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://plugins.works/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://plugins.works/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://plugins.works/terms
coverage:
  checked: '2026-11-21'
  detail: Unable to retrieve any OpenAPI, AsyncAPI, GraphQL, or other contract from the provider's API host.
  evidence:
  - status: 0
    url: https://api.plugins.works/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-21'
description: Plugins Works creates small, focused plugins that run inside ChatGPT, Grok and other AI assistants. Each plugin offers a single, well‑defined function such as a lightweight CRM (Pipeline Pal) or a job‑search assistant (Job Hunt Pal). The studio is run by Chris and operates independently of OpenAI, handling user data with privacy‑first practices and no third‑party trackers.
image: https://plugins.works/logo-512.png
layout: provider
modified: '2026-11-21'
name: Plugins Works
nav: Providers
network: true
overview: 'Plugins Works is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Plugins, ChatGPT, and Small Apps.


  Plugins Works'' developer surface includes support and 5 more developer resources.'
random_paper: 21
score:
  band: minimal
  composite: 8.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.08
      facet: regulatory
      mean: 15.1
      score: 7.9
      weight: 0.15
    base: 9.16
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.08
  coverage:
    artifact_dirs: 7
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 4.7
    discoverability: 48.2
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 8.1
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 7.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Plugins Works Domain Security
  slug: plugins-works-domain-security
  summary_line: TLSv1.3 · DMARC
slug: plugins-works
tags:
- Company
- Artificial Intelligence
- Plugins
- ChatGPT
- Small Apps
website: https://plugins.works/
---
