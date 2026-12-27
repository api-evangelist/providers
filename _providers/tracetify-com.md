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
    well_known_catalog: true
  schema_version: '0.2'
  score: 2.8
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: commercial
  href: https://artifacts.apis.io/tracetify-com/plans/tracetify-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/tracetify-com-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/tracetify-com/llms/tracetify-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/tracetify-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/tracetify-com/well-known/tracetify-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/tracetify-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/tracetify-com/hosts/tracetify-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/tracetify-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/tracetify-com/vendors/tracetify-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/tracetify-com-vendors.yml
- group: build
  href: https://artifacts.apis.io/tracetify-com/packages/tracetify-com-packages.yml
  title: ''
  type: SDKs
  url: packages/tracetify-com-packages.yml
- group: build
  href: https://artifacts.apis.io/tracetify-com/packages/tracetify-com-packages.yml
  title: ''
  type: Packages
  url: packages/tracetify-com-packages.yml
- group: auth
  href: https://artifacts.apis.io/tracetify-com/security/tracetify-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/tracetify-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://tracetify.com/
- group: commercial
  title: ''
  type: Pricing
  url: https://tracetify.com/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://tracetify.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://tracetify.com/privacy
- group: operate
  title: ''
  type: Contact
  url: https://tracetify.com/contact
- group: company
  title: ''
  type: About
  url: https://tracetify.com/about
coverage:
  checked: '2026-11-27'
  detail: No public API documentation or machine‑readable contract was found; the only API reference URL https://tracetify.com/api returns 404.
  evidence:
  - status: 404
    url: https://tracetify.com/api
  reason: tenant-only
  state: none
created: '2026-11-26'
description: Tracetify provides a competitor research platform that uses AI to reconstruct how rivals got started, offering tools like SEO agents, keyword difficulty checkers, competitor monitoring, and AI‑driven visibility checks. Users can trace product launches, view historic timelines, and access detailed reports backed by public data sources, all via a web dashboard and API.
image: https://tracetify.com/og.png
layout: provider
modified: '2026-11-26'
name: Tracetify
nav: Providers
network: true
overview: 'Tracetify is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include SEO, Competitor Research, Artificial Intelligence, Analytics, and Platform.


  Tracetify''s developer surface includes pricing and 13 more developer resources.'
plans:
- name: Tracetify Plans Pricing
  plan_count: 3
  slug: tracetify-com-plans-pricing
random_paper: 15
score:
  band: emerging
  composite: 16.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.91
      facet: regulatory
      mean: 15.1
      score: 9.0
      weight: 0.15
    base: 17.16
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 16.25
  coverage:
    artifact_dirs: 10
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
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 16.2
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 9.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Tracetify Domain Security
  slug: tracetify-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: tracetify-com
tags:
- SEO
- Competitor Research
- Artificial Intelligence
- Analytics
- Platform
website: https://tracetify.com/
---
