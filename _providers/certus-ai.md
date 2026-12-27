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
- description: Public API surface discovered but no machine-readable contract found.
  name: Certus AI API
  slug: certus-ai-api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/certus-ai/llms/certus-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/certus-ai-llms.txt
- group: other
  href: https://artifacts.apis.io/certus-ai/hosts/certus-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/certus-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/certus-ai/vendors/certus-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/certus-ai-vendors.yml
- group: auth
  href: https://artifacts.apis.io/certus-ai/security/certus-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/certus-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.certus-ai.com/
- group: company
  title: ''
  type: Blog
  url: https://www.certus-ai.com/blogs
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.certus-ai.com/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.certus-ai.com/terms-of-use
- group: start
  title: ''
  type: Login
  url: https://app.certus-ai.com/
coverage:
  checked: '2026-12-14'
  detail: Docs are public but no OpenAPI/AsyncAPI/GraphQL spec could be retrieved from any discovered host.
  evidence:
  - status: 200
    url: https://api.certus-ai.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-13'
description: Certus AI provides an AI voice agent for restaurants that answers phone calls, takes orders, manages reservations, and syncs the information to point‑of‑sale and reservation systems such as Toast, Square, Clover, Skytab and Aloha. The service is aimed at independent restaurants, franchises and chains that want to capture missed calls, increase upsells and reduce staff workload.
image: https://cdn.prod.website-files.com/694d1ac7dc0a1e269d102252/6a9ff2f241d07c1bd733d8c4_Link%20Preview%20(4).png
layout: provider
modified: '2026-12-13'
name: Certus AI
nav: Providers
network: true
overview: 'Certus AI is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Voice AI, Restaurant Ordering, and POS Integration.


  Certus AI''s developer surface includes engineering blog and 8 more developer resources.'
random_paper: 29
score:
  band: minimal
  composite: 10.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.15
      facet: regulatory
      mean: 17.9
      score: 10.2
      weight: 0.15
    base: 11.54
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.39
  coverage:
    artifact_dirs: 8
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 55.4
    operational_transparency: 0.0
  previous_composite: 10.4
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 10.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Certus AI Domain Security
  slug: certus-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: certus-ai
tags:
- Voice AI
- Restaurant Ordering
- POS Integration
website: https://www.certus-ai.com/
---
