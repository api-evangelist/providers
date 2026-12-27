---
access_model:
  confidence: low
  label: Free
  onboarding: unknown
  pricing: free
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
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 19.4
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Gro API documentation requires authentication; no public OpenAPI spec is available.
  name: Gro API
  slug: gro-api
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/usegro-co/plans/usegro-co-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/usegro-co-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/usegro-co/llms/usegro-co-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/usegro-co-llms.txt
- group: agent
  href: https://artifacts.apis.io/usegro-co/well-known/usegro-co-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/usegro-co-well-known.yml
- group: other
  href: https://artifacts.apis.io/usegro-co/hosts/usegro-co-hosts.yml
  title: ''
  type: Hosts
  url: hosts/usegro-co-hosts.yml
- group: other
  href: https://artifacts.apis.io/usegro-co/vendors/usegro-co-vendors.yml
  title: ''
  type: Vendors
  url: vendors/usegro-co-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.usegro.co/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.usegro.co/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://www.usegro.co/pricing
- group: operate
  title: ''
  type: ChangeLog
  url: https://www.usegro.co/changelog
- group: company
  title: ''
  type: Blog
  url: https://www.usegro.co/blog
- group: auth
  href: https://artifacts.apis.io/usegro-co/security/usegro-co-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/usegro-co-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://usegro.co/
coverage:
  checked: '2026-11-27'
  detail: OpenAPI endpoint redirects to sign‑in page, requiring authentication.
  evidence:
  - status: 200
    url: https://app.usegro.co/openapi.json
  reason: auth-required
  state: gated
created: '2026-11-27'
description: Gro is a Shopify subscription platform that helps merchants retain customers and increase recurring revenue. It offers migration tools for email, SMS, and subscription services, integrates AI assistance, and provides a unified dashboard for managing subscriptions, payments, and customer communications. The platform targets Shopify store owners looking to streamline subscription management and improve customer experience, with pricing plans for various business sizes.
image: https://www.usegro.co/favicon-512x512.png
layout: provider
modified: '2026-11-27'
name: Gro
nav: Providers
network: true
overview: 'Gro is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Shopify, Subscription, Marketing, Artificial Intelligence, and E-Commerce.


  Gro''s developer surface includes pricing, changelog, engineering blog, and 9 more developer resources.'
plans:
- name: Gro Plans Pricing
  plan_count: 2
  slug: usegro-co-plans-pricing
random_paper: 36
score:
  band: emerging
  composite: 17.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.01
      facet: regulatory
      mean: 15.1
      score: 15.2
      weight: 0.15
    base: 17.27
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 17.28
  coverage:
    artifact_dirs: 11
    catalog_earned: 40.0
    catalog_earned_first_party: 8.0
    catalog_gap: 75.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 64.3
    operational_transparency: 14.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 17.3
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 15.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Gro Domain Security
  slug: usegro-co-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: usegro-co
tags:
- Shopify
- Subscription
- Marketing
- Artificial Intelligence
- E-Commerce
- Platform
website: https://usegro.co/
---
