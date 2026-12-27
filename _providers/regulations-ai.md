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
- description: Provides programmatic access to regulations data and AI regulatory information.
  name: Regulations AI API
  slug: regulations-ai-api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/regulations-ai/llms/regulations-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/regulations-ai-llms.txt
- group: other
  href: https://artifacts.apis.io/regulations-ai/hosts/regulations-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/regulations-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/regulations-ai/vendors/regulations-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/regulations-ai-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://regulations.ai/terms
- group: start
  title: ''
  type: Sandbox
  url: https://regulations.ai/glossary/sandbox
- group: operate
  title: ''
  type: Roadmap
  url: https://regulations.ai/glossary/roadmap
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://regulations.ai/privacy
- group: company
  title: ''
  type: Newsroom
  url: https://regulations.ai/news
- group: docs
  title: ''
  type: Documentation
  url: https://regulations.ai/governance/documentation
- group: start
  title: ''
  type: DeveloperPortal
  url: https://regulations.ai/glossary/developer
- group: auth
  href: https://artifacts.apis.io/regulations-ai/security/regulations-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/regulations-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://regulations.ai/
coverage:
  checked: '2026-11-23'
  detail: Developer portal https://regulations.ai/glossary/developer returns 403, blocking access to API docs.
  evidence:
  - status: 403
    url: https://regulations.ai/glossary/developer
  reason: auth-required
  state: gated
created: '2026-11-22'
description: Regulations.ai is a platform that aggregates and presents AI regulation information from around the world. It provides a searchable tracker of over 1,100 AI laws across 109 countries, offering detailed breakdowns, summaries, and resources to help organizations understand compliance requirements. The site includes governance documentation, policy analysis, and tools for tracking regulatory changes, aiming to support responsible AI deployment and policy research.
layout: provider
modified: '2026-11-22'
name: Regulations.ai
nav: Providers
network: true
overview: 'Regulations.ai is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include AIRegulation, Legal Compliance, Governance, and Research.


  Regulations.ai''s developer surface includes sandbox, documentation, and 10 more developer resources.'
random_paper: 4
score:
  band: emerging
  composite: 13.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.83
      facet: regulatory
      mean: 15.1
      score: 9.6
      weight: 0.15
    base: 14.5
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.68
  coverage:
    artifact_dirs: 7
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 25.6
    discoverability: 53.6
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 13.7
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 9.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Regulations.ai Domain Security
  slug: regulations-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: regulations-ai
tags:
- AIRegulation
- Legal Compliance
- Governance
- Research
website: https://regulations.ai/
---
