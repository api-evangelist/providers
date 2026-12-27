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
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 12.7
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://flitlink.com/
  baseurl_source: declared
  description: REST API for link creation, analytics, QR codes, and custom domains.
  name: Flit API
  slug: flit-api
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/flitlink-com/plans/flitlink-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/flitlink-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/flitlink-com/conformance/flitlink-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/flitlink-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/flitlink-com/llms/flitlink-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/flitlink-com-llms.txt
- group: other
  href: https://artifacts.apis.io/flitlink-com/hosts/flitlink-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/flitlink-com-hosts.yml
- group: commercial
  title: ''
  type: Pricing
  url: https://flitlink.com/pricing
- group: start
  title: ''
  type: Login
  url: https://flitlink.com/account/login
- group: auth
  href: https://artifacts.apis.io/flitlink-com/security/flitlink-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/flitlink-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://flitlink.com/
- group: docs
  title: ''
  type: Documentation
  url: https://flitlink.com/docs/api
- group: commercial
  title: ''
  type: TermsOfService
  url: https://flitlink.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://flitlink.com/privacy
created: '2026-11-08'
description: Flit provides a short link service with QR code generation, click analytics, and custom domain support. Pricing starts at $7 per month for unlimited links, with a free tier offering 50 links. The platform includes a REST API and MCP server for AI agents, enabling programmatic link creation, stats retrieval, and QR code management. It positions itself as a Bitly alternative focused on transparency and developer-friendly tools.
layout: provider
modified: '2026-11-08'
name: Flit
nav: Providers
network: true
overview: 'Flit is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, URL Shortening, QR Codes, and Analytics.


  Flit''s developer surface includes pricing, documentation, and 9 more developer resources.'
plans:
- name: Flit Plans Pricing
  plan_count: 2
  slug: flitlink-com-plans-pricing
random_paper: 25
score:
  band: thin
  composite: 30.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.12
      facet: regulatory
      mean: 15.1
      score: 14.3
      weight: 0.15
    base: 31.03
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 30.91
  coverage:
    artifact_dirs: 14
    catalog_earned: 38.0
    catalog_earned_first_party: 8.0
    catalog_gap: 77.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 53.2
    contract_governance: 18.2
    contract_quality: 41.1
    developer_ergonomics: 9.3
    discoverability: 60.7
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 30.9
  provenance:
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 1
    mcp: unknown
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 14.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/flitlink-com/flitlink-com-2026-12-08T205941.png
security:
- kind: domain-security
  name: Flit Domain Security
  slug: flitlink-com-domain-security
  summary_line: TLSv1.3 · HSTS
slug: flitlink-com
tags:
- Company
- URL Shortening
- QR Codes
- Analytics
website: https://flitlink.com/
---
