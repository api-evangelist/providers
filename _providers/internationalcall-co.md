---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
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
- description: API for InternationalCall.co providing telephony services via browser. Documentation at https://internationalcall.co/call
  name: InternationalCall API
  slug: internationalcall-api
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/internationalcall-co/plans/internationalcall-co-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/internationalcall-co-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/internationalcall-co/llms/internationalcall-co-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/internationalcall-co-llms.txt
- group: other
  href: https://artifacts.apis.io/internationalcall-co/hosts/internationalcall-co-hosts.yml
  title: ''
  type: Hosts
  url: hosts/internationalcall-co-hosts.yml
- group: other
  href: https://artifacts.apis.io/internationalcall-co/vendors/internationalcall-co-vendors.yml
  title: ''
  type: Vendors
  url: vendors/internationalcall-co-vendors.yml
- group: start
  title: ''
  type: Login
  url: https://internationalcall.co/login
- group: auth
  href: https://artifacts.apis.io/internationalcall-co/security/internationalcall-co-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/internationalcall-co-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://internationalcall.co/
- group: docs
  title: ''
  type: Documentation
  url: https://internationalcall.co/about
- group: commercial
  title: ''
  type: Pricing
  url: https://internationalcall.co/pricing
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://internationalcall.co/legal/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://internationalcall.co/legal/terms
- group: company
  title: ''
  type: Blog
  url: https://internationalcall.co/blog
coverage:
  checked: '2026-11-12'
  detail: Documentation pages are public but no machine‑readable OpenAPI, GraphQL, AsyncAPI or WSDL spec was found.
  evidence:
  - status: 200
    url: https://internationalcall.co/call
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-12'
description: InternationalCall.co provides a browser‑based service that lets users make prepaid, per‑minute international phone calls directly from their web browser. No app, SIM, or subscription is required. Users add credit starting at $5 and can call over 200 countries at transparent per‑minute rates. The platform emphasizes low cost, simplicity, and privacy, with calls routed over encrypted connections and no call recordings.
image: https://internationalcall.co/opengraph-image
layout: provider
modified: '2026-11-12'
name: InternationalCall.co
nav: Providers
network: true
overview: 'InternationalCall.co is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Telephony, VoIP, Browser App, International Calls, and Software-as-a-Service.


  InternationalCall.co''s developer surface includes documentation, pricing, engineering blog, and 9 more developer resources.'
plans:
- name: InternationalCall.co Plans Pricing
  plan_count: 1
  slug: internationalcall-co-plans-pricing
random_paper: 27
score:
  band: emerging
  composite: 18.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.83
      facet: regulatory
      mean: 15.1
      score: 9.6
      weight: 0.15
    base: 19.39
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 18.57
  coverage:
    artifact_dirs: 11
    catalog_earned: 40.0
    catalog_earned_first_party: 8.0
    catalog_gap: 75.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 53.2
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 11.6
    discoverability: 64.3
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 18.6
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
screenshot: https://apis.io/screenshots/internationalcall-co/internationalcall-co-2026-12-08T220949.png
security:
- kind: domain-security
  name: InternationalCall.co Domain Security
  slug: internationalcall-co-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: internationalcall-co
tags:
- Telephony
- VoIP
- Browser App
- International Calls
- Software-as-a-Service
website: https://internationalcall.co/
---
