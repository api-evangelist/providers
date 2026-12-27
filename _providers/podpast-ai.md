---
access_model:
  confidence: low
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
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
artifact_total: 2
common:
- group: commercial
  href: https://artifacts.apis.io/podpast-ai/plans/podpast-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/podpast-ai-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/podpast-ai/llms/podpast-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/podpast-ai-llms.txt
- group: other
  href: https://artifacts.apis.io/podpast-ai/hosts/podpast-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/podpast-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/podpast-ai/vendors/podpast-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/podpast-ai-vendors.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.podpast.ai/
- group: start
  title: ''
  type: Login
  url: https://podpast.ai/login
- group: company
  title: ''
  type: Blog
  url: https://podpast.ai/blog
- group: auth
  href: https://artifacts.apis.io/podpast-ai/security/podpast-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/podpast-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://podpast.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://podpast.ai/features/semantic-search
- group: commercial
  title: ''
  type: Pricing
  url: https://podpast.ai/pricing
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://podpast.ai/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://podpast.ai/terms
- group: operate
  title: ''
  type: FAQ
  url: https://podpast.ai/faq
coverage:
  checked: '2026-11-21'
  detail: No OpenAPI, AsyncAPI, GraphQL, gRPC, or WSDL contracts were found after probing common spec endpoints on api.podpast.ai.
  evidence:
  - status: 500
    url: https://api.podpast.ai/openapi.json
  - status: 404
    url: https://api.podpast.ai/openapi.yaml
  - status: 404
    url: https://api.podpast.ai/v1/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-21'
description: PodPast.ai provides an AI‑powered knowledge vault that ingests YouTube channels and podcast RSS feeds, transcribes every episode, and makes the full corpus searchable via semantic search. Users can query their library through Claude or ChatGPT with timestamped citations, while the service stores metadata in a Supabase PostgreSQL database in the US. Free and paid plans offer varying numbers of podcasts and queries, and the platform integrates a Model Context Protocol (MCP) server for seamless AI assistant access.
image: https://podpast.ai/og-default.png
layout: provider
modified: '2026-11-21'
name: PodPast.ai
nav: Providers
network: true
overview: 'PodPast.ai is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Podcasts, Knowledge Vault, Semantic Search, and Claude Integration.


  PodPast.ai''s developer surface includes engineering blog, documentation, pricing, FAQ, and 10 more developer resources.'
plans:
- name: PodPast.ai Plans Pricing
  plan_count: 4
  slug: podpast-ai-plans-pricing
random_paper: 10
score:
  band: emerging
  composite: 21.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.76
      facet: regulatory
      mean: 15.1
      score: 10.0
      weight: 0.15
    base: 22.06
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 21.29
  coverage:
    artifact_dirs: 12
    catalog_earned: 39.0
    catalog_earned_first_party: 12.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 11.6
    discoverability: 55.4
    operational_transparency: 14.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 21.3
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: PodPast.ai Domain Security
  slug: podpast-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: podpast-ai
tags:
- Artificial Intelligence
- Podcasts
- Knowledge Vault
- Semantic Search
- Claude Integration
website: https://podpast.ai/
---
