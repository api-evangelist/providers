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
api_count: 1
apis:
- description: API for HeySpark services as described on their website.
  name: HeySpark API
  slug: heyspark-api
artifact_total: 2
common:
- group: other
  href: https://artifacts.apis.io/heyspark-co/hosts/heyspark-co-hosts.yml
  title: ''
  type: Hosts
  url: hosts/heyspark-co-hosts.yml
- group: other
  href: https://artifacts.apis.io/heyspark-co/vendors/heyspark-co-vendors.yml
  title: ''
  type: Vendors
  url: vendors/heyspark-co-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://heyspark.co/terms.html
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://heyspark.co/privacy.html
- group: auth
  href: https://artifacts.apis.io/heyspark-co/security/heyspark-co-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/heyspark-co-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://heyspark.co/
coverage:
  checked: '2026-11-11'
  detail: No OpenAPI, AsyncAPI, GraphQL, or MCP spec found on api.heyspark.co despite probing common spec endpoints.
  evidence:
  - status: 522
    url: https://api.heyspark.co/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-11'
description: HeySpark builds custom, professional websites for small businesses, offering AI‑ready solutions with a $499 setup fee and plans starting at $79 per month. Their service promises live sites within 48 hours, SEO optimization, and integration with AI assistants like ChatGPT, aiming to help small businesses get found online quickly and hassle‑free.
image: https://heyspark.co/og-image.png
layout: provider
modified: '2026-11-11'
name: HeySpark
nav: Providers
network: true
overview: HeySpark is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Web Development, Small Business, AI Integration, and Custom Websites.
random_paper: 6
score:
  band: minimal
  composite: 8.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.99
      facet: regulatory
      mean: 15.1
      score: 8.5
      weight: 0.15
    base: 9.11
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.12
  coverage:
    artifact_dirs: 8
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 57.1
    operational_transparency: 0.0
  previous_composite: 8.1
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 8.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/heyspark-co/heyspark-co-2026-12-08T214535.png
security:
- kind: domain-security
  name: HeySpark Domain Security
  slug: heyspark-co-domain-security
  summary_line: TLSv1.3 · DMARC
slug: heyspark-co
tags:
- Company
- Web Development
- Small Business
- AI Integration
- Custom Websites
website: https://heyspark.co/
---
