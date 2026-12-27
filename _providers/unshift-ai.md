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
  href: https://artifacts.apis.io/unshift-ai/plans/unshift-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/unshift-ai-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/unshift-ai/well-known/unshift-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/unshift-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/unshift-ai/hosts/unshift-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/unshift-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/unshift-ai/vendors/unshift-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/unshift-ai-vendors.yml
- group: start
  title: ''
  type: Sandbox
  url: https://unshift.ai/playground
- group: start
  title: ''
  type: Login
  url: https://studio.unshift.ai/sign-in
- group: auth
  href: https://artifacts.apis.io/unshift-ai/security/unshift-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/unshift-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://unshift.ai/
- group: commercial
  title: ''
  type: Pricing
  url: https://unshift.ai/pricing
- group: company
  title: ''
  type: Blog
  url: https://unshift.ai/blog
- group: commercial
  title: ''
  type: TermsOfService
  url: https://unshift.ai/terms-and-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://unshift.ai/privacy-policy
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: 401
    url: https://console.unshift.ai/api/mcp
  - status: 401
    url: https://playground.unshift.ai/api/mcp
  - status: 200
    url: https://unshift.ai/
  reason: partner-login
  state: gated
created: '2026-11-27'
description: Unshift AI provides an AI‑powered website builder that you can run yourself, offering templates, chat‑driven design, and edge‑served static sites. It targets startups, agencies, small businesses, and developers looking to quickly launch professional sites without traditional page‑builder bloat. The platform integrates with Claude and ChatGPT, supports custom domains, and includes pricing tiers for various needs.
image: https://unshift.ai/images/og_image.png
layout: provider
modified: '2026-11-27'
name: Unshift AI
nav: Providers
network: true
overview: 'Unshift AI is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Website Builder, Software-as-a-Service, and Low-Code.


  Unshift AI''s developer surface includes sandbox, pricing, engineering blog, and 9 more developer resources.'
plans:
- name: Unshift AI Plans Pricing
  plan_count: 3
  slug: unshift-ai-plans-pricing
random_paper: 16
score:
  band: emerging
  composite: 18.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.15
      facet: regulatory
      mean: 15.1
      score: 14.1
      weight: 0.15
    base: 19.02
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 18.87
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
    developer_ergonomics: 9.3
    discoverability: 48.2
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 18.9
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
  name: Unshift AI Domain Security
  slug: unshift-ai-domain-security
  summary_line: TLSv1.3 · HSTS
slug: unshift-ai
tags:
- Company
- Artificial Intelligence
- Website Builder
- Software-as-a-Service
- Low-Code
website: https://unshift.ai/
---
