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
- description: Read‑only remote MCP server for current, source‑linked class‑action settlement research. No authentication required.
  name: Redra API
  slug: redra-api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/redra-ai/llms/redra-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/redra-ai-llms.txt
- group: other
  href: https://artifacts.apis.io/redra-ai/hosts/redra-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/redra-ai-hosts.yml
- group: auth
  href: https://artifacts.apis.io/redra-ai/security/redra-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/redra-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://redra.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://redra.ai/docs
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://redra.ai/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://redra.ai/terms
- group: operate
  title: ''
  type: Support
  url: https://redra.ai/support
created: '2026-11-22'
description: Redra provides an AI-powered platform that searches current class-action settlements, helping users discover money they might otherwise miss. By integrating with AI assistants, Redra enables seamless queries about settlement eligibility and automates claim processes, aiming to increase access to compensation for affected individuals.
image: https://redra.ai/og-v5.png
layout: provider
modified: '2026-11-22'
name: Redra
nav: Providers
network: true
overview: 'Redra is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Finance, Legal Tech, Settlement, and Company.


  Redra''s developer surface includes documentation, support, and 6 more developer resources.'
random_paper: 13
score:
  band: emerging
  composite: 11.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.23
      facet: regulatory
      mean: 15.1
      score: 6.9
      weight: 0.15
    base: 12.63
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.4
  coverage:
    artifact_dirs: 11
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
    developer_ergonomics: 14.0
    discoverability: 64.3
    operational_transparency: 0.0
  previous_composite: 11.4
  provenance:
    conformance: unknown
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 6.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Redra Domain Security
  slug: redra-ai-domain-security
  summary_line: TLSv1.3
slug: redra-ai
tags:
- Artificial Intelligence
- Finance
- Legal Tech
- Settlement
- Company
website: https://redra.ai/
---
