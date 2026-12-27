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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 2.5
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/whip/plans/whip-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/whip-plans-pricing.yml
- group: other
  href: https://artifacts.apis.io/whip/hosts/whip-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/whip-hosts.yml
- group: other
  href: https://artifacts.apis.io/whip/vendors/whip-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/whip-vendors.yml
- group: auth
  href: https://artifacts.apis.io/whip/security/whip-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/whip-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://whip.run/
- group: operate
  title: ''
  type: Support
  url: https://whip.run/support/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://whip.run/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://whip.run/privacy/
- group: company
  title: ''
  type: Blog
  url: https://whip.run/blogs
- group: other
  title: ''
  type: Subprocessors
  url: https://whip.run/privacy/
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://whip.run/privacy/
- group: operate
  title: ''
  type: IncidentNotification
  url: https://whip.run/privacy/
coverage:
  checked: '2026-12-24'
  detail: Whip is a consumer prompt-to-app mobile/web product from Tensorfuse, Inc.; whip.run has no docs, developer or pricing pages (all 404), its sitemap lists only experiences, blogs and legal pages, and api.whip.run answers 404 at its root.
  evidence:
  - status: 200
    url: https://whip.run/
  - status: 404
    url: https://whip.run/docs
  - status: 404
    url: https://whip.run/developers
  - status: 404
    url: https://api.whip.run/
  - status: 200
    url: https://whip.run/sitemap.xml
  reason: no-developer-program
  state: none
created: '2026-12-24'
description: Whip is a consumer app from Tensorfuse, Inc. (San Francisco; Y Combinator backed) where people describe an idea in natural language and AI models generate a playable interactive web experience, called a Whip, that can be published to a feed, discovered, saved and remixed by others. It runs on iOS/Android and the web at whip.run. Whip publishes no public API, SDK or developer documentation; its surface is the end-user app plus its legal, support and blog pages.
image: https://imagedelivery.net/_JfgvYmM1KDpQflCtQhN6Q/43f7c1e3-2f64-4bcb-37cc-46fbd4da5400/public
layout: provider
modified: '2026-12-24'
name: Whip
nav: Providers
network: true
overview: 'Whip is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Consumer, Artificial Intelligence, Generative AI, and No-Code.


  Whip''s developer surface includes support, engineering blog, and 10 more developer resources.'
plans:
- name: Whip Plans Pricing
  plan_count: 1
  slug: whip-plans-pricing
random_paper: 0
rate_limits:
- limit_count: 0
  name: Whip Rate Limits
  slug: whip-rate-limits
score:
  band: emerging
  composite: 13.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.21
      facet: regulatory
      mean: 17.9
      score: 19.3
      weight: 0.15
    base: 13.02
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.23
  coverage:
    artifact_dirs: 8
    catalog_earned: 35.0
    catalog_earned_first_party: 8.0
    catalog_gap: 80.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 34.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 48.2
    operational_transparency: 0.0
  provenance: null
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 19.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Whip Domain Security
  slug: whip-domain-security
  summary_line: TLSv1.3 · DMARC
slug: whip
tags:
- Company
- Consumer
- Artificial Intelligence
- Generative AI
- No-Code
- Social
- Games
website: https://whip.run/
---
