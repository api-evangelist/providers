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
- description: Brayer provides mockup generation tools via a web interface; no public machine‑readable API contract was found.
  name: Brayer API
  slug: brayer-api
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/usebrayer-com/plans/usebrayer-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/usebrayer-com-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/usebrayer-com/llms/usebrayer-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/usebrayer-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/usebrayer-com/well-known/usebrayer-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/usebrayer-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/usebrayer-com/hosts/usebrayer-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/usebrayer-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/usebrayer-com/vendors/usebrayer-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/usebrayer-com-vendors.yml
- group: auth
  href: https://artifacts.apis.io/usebrayer-com/security/usebrayer-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/usebrayer-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://usebrayer.com/
- group: docs
  title: ''
  type: Documentation
  url: https://usebrayer.com/guides
- group: start
  title: ''
  type: Login
  url: https://usebrayer.com/account
- group: commercial
  title: ''
  type: Pricing
  url: https://usebrayer.com/pricing
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://usebrayer.com/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://usebrayer.com/terms
coverage:
  checked: '2026-11-27'
  detail: The provider's documentation pages contain no machine‑readable OpenAPI, AsyncAPI, GraphQL, gRPC, or WSDL specifications despite thorough probing.
  evidence:
  - status: 0
    url: https://api.usebrayer.com/openapi.json
  - status: 0
    url: https://api.usebrayer.com/openapi.yaml
  - status: 0
    url: https://api.usebrayer.com/swagger.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-27'
description: Brayer is an online mockup studio that lets users create free device mockups, website screenshots, posters, and launch graphics directly in the browser. The service operates without sign‑up or watermarks, keeping images local by default. It is developed by Álex Coca in Córdoba, Spain, and offers a range of mockup generators for websites, iPhone, posters, and more, aiming to simplify design workflows for creators and marketers.
image: https://usebrayer.com/brand/og.png
layout: provider
modified: '2026-11-27'
name: Brayer
nav: Providers
network: true
overview: 'Brayer is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Design, Mockup, No Watermark, and Web App.


  Brayer''s developer surface includes documentation, pricing, and 10 more developer resources.'
plans:
- name: Brayer Plans Pricing
  plan_count: 3
  slug: usebrayer-com-plans-pricing
random_paper: 22
score:
  band: emerging
  composite: 18.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.83
      facet: regulatory
      mean: 15.1
      score: 9.6
      weight: 0.15
    base: 19.74
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 18.92
  coverage:
    artifact_dirs: 9
    catalog_earned: 39.0
    catalog_earned_first_party: 12.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 9.3
    discoverability: 55.4
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 18.9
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
  name: Brayer Domain Security
  slug: usebrayer-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: usebrayer-com
tags:
- Design
- Mockup
- No Watermark
- Web App
website: https://usebrayer.com/
---
