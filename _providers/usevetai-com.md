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
- description: VetAI provides AI-driven automation solutions; documentation is at https://usevetai.com/docs but no machine-readable contract was found.
  name: VetAI API
  slug: vetai-api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/usevetai-com/llms/usevetai-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/usevetai-com-llms.txt
- group: other
  href: https://artifacts.apis.io/usevetai-com/hosts/usevetai-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/usevetai-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/usevetai-com/vendors/usevetai-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/usevetai-com-vendors.yml
- group: auth
  href: https://artifacts.apis.io/usevetai-com/security/usevetai-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/usevetai-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://usevetai.com/
- group: commercial
  title: ''
  type: Pricing
  url: https://usevetai.com/
- group: company
  title: ''
  type: About
  url: https://usevetai.com/
- group: operate
  title: ''
  type: Contact
  url: mailto:hello@usevetai.com
coverage:
  checked: '2026-11-27'
  detail: The provider's documentation site renders content via JavaScript, preventing machine‑readable spec discovery.
  evidence:
  - status: 200
    url: https://usevetai.com/docs
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-27'
description: VetAI provides AI-driven automation solutions for mid-market companies, focusing on eliminating repetitive work in finance, support, and operations. Their platform builds custom AI agents that handle reporting packs, support ticket triage, document review, and internal knowledge queries, delivering measurable cost savings and efficiency gains. VetAI emphasizes transparent pricing, fixed‑price engagements, and client ownership of the system and data.
layout: provider
modified: '2026-11-27'
name: VetAI
nav: Providers
network: true
overview: 'VetAI is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Automation, Finance, and Support.


  VetAI''s developer surface includes pricing and 7 more developer resources.'
random_paper: 34
score:
  band: minimal
  composite: 3.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.11
      facet: regulatory
      mean: 15.1
      score: 1.0
      weight: 0.15
    base: 5.18
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 3.07
  coverage:
    artifact_dirs: 9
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
    discoverability: 51.8
    operational_transparency: 0.0
  previous_composite: 3.1
  provenance:
    mcp: unknown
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
security:
- kind: domain-security
  name: VetAI Domain Security
  slug: usevetai-com-domain-security
  summary_line: TLSv1.3 · DMARC
slug: usevetai-com
tags:
- Artificial Intelligence
- Automation
- Finance
- Support
website: https://usevetai.com/
---
