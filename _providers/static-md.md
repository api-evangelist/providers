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
api_count: 0
artifact_total: 2
common:
- group: commercial
  href: https://artifacts.apis.io/static-md/plans/static-md-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/static-md-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/static-md/llms/static-md-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/static-md-llms.txt
- group: agent
  href: https://artifacts.apis.io/static-md/well-known/static-md-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/static-md-well-known.yml
- group: other
  href: https://artifacts.apis.io/static-md/hosts/static-md-hosts.yml
  title: ''
  type: Hosts
  url: hosts/static-md-hosts.yml
- group: other
  href: https://artifacts.apis.io/static-md/vendors/static-md-vendors.yml
  title: ''
  type: Vendors
  url: vendors/static-md-vendors.yml
- group: auth
  href: https://artifacts.apis.io/static-md/security/static-md-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/static-md-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://static.md/
- group: commercial
  title: ''
  type: Pricing
  url: https://static.md/pricing
- group: company
  title: ''
  type: Blog
  url: https://static.md/blog
- group: commercial
  title: ''
  type: TermsOfService
  url: https://static.md/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://static.md/privacy
- group: operate
  title: ''
  type: Contact
  url: https://static.md/contact
coverage:
  checked: '2026-11-25'
  detail: The provider's website offers no public API documentation or developer program.
  evidence:
  - status: 200
    url: https://static.md/
  - status: 0
    url: https://api.static.md/
  reason: no-developer-program
  state: none
created: '2026-11-25'
description: static.md is an AI‑enhanced collaborative markdown platform that lets users write, draw, and share notes in real time. It offers whiteboards, image hosting, live markdown preview, and integrations with AI assistants like Claude and ChatGPT. Users can create and edit documents together, embed images, and export their work. The service provides a free tier with up to 50 API calls per day and premium plans for higher limits. Operated by Vadim Russu, the platform emphasizes privacy, end‑to‑end encryption, and easy sharing via simple links.
image: https://static.md/og/static-md.png
layout: provider
modified: '2026-11-25'
name: static.md
nav: Providers
network: true
overview: 'static.md is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Collaboration, Artificial Intelligence, Markdown, Real-Time, and Whiteboard.


  static.md''s developer surface includes pricing, engineering blog, and 10 more developer resources.'
plans:
- name: static.md Plans Pricing
  plan_count: 3
  slug: static-md-plans-pricing
random_paper: 22
score:
  band: emerging
  composite: 16.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.15
      facet: regulatory
      mean: 15.1
      score: 14.1
      weight: 0.15
    base: 16.22
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 16.07
  coverage:
    artifact_dirs: 11
    catalog_earned: 39.0
    catalog_earned_first_party: 12.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 55.4
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 16.1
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
  name: static.md Domain Security
  slug: static-md-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: static-md
tags:
- Collaboration
- Artificial Intelligence
- Markdown
- Real-Time
- Whiteboard
- Image Hosting
website: https://static.md/
---
