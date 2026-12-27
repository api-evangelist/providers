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
- group: other
  href: https://artifacts.apis.io/helloseer-com/hosts/helloseer-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/helloseer-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/helloseer-com/vendors/helloseer-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/helloseer-com-vendors.yml
- group: docs
  title: ''
  type: Documentation
  url: https://dev.helloseer.com/
- group: auth
  href: https://artifacts.apis.io/helloseer-com/security/helloseer-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/helloseer-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.helloseer.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.helloseer.com/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.helloseer.com/privacy-policy
- group: start
  title: ''
  type: Login
  url: https://helloseer.com/login
- group: company
  title: ''
  type: Twitter
  url: https://twitter.com/helloseer
- group: company
  title: ''
  type: Instagram
  url: https://www.instagram.com/hello.seer/
coverage:
  checked: '2026-12-16'
  detail: Seer publishes no API docs or contract; www.helloseer.com/api and /developers return 404, helloseer.com and dev.helloseer.com answer every spec path (openapi.json, swagger.json, api-docs) with the same 5.4KB web-app HTML shell, and api.helloseer.com (observed by inference, root GET only) is the app's private backend answering 401 "Authentication credentials were not provided."
  evidence:
  - status: 404
    url: https://www.helloseer.com/api
  - status: 404
    url: https://www.helloseer.com/developers
  - status: 200
    url: https://helloseer.com/openapi.json
  - status: 200
    url: https://dev.helloseer.com/openapi.json
  - status: 401
    url: https://api.helloseer.com/
  reason: no-developer-program
  state: none
created: '2026-12-16'
description: Seer (helloseer.com) makes software that helps luxury retail sales associates and stylists sell beyond the store. Associates use it to build personalized, shoppable, magazine-style edits for their clients, send them across email, text message and video chat, and track real-time opens, clicks and views to follow up and close sales. Co-founded by former top-grossing stylist Christina Czap; backed by Y Combinator. No public API or developer documentation is published on the company's site.
image: https://cdn.prod.website-files.com/5f7bacd0f6ad6f4ba1a2f67d/5f7cf491a1c00c43ad78322b_icon.png
layout: provider
modified: '2026-12-16'
name: Seer
nav: Providers
network: true
overview: 'Seer is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Retail, Luxury, Clienteling, and Sales Enablement.


  Seer''s developer surface includes documentation and 9 more developer resources.'
plans:
- name: Seer Plans Pricing
  plan_count: 0
  slug: helloseer-com-plans-pricing
random_paper: 7
rate_limits:
- limit_count: 0
  name: Seer Rate Limits
  slug: helloseer-com-rate-limits
score:
  band: emerging
  composite: 11.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.74
      facet: regulatory
      mean: 15.1
      score: 10.2
      weight: 0.15
    base: 12.22
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.49
  coverage:
    artifact_dirs: 10
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.4
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 9.3
    discoverability: 48.2
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 11.1
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Seer Domain Security
  slug: helloseer-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: helloseer-com
tags:
- Company
- Retail
- Luxury
- Clienteling
- Sales Enablement
- Fashion
- Y Combinator
website: https://www.helloseer.com/
---
