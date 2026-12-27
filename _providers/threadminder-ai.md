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
    consent_identity: signal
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
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 15.8
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: agent
  href: https://artifacts.apis.io/threadminder-ai/llms/threadminder-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/threadminder-ai-llms.txt
- group: agent
  href: https://artifacts.apis.io/threadminder-ai/well-known/threadminder-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/threadminder-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/threadminder-ai/hosts/threadminder-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/threadminder-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/threadminder-ai/vendors/threadminder-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/threadminder-ai-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://threadminder.ai/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://threadminder.ai/privacy
- group: company
  title: ''
  type: Blog
  url: https://threadminder.ai/blog
- group: auth
  href: https://artifacts.apis.io/threadminder-ai/security/threadminder-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/threadminder-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://threadminder.ai/
coverage:
  checked: '2026-11-26'
  detail: Threadminder AI provides no public developer program or API documentation.
  evidence:
  - status: 200
    url: https://threadminder.ai/
  reason: no-developer-program
  state: none
created: '2026-11-26'
description: Threadminder provides a persistent project intelligence layer for AI assistants like Claude and ChatGPT. It synchronizes project decisions, status, and next actions across conversations, ensuring AI always has up‑to‑date context. The platform offers dashboards, export, and deletion tools, and integrates with services such as Stripe, Supabase, Fly.io, Cloudflare, and various AI models. It emphasizes privacy, not using customer data to train models, and complies with GDPR and CCPA.
layout: provider
modified: '2026-11-26'
name: Threadminder
nav: Providers
network: true
overview: 'Threadminder is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Project Management, Privacy, Software-as-a-Service, and Productivity.


  Threadminder''s developer surface includes engineering blog and 8 more developer resources.'
random_paper: 38
score:
  band: minimal
  composite: 8.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.15
      facet: regulatory
      mean: 15.1
      score: 14.1
      weight: 0.15
    base: 9.04
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.89
  coverage:
    artifact_dirs: 11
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
    developer_ergonomics: 2.3
    discoverability: 51.8
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 8.9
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
  name: Threadminder Domain Security
  slug: threadminder-ai-domain-security
  summary_line: TLSv1.3 · DMARC
slug: threadminder-ai
tags:
- Artificial Intelligence
- Project Management
- Privacy
- Software-as-a-Service
- Productivity
website: https://threadminder.ai/
---
