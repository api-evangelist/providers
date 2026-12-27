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
api_count: 0
artifact_total: 2
common:
- group: commercial
  href: https://artifacts.apis.io/kezai-app/plans/kezai-app-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/kezai-app-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/kezai-app/llms/kezai-app-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/kezai-app-llms.txt
- group: other
  href: https://artifacts.apis.io/kezai-app/hosts/kezai-app-hosts.yml
  title: ''
  type: Hosts
  url: hosts/kezai-app-hosts.yml
- group: other
  href: https://artifacts.apis.io/kezai-app/vendors/kezai-app-vendors.yml
  title: ''
  type: Vendors
  url: vendors/kezai-app-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.kezai.app/en/legal/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.kezai.app/en/legal/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://www.kezai.app/en/pricing
- group: company
  title: ''
  type: Blog
  url: https://www.kezai.app/fr/blog
- group: auth
  href: https://artifacts.apis.io/kezai-app/security/kezai-app-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/kezai-app-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://kezai.app/
coverage:
  checked: '2026-11-13'
  detail: No OpenAPI, AsyncAPI, GraphQL, or other machine-readable contract was found despite public website and pricing pages.
  evidence:
  - status: 404
    url: https://api.kezai.app/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-13'
description: Kezai is a private cultural journal platform that lets users keep personal records of books, films, series, manga, anime, and games. Users can add notes, dates, and contextual memories to each entry, ensuring their cherished media are remembered and organized. The service emphasizes privacy, offering a private default journal without public sharing, and provides free access with optional paid features. It aims to preserve personal cultural experiences in a structured, searchable way.
image: https://www.kezai.app/fr/opengraph-image?f7f6e90327eeafc1
layout: provider
modified: '2026-11-13'
name: Kezai
nav: Providers
network: true
overview: 'Kezai is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Personal Journal, Media Tracking, Privacy-Focused, and Free Tier.


  Kezai''s developer surface includes pricing, engineering blog, and 8 more developer resources.'
plans:
- name: Kezai Plans Pricing
  plan_count: 1
  slug: kezai-app-plans-pricing
random_paper: 18
score:
  band: emerging
  composite: 13.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.83
      facet: regulatory
      mean: 15.1
      score: 9.6
      weight: 0.15
    base: 14.52
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.7
  coverage:
    artifact_dirs: 12
    catalog_earned: 35.0
    catalog_earned_first_party: 8.0
    catalog_gap: 80.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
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
  previous_composite: 13.7
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 9.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/kezai-app/kezai-app-2026-12-08T222709.png
security:
- kind: domain-security
  name: Kezai Domain Security
  slug: kezai-app-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: kezai-app
tags:
- Company
- Personal Journal
- Media Tracking
- Privacy-Focused
- Free Tier
website: https://kezai.app/
---
