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
    well_known_catalog: true
  schema_version: '0.2'
  score: 21.1
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: operate
  href: https://artifacts.apis.io/remembite-com/changelog/remembite-com-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/remembite-com-changelog.yml
- group: agent
  href: https://artifacts.apis.io/remembite-com/llms/remembite-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/remembite-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/remembite-com/well-known/remembite-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/remembite-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/remembite-com/hosts/remembite-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/remembite-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/remembite-com/vendors/remembite-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/remembite-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://remembite.com/terms
- group: operate
  title: ''
  type: Support
  url: https://remembite.com/support
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://remembite.com/privacy
- group: start
  title: ''
  type: Login
  url: https://remembite.com/login
- group: operate
  title: ''
  type: ChangeLog
  url: https://remembite.com/changelog
- group: company
  title: ''
  type: Blog
  url: https://remembite.com/blog
- group: auth
  href: https://artifacts.apis.io/remembite-com/security/remembite-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/remembite-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://remembite.com/
coverage:
  checked: '2026-11-23'
  detail: The provider's website offers no public API documentation or machine‑readable spec.
  evidence:
  - status: 200
    url: https://remembite.com/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-22'
description: Remembite is a consumer health data platform that lets users log their meals in simple natural‑language sentences, powered by AI assistants such as Claude and ChatGPT. The service aggregates nutrition information from USDA FoodData Central, provides daily and weekly summaries, and offers a free starter tier without requiring a credit card. It emphasizes privacy with a dedicated Consumer Health Data Privacy Policy and does not give medical advice.
image: https://remembite.com/og.png
layout: provider
modified: '2026-11-22'
name: Remembite
nav: Providers
network: true
overview: 'Remembite is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Health, Food Logging, Artificial Intelligence, and Nutrition.


  Remembite''s developer surface includes changelog, support, engineering blog, and 10 more developer resources.'
random_paper: 38
score:
  band: emerging
  composite: 14.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.05
      facet: regulatory
      mean: 12.1
      score: 12.4
      weight: 0.15
    base: 14.34
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.38
  coverage:
    artifact_dirs: 12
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
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 14.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 14.4
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 12.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Remembite Domain Security
  slug: remembite-com-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: remembite-com
tags:
- Company
- Health
- Food Logging
- Artificial Intelligence
- Nutrition
website: https://remembite.com/
---
