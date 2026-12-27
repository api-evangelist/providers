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
    well_known_catalog: false
  schema_version: '0.2'
  score: 0.0
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: 'Public SEO checkers: indexability, robots.txt, sitemap, TLS, domain expiry, crawler vs browser, and AI crawler access.'
  name: stillindexed API
  slug: stillindexed-api
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/stillindexed-com/plans/stillindexed-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/stillindexed-com-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/stillindexed-com/llms/stillindexed-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/stillindexed-com-llms.txt
- group: other
  href: https://artifacts.apis.io/stillindexed-com/hosts/stillindexed-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/stillindexed-com-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://stillindexed.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://stillindexed.com/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://stillindexed.com/pricing
- group: company
  title: ''
  type: Blog
  url: https://stillindexed.com/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/stillindexed
- group: auth
  href: https://artifacts.apis.io/stillindexed-com/security/stillindexed-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/stillindexed-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://stillindexed.com/
coverage:
  checked: '2026-11-26'
  detail: No OpenAPI, AsyncAPI, GraphQL, or other machine‑readable contract was found despite probing API and docs hosts.
  evidence:
  - status: 404
    url: https://api.stillindexed.com/openapi.json
  - status: 200
    url: https://stillindexed.com/mcp
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-26'
description: Stillindexed provides continuous SEO change monitoring for client websites, detecting noindex directives, robots.txt blocks, broken canonicals, redirects, and other SEO issues in near‑real time. The service checks sites every 15‑30 minutes and alerts users before search engines notice problems, offering free trials and tiered pricing for agencies and enterprises.
image: https://stillindexed.com/og-default.png
layout: provider
modified: '2026-11-26'
name: Stillindexed
nav: Providers
network: true
overview: 'Stillindexed is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include SEO Monitoring, Site Monitoring, Agency Tools, and Web Alerts.


  Stillindexed''s developer surface includes pricing, engineering blog, and 8 more developer resources.'
plans:
- name: Stillindexed Plans Pricing
  plan_count: 4
  slug: stillindexed-com-plans-pricing
random_paper: 13
score:
  band: emerging
  composite: 16.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.83
      facet: regulatory
      mean: 15.1
      score: 9.6
      weight: 0.15
    base: 16.84
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 16.02
  coverage:
    artifact_dirs: 12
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
    developer_ergonomics: 2.3
    discoverability: 55.4
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 16.0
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
  name: Stillindexed Domain Security
  slug: stillindexed-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: stillindexed-com
tags:
- SEO Monitoring
- Site Monitoring
- Agency Tools
- Web Alerts
website: https://stillindexed.com/
---
