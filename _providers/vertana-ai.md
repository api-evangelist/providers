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
- description: Vertana AI provides AI-powered email assistance and other services. API details are not publicly documented.
  name: Vertana AI API
  slug: vertana-ai-api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/vertana-ai/llms/vertica-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/vertica-ai-llms.txt
- group: agent
  href: https://artifacts.apis.io/vertana-ai/llms/vertana-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/vertana-ai-llms.txt
- group: other
  href: https://artifacts.apis.io/vertana-ai/hosts/vertana-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/vertana-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/vertana-ai/vendors/vertana-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/vertana-ai-vendors.yml
- group: auth
  href: https://artifacts.apis.io/vertana-ai/security/vertana-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/vertana-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://vertana.ai/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://vertana.ai/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://vertana.ai/privacy
created: '2026-11-27'
description: Vertana AI provides an AI business agent called JB that handles marketing and operations tasks for small businesses. The service reviews and fixes Google listings, website content, reviews, and booking systems, and integrates with existing tools via a custom MCP. Plans start at $500 per month and are month‑to‑month, with additional tiers for growth and Google Ads management.
image: https://vertana.ai/opengraph-image
layout: provider
modified: '2026-11-27'
name: Vertana AI
nav: Providers
network: true
overview: Vertana AI is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include AI Agents, Marketing, SEO, Booking, and Small Business.
random_paper: 0
score:
  band: minimal
  composite: 9.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.66
      facet: regulatory
      mean: 15.1
      score: 10.7
      weight: 0.15
    base: 9.83
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.17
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
    developer_ergonomics: 0.0
    discoverability: 64.3
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 9.2
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Vertana AI Domain Security
  slug: vertana-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: vertana-ai
tags:
- AI Agents
- Marketing
- SEO
- Booking
- Small Business
website: https://vertana.ai/
---
