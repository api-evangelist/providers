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
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 18.3
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Persistent memory for AI tools, providing a unified memory layer across models.
  name: Stompy AI
  slug: stompy-ai
artifact_total: 2
common:
- group: other
  href: https://artifacts.apis.io/stompy-ai/vendors/stompy-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/stompy-ai-vendors.yml
- group: agent
  href: https://artifacts.apis.io/stompy-ai/llms/stompy-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/stompy-ai-llms.txt
- group: agent
  href: https://artifacts.apis.io/stompy-ai/well-known/stompy-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/stompy-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/stompy-ai/hosts/stompy-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/stompy-ai-hosts.yml
- group: auth
  href: https://artifacts.apis.io/stompy-ai/security/stompy-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/stompy-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://stompy.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://www.stompy.ai/
- group: docs
  title: ''
  type: APIReference
  url: https://www.stompy.ai/
- group: start
  title: ''
  type: GettingStarted
  url: https://www.stompy.ai/
- group: operate
  title: ''
  type: Support
  url: https://www.stompy.ai/troubleshooting
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.stompy.ai/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.stompy.ai/terms
coverage:
  checked: '2026-11-26'
  detail: No OpenAPI, AsyncAPI, GraphQL, gRPC, or WSDL files were found on any discovered host.
  evidence:
  - status: 404
    url: https://api.stompy.ai/openapi.json
  - status: 404
    url: https://www.stompy.ai/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-26'
description: Stompy provides persistent memory for AI tools, enabling users to save and retrieve context across sessions, models, and devices. It integrates with popular AI assistants like Claude, ChatGPT, Gemini, and tools such as Cursor and Codex, offering API, CLI, and MCP connections. The platform emphasizes portability, security, and collaborative features, with tiered pricing for personal and team use.
image: https://www.stompy.ai/img/og-image.png
layout: provider
modified: '2026-11-26'
name: Stompy
nav: Providers
network: true
overview: 'Stompy is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Memory, Productivity, Collaboration, and Software-as-a-Service.


  Stompy''s developer surface includes documentation, API reference, getting-started guide, support, and 8 more developer resources.'
random_paper: 11
score:
  band: emerging
  composite: 16.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.15
      facet: regulatory
      mean: 15.1
      score: 14.1
      weight: 0.15
    base: 16.35
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 16.2
  coverage:
    artifact_dirs: 8
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 32.6
    discoverability: 64.3
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 16.2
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
security:
- kind: domain-security
  name: Stompy Domain Security
  slug: stompy-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: stompy-ai
tags:
- Artificial Intelligence
- Memory
- Productivity
- Collaboration
- Software-as-a-Service
website: https://stompy.ai/
---
