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
- group: other
  href: https://artifacts.apis.io/thea/hosts/thea-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/thea-hosts.yml
- group: other
  href: https://artifacts.apis.io/thea/vendors/thea-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/thea-vendors.yml
- group: auth
  href: https://artifacts.apis.io/thea/security/thea-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/thea-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.hellothea.ai/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.hellothea.ai/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.hellothea.ai/terms-of-use
- group: operate
  title: ''
  type: Support
  url: https://www.hellothea.ai/contact
- group: company
  title: ''
  type: About
  url: https://www.hellothea.ai/about
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://www.hellothea.ai/privacy-policy
- group: commercial
  title: ''
  type: GlobalPrivacyControl
  url: https://shop.hellothea.ai/privacy-choices
coverage:
  checked: '2026-12-24'
  detail: Thea Technology Inc. is a consumer dermatology telehealth app (iOS app plus a skincare shop); its sitemap lists only marketing and legal pages, /developers and /api 404, api.hellothea.ai answers 404 at its root, and no OpenAPI, GraphQL, MCP or agent card was found on any of its hosts.
  evidence:
  - status: 200
    url: https://www.hellothea.ai/sitemap.xml
  - status: 404
    url: https://www.hellothea.ai/developers
  - status: 404
    url: https://www.hellothea.ai/api
  - status: 404
    url: https://api.hellothea.ai/
  - status: 404
    url: https://www.hellothea.ai/llms.txt
  reason: no-developer-program
  state: none
created: '2026-12-24'
description: Thea (Thea Technology Inc.) is a consumer dermatology telehealth company whose iOS app pairs AI skin analysis with board-certified dermatologists, nutritionists and aestheticians to build personalized acne and skincare plans, with weekly check-ins, prescriptions filled through Thea, and a companion skincare shop. It publishes no public API, developer program or SDK.
image: https://www.hellothea.ai/www/media/og-1200x630.png
layout: provider
modified: '2026-12-24'
name: Thea
nav: Providers
network: true
overview: 'Thea is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Healthcare, Telehealth, Dermatology, and Skincare.


  Thea''s developer surface includes support and 9 more developer resources.'
random_paper: 18
score:
  band: minimal
  composite: 9.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.14
      facet: regulatory
      mean: 12.1
      score: 13.0
      weight: 0.15
    base: 9.16
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.3
  coverage:
    artifact_dirs: 6
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 4.7
    discoverability: 48.2
    operational_transparency: 0.0
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 13.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Thea Domain Security
  slug: thea-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: thea
tags:
- Company
- Healthcare
- Telehealth
- Dermatology
- Skincare
- Artificial Intelligence
- Consumer
website: https://www.hellothea.ai/
---
