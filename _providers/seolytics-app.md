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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 3.5
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Searchlane provides SEO analysis and reporting tools via its web platform.
  name: Searchlane SEO Platform
  slug: searchlane-seo-platform
artifact_total: 3
common:
- group: agent
  href: https://artifacts.apis.io/seolytics-app/well-known/seolytics-app-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/seolytics-app-well-known.yml
- group: other
  href: https://artifacts.apis.io/seolytics-app/vendors/seolytics-app-vendors.yml
  title: ''
  type: Vendors
  url: vendors/seolytics-app-vendors.yml
- group: commercial
  href: https://artifacts.apis.io/seolytics-app/plans/seolytics-app-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/seolytics-app-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/seolytics-app/llms/seolytics-app-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/seolytics-app-llms.txt
- group: other
  href: https://artifacts.apis.io/seolytics-app/hosts/seolytics-app-hosts.yml
  title: ''
  type: Hosts
  url: hosts/seolytics-app-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.searchlane.app/website-seo-checker/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.searchlane.app/website-seo-checker/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://www.searchlane.app/pricing
- group: company
  title: ''
  type: Blog
  url: https://www.searchlane.app/blog
- group: company
  title: ''
  type: Website
  url: https://seolytics.app/
- group: auth
  href: https://artifacts.apis.io/seolytics-app/security/seolytics-app-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/seolytics-app-domain-security.yml
coverage:
  checked: '2026-11-24'
  detail: No OpenAPI, AsyncAPI, GraphQL, gRPC, or WSDL spec found despite probing known API hosts.
  evidence:
  - status: 404
    url: https://api.searchlane.app/openapi.json
  - status: 404
    url: https://api.seolytics.app/openapi.json
  - status: 404
    url: https://www.searchlane.app/openapi.json
  - status: 308
    url: https://seolytics.app/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-24'
description: SearchLane provides website audit, keyword research, rank tracking, and AI visibility tools for founders, marketers, freelancers, small agencies, and developers. Its platform offers free tools and paid plans that include monthly credits for data lookups, with scores for both traditional search rankings and AI answer citations.
image: https://www.searchlane.app/img/searchlane-seo-geo-platform.jpg
layout: provider
modified: '2026-11-24'
name: seolytics-app
nav: Providers
network: true
overview: 'seolytics-app is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include SEO, AI Search, Website Audit, Keyword Research, and Rank Tracking.


  seolytics-app''s developer surface includes pricing, engineering blog, and 9 more developer resources.'
plans:
- name: seolytics-app Plans Pricing
  plan_count: 4
  slug: seolytics-app-plans-pricing
random_paper: 37
score:
  band: emerging
  composite: 16.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.66
      facet: regulatory
      mean: 15.1
      score: 10.7
      weight: 0.15
    base: 17.11
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 16.45
  coverage:
    artifact_dirs: 10
    catalog_earned: 44.0
    catalog_earned_first_party: 12.0
    catalog_gap: 71.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 64.3
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 16.5
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: seolytics-app Domain Security
  slug: seolytics-app-domain-security
  summary_line: TLSv1.3 · HSTS
slug: seolytics-app
tags:
- SEO
- AI Search
- Website Audit
- Keyword Research
- Rank Tracking
- Developer Tools
website: https://seolytics.app/
---
