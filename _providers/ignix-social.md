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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 19.4
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: commercial
  href: https://artifacts.apis.io/ignix-social/plans/ignix-social-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/ignix-social-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/ignix-social/llms/ignix-social-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/ignix-social-llms.txt
- group: agent
  href: https://artifacts.apis.io/ignix-social/well-known/ignix-social-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/ignix-social-well-known.yml
- group: other
  href: https://artifacts.apis.io/ignix-social/hosts/ignix-social-hosts.yml
  title: ''
  type: Hosts
  url: hosts/ignix-social-hosts.yml
- group: other
  href: https://artifacts.apis.io/ignix-social/vendors/ignix-social-vendors.yml
  title: ''
  type: Vendors
  url: vendors/ignix-social-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://ignix.social/legal/terms
- group: operate
  title: ''
  type: Support
  url: https://ignix.social/help
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://ignix.social/legal/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://ignix.social/pricing
- group: start
  title: ''
  type: Login
  url: https://app.ignix.social/login
- group: start
  title: ''
  type: GettingStarted
  url: https://ignix.social/help/getting-started
- group: auth
  href: https://artifacts.apis.io/ignix-social/security/ignix-social-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ignix-social-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://ignix.social/
coverage:
  checked: '2026-11-12'
  detail: No OpenAPI, AsyncAPI, GraphQL, or other machine‑readable contract was found after probing known hosts.
  evidence:
  - status: 0
    url: https://api.ignix.social/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-12'
description: Ignix is a social media management platform offering a scheduler, Instagram comment‑to‑DM chatbot, and shared inbox. Plans start at $19/month for 1,000 DMs, with higher tiers like Blaze providing 10,000 DMs. The service supports Instagram, TikTok, YouTube, Facebook, LinkedIn and more, aiming to streamline content publishing and audience engagement across channels.
image: https://ignix.social/opengraph-image.jpg
layout: provider
modified: '2026-11-12'
name: Ignix
nav: Providers
network: true
overview: 'Ignix is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Social Media, Marketing, Automation, Software-as-a-Service, and Communications.


  Ignix''s developer surface includes support, pricing, getting-started guide, and 10 more developer resources.'
plans:
- name: Ignix Plans Pricing
  plan_count: 4
  slug: ignix-social-plans-pricing
random_paper: 23
score:
  band: emerging
  composite: 21.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.18
      facet: regulatory
      mean: 15.1
      score: 16.3
      weight: 0.15
    base: 21.14
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 21.32
  coverage:
    artifact_dirs: 10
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
    developer_ergonomics: 16.3
    discoverability: 55.4
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 21.3
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 16.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/ignix-social/ignix-social-2026-12-08T215938.png
security:
- kind: domain-security
  name: Ignix Domain Security
  slug: ignix-social-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: ignix-social
tags:
- Social Media
- Marketing
- Automation
- Software-as-a-Service
- Communications
website: https://ignix.social/
---
