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
  href: https://artifacts.apis.io/promptoctopus/hosts/promptoctopus-hosts.yml
  title: ''
  type: Hosts
  url: hosts/promptoctopus-hosts.yml
- group: other
  href: https://artifacts.apis.io/promptoctopus/vendors/promptoctopus-vendors.yml
  title: ''
  type: Vendors
  url: vendors/promptoctopus-vendors.yml
- group: auth
  href: https://artifacts.apis.io/promptoctopus/security/promptoctopus-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/promptoctopus-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://promptoctopus.com/
coverage:
  checked: '2026-10-18'
  detail: No OpenAPI, AsyncAPI, GraphQL, or other machine‑readable contract was found at the API host.
  evidence:
  - status: 0
    url: https://api.promptoctopus.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-10-18'
description: Prompt Octopus provides side‑by‑side prompt engineering tools, offering a VS Code extension and web interface to compare LLM responses across 40+ models. Engineers can run evaluations, save preferences, and integrate their own API keys for free, with optional paid upgrades for extended usage. The platform highlights prompts, supports multiple providers like OpenAI, Anthropic, Mistral, and more, and showcases customer logos such as Microsoft Teams and Blockchain Disruption Innovation Co.
layout: provider
modified: '2026-10-18'
name: Prompt Octopus
nav: Providers
network: true
overview: Prompt Octopus is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Prompt Engineering, Developer Tools, and LLM Evaluation.
random_paper: 15
score:
  band: minimal
  composite: 2.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.11
      facet: regulatory
      mean: 15.1
      score: 1.0
      weight: 0.15
    base: 4.46
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 2.35
  coverage:
    artifact_dirs: 7
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 44.6
    operational_transparency: 0.0
  previous_composite: 2.3
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 1.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/promptoctopus/promptoctopus-2026-11-03T141608.png
security:
- kind: domain-security
  name: Prompt Octopus Domain Security
  slug: promptoctopus-domain-security
  summary_line: TLSv1.3 · HSTS
slug: promptoctopus
tags:
- Company
- Artificial Intelligence
- Prompt Engineering
- Developer Tools
- LLM Evaluation
website: https://promptoctopus.com/
---
