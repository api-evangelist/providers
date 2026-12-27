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
- description: API for UAE Juris legal intelligence platform
  name: UAE Juris API
  slug: uae-juris-api
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/uaejuris-com/plans/uaejuris-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/uaejuris-com-plans-pricing.yml
- group: other
  href: https://artifacts.apis.io/uaejuris-com/hosts/uaejuris-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/uaejuris-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/uaejuris-com/vendors/uaejuris-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/uaejuris-com-vendors.yml
- group: auth
  href: https://artifacts.apis.io/uaejuris-com/security/uaejuris-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/uaejuris-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://uaejuris.com/
- group: docs
  title: ''
  type: Documentation
  url: https://uaejuris.com/docs
- group: docs
  title: ''
  type: APIReference
  url: https://uaejuris.com/docs
- group: commercial
  title: ''
  type: Pricing
  url: https://uaejuris.com/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://uaejuris.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://uaejuris.com/privacy
- group: operate
  title: ''
  type: Support
  url: https://uaejuris.com/contact
coverage:
  detail: Docs are served as a JavaScript-heavy site with no accessible OpenAPI or other machine‑readable contract.
  evidence:
  - status: 200
    url: https://uaejuris.com/docs
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-27'
description: UAE Juris provides a centralized, citation‑backed legal intelligence platform for the United Arab Emirates. It offers a comprehensive corpus covering federal, Dubai, Abu Dhabi, DIFC and ADGM law, accessible via an MCP server and API. Users can integrate the service with AI tools such as Claude, ChatGPT, Microsoft 365 Copilot, Google Gemini, and Cursor to retrieve legal answers with verifiable citations. Subscriptions include unlimited MCP access and a set number of chatbot questions per month, with options to purchase additional queries. The platform targets law firms, in‑house legal teams, government entities, academics, and developers.
image: https://uaejuris.com/opengraph-image.png?acbbb23e69b7c925
layout: provider
modified: '2026-11-27'
name: UAE Juris
nav: Providers
network: true
overview: 'UAE Juris is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Legal Tech, Artificial Intelligence, United Arab Emirates, Law, and Citations.


  UAE Juris'' developer surface includes documentation, API reference, pricing, support, and 7 more developer resources.'
plans:
- name: UAE Juris Plans Pricing
  plan_count: 1
  slug: uaejuris-com-plans-pricing
random_paper: 36
score:
  band: emerging
  composite: 17.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.23
      facet: regulatory
      mean: 15.1
      score: 6.9
      weight: 0.15
    base: 18.41
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 17.18
  coverage:
    artifact_dirs: 8
    catalog_earned: 40.0
    catalog_earned_first_party: 8.0
    catalog_gap: 75.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 20.9
    discoverability: 57.1
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-arab-emirates
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - mena
    - middle-east
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 17.2
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 6.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: UAE Juris Domain Security
  slug: uaejuris-com-domain-security
  summary_line: TLSv1.3
slug: uaejuris-com
tags:
- Legal Tech
- Artificial Intelligence
- United Arab Emirates
- Law
- Citations
website: https://uaejuris.com/
---
