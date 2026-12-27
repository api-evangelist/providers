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
  href: https://artifacts.apis.io/hypnothera-ai/plans/hypnothera-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/hypnothera-ai-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/hypnothera-ai/changelog/hypnothera-ai-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/hypnothera-ai-changelog.yml
- group: agent
  href: https://artifacts.apis.io/hypnothera-ai/llms/hypnothera-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/hypnothera-ai-llms.txt
- group: agent
  href: https://artifacts.apis.io/hypnothera-ai/well-known/hypnothera-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/hypnothera-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/hypnothera-ai/hosts/hypnothera-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/hypnothera-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/hypnothera-ai/vendors/hypnothera-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/hypnothera-ai-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://hypnothera.ai/terms
- group: operate
  title: ''
  type: Support
  url: https://hypnothera.ai/support
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://hypnothera.ai/privacy
- group: operate
  title: ''
  type: ChangeLog
  url: https://hypnothera.ai/changelog
- group: auth
  href: https://artifacts.apis.io/hypnothera-ai/security/hypnothera-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/hypnothera-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://hypnothera.ai/
- group: commercial
  title: ''
  type: Pricing
  url: https://hypnothera.ai/pricing
- group: company
  title: ''
  type: Blog
  url: https://hypnothera.ai/blog
coverage:
  checked: '2026-11-12'
  detail: The provider's website is a JavaScript‑rendered single‑page app with no machine‑readable API specification.
  evidence:
  - status: 200
    url: https://hypnothera.ai/
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-11'
description: Hypnothera provides an AI-powered hypnosis platform offering personalized audio sessions to improve sleep, reduce anxiety, quit smoking, and build confidence. Users can generate free 5‑minute sessions without signup, access the service via web, iOS and Android apps, and explore a library of journeys, courses, and tools across 14 languages and 100+ voices.
image: https://hypnothera.ai/api/og/become/home
layout: provider
modified: '2026-11-11'
name: Hypnothera
nav: Providers
network: true
overview: 'Hypnothera is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Health, Wellness, Personalization, and Hypnosis.


  Hypnothera''s developer surface includes changelog, support, pricing, engineering blog, and 10 more developer resources.'
plans:
- name: Hypnothera Plans Pricing
  plan_count: 4
  slug: hypnothera-ai-plans-pricing
random_paper: 17
score:
  band: emerging
  composite: 18.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.59
      facet: regulatory
      mean: 12.1
      score: 8.2
      weight: 0.15
    base: 19.02
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 18.43
  coverage:
    artifact_dirs: 13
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
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 14.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 18.4
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 8.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/hypnothera-ai/hypnothera-ai-2026-12-08T215658.png
security:
- kind: domain-security
  name: Hypnothera Domain Security
  slug: hypnothera-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: hypnothera-ai
tags:
- Artificial Intelligence
- Health
- Wellness
- Personalization
- Hypnosis
- Company
website: https://hypnothera.ai/
---
