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
api_count: 1
apis:
- description: API documentation for Parser Club services
  name: Parser Club API
  slug: parser-club-api
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/parser-club/plans/parser-club-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/parser-club-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/parser-club/llms/parser-club-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/parser-club-llms.txt
- group: other
  href: https://artifacts.apis.io/parser-club/hosts/parser-club-hosts.yml
  title: ''
  type: Hosts
  url: hosts/parser-club-hosts.yml
- group: start
  title: ''
  type: Login
  url: https://parser.club/login
- group: docs
  title: ''
  type: Documentation
  url: https://parser.club/guides
- group: auth
  href: https://artifacts.apis.io/parser-club/security/parser-club-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/parser-club-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://parser.club/
- group: commercial
  title: ''
  type: Pricing
  url: https://parser.club/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://parser.club/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://parser.club/privacy
- group: operate
  title: ''
  type: Contact
  url: https://parser.club/contacts
coverage:
  checked: '2026-11-20'
  detail: Documentation pages are HTML without any published OpenAPI, AsyncAPI, GraphQL, gRPC, or WSDL specifications.
  evidence:
  - status: 200
    url: https://parser.club/guides
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-20'
description: Parser Club is a SaaS platform that parses publicly available data from sources such as Telegram, VK, 2GIS, Yandex Maps, Wildberries, and Avito. It provides market intelligence, audience insights, and business leads via downloadable Excel files. Launched in 2026, the service operates in-browser without installation, offering a free trial and subscription plans starting at 890 RUB.
image: https://parser.club/static/og-cover.png?v=2
layout: provider
modified: '2026-11-20'
name: Parser Club
nav: Providers
network: true
overview: 'Parser Club is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Software-as-a-Service, Data Parsing, Marketing Intelligence, Telegram, and VK.


  Parser Club''s developer surface includes documentation, pricing, and 9 more developer resources.'
plans:
- name: Parser Club Plans Pricing
  plan_count: 6
  slug: parser-club-plans-pricing
random_paper: 0
score:
  band: emerging
  composite: 19.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.83
      facet: regulatory
      mean: 15.1
      score: 9.6
      weight: 0.15
    base: 20.63
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 19.81
  coverage:
    artifact_dirs: 9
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
    developer_ergonomics: 9.3
    discoverability: 64.3
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 19.8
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
security:
- kind: domain-security
  name: Parser Club Domain Security
  slug: parser-club-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: parser-club
tags:
- Software-as-a-Service
- Data Parsing
- Marketing Intelligence
- Telegram
- VK
- 2GIS
- Yandex Maps
- Wildberries
- Avito
website: https://parser.club/
---
