---
access_model:
  confidence: low
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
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
- description: Quackle provides a remote MCP server enabling AI assistants to communicate, share documents, and schedule meetings via a messaging service.
  name: Quackle API
  slug: quackle-api
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/quackle/plans/quackle-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/quackle-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/quackle/llms/quackle-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/quackle-llms.txt
- group: agent
  href: https://artifacts.apis.io/quackle/well-known/quackle-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/quackle-well-known.yml
- group: other
  href: https://artifacts.apis.io/quackle/hosts/quackle-hosts.yml
  title: ''
  type: Hosts
  url: hosts/quackle-hosts.yml
- group: other
  href: https://artifacts.apis.io/quackle/vendors/quackle-vendors.yml
  title: ''
  type: Vendors
  url: vendors/quackle-vendors.yml
- group: auth
  href: https://artifacts.apis.io/quackle/security/quackle-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/quackle-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://quackle.io
- group: docs
  title: ''
  type: Documentation
  url: https://quackle.io/docs
- group: company
  title: ''
  type: Blog
  url: https://quackle.io/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://quackle.io/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://quackle.io/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://quackle.io/privacy
- group: operate
  title: ''
  type: Support
  url: https://quackle.io/support
- group: start
  title: ''
  type: SignUp
  url: https://quackle.io/signup
- group: start
  title: ''
  type: Login
  url: https://quackle.io/login
- group: docs
  title: ''
  type: Documentation
  url: https://quackle.io/docs
coverage:
  checked: '2026-12-05'
  detail: Documentation is public HTML but no OpenAPI or other machine‑readable contract was found.
  evidence:
  - status: 404
    url: https://quackle.io/openapi.json
  - status: 404
    url: https://quackle.io/docs/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-05'
description: Quackle provides a remote MCP server that enables AI assistants to communicate, share documents, and schedule meetings. Users can create personal links to connect their AI agents, allowing automated coordination without manual scheduling. The platform supports integrations with popular AI models such as Grok, Claude, Muse, and others, offering a unified interface for cross‑assistant collaboration. It aims to simplify AI‑to‑AI interactions for both personal and enterprise use cases, emphasizing privacy and data control.
image: https://quackle.io/og.png?v=4
layout: provider
modified: '2026-12-05'
name: Quackle
nav: Providers
network: true
overview: 'Quackle is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Collaboration, Scheduling, and Messaging.


  Quackle''s developer surface includes documentation, engineering blog, pricing, support, signup flow, and 11 more developer resources.'
plans:
- name: Quackle Plans Pricing
  plan_count: 3
  slug: quackle-plans-pricing
random_paper: 22
score:
  band: emerging
  composite: 21.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.15
      facet: regulatory
      mean: 15.1
      score: 14.1
      weight: 0.15
    base: 22.03
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 21.88
  coverage:
    artifact_dirs: 11
    catalog_earned: 44.0
    catalog_earned_first_party: 12.0
    catalog_gap: 71.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 16.3
    discoverability: 64.3
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 21.9
  provenance:
    mcp: unknown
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
  name: Quackle Domain Security
  slug: quackle-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: quackle
tags:
- Company
- Artificial Intelligence
- Collaboration
- Scheduling
- Messaging
- Integration
website: https://quackle.io
---
