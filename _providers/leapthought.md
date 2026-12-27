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
artifact_total: 1
common:
- group: agent
  href: https://artifacts.apis.io/leapthought/llms/leapthought-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/leapthought-llms.txt
- group: other
  href: https://artifacts.apis.io/leapthought/hosts/leapthought-hosts.yml
  title: ''
  type: Hosts
  url: hosts/leapthought-hosts.yml
- group: other
  href: https://artifacts.apis.io/leapthought/vendors/leapthought-vendors.yml
  title: ''
  type: Vendors
  url: vendors/leapthought-vendors.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.leapthought.com/privacy-and-cookie-policy?hsLang=en
- group: commercial
  title: ''
  type: Pricing
  url: https://www.leapthought.com/pricing
- group: company
  title: ''
  type: Newsroom
  url: https://www.leapthought.com/news
- group: auth
  href: https://artifacts.apis.io/leapthought/security/leapthought-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/leapthought-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.leapthought.com/
- group: other
  href: https://artifacts.apis.io/leapthought/privacy/leapthought-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/leapthought-privacy-policy.yml
coverage:
  checked: '2026-10-26'
  detail: The provider’s website offers only HTML pages with no discoverable OpenAPI, AsyncAPI, GraphQL, gRPC, or WSDL specifications.
  evidence:
  - status: 200
    url: https://www.leapthought.com/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-10-26'
description: LeapThought provides the FULCRUMHQ platform, an AI‑powered, cloud‑based, BIM‑enabled integrated digital delivery solution for large‑scale construction and infrastructure projects. The platform enables architecture, engineering, construction, and operations firms, asset and infrastructure owners, regulatory agencies, and government bodies to manage design, construction, asset registration, and handover processes with shared data, collaboration tools, and analytics.
layout: provider
modified: '2026-10-26'
name: LeapThought
nav: Providers
network: true
overview: 'LeapThought is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Digital Delivery, Lifecycle Management, Construction Software, BIM, and Asset Management.


  LeapThought''s developer surface includes pricing and 8 more developer resources.'
random_paper: 29
score:
  band: minimal
  composite: 7.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.8
      facet: regulatory
      mean: 17.9
      score: 5.9
      weight: 0.15
    base: 9.62
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.82
  coverage:
    artifact_dirs: 10
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 21.3
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 53.6
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 7.8
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 5.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/leapthought/leapthought-2026-11-03T134752.png
security:
- kind: domain-security
  name: LeapThought Domain Security
  slug: leapthought-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: leapthought
tags:
- Digital Delivery
- Lifecycle Management
- Construction Software
- BIM
- Asset Management
- Regulatory Platforms
- AI Assistant
website: https://www.leapthought.com/
---
