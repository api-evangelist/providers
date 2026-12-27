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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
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
  score: 18.9
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Tinylawn provides an AI‑powered receptionist service but does not expose a public developer API.
  name: Tinylawn API
  slug: tinylawn-api
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/gettinylawn-com/plans/gettinylawn-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/gettinylawn-com-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/gettinylawn-com/llms/gettinylawn-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/gettinylawn-com-llms.txt
- group: auth
  href: https://artifacts.apis.io/gettinylawn-com/well-known/gettinylawn-com-help-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/gettinylawn-com-help-security.txt
- group: agent
  href: https://artifacts.apis.io/gettinylawn-com/well-known/gettinylawn-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/gettinylawn-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/gettinylawn-com/hosts/gettinylawn-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/gettinylawn-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/gettinylawn-com/vendors/gettinylawn-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/gettinylawn-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://gettinylawn.com/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://gettinylawn.com/privacy/
- group: commercial
  title: ''
  type: Pricing
  url: https://gettinylawn.com/pricing/
- group: start
  title: ''
  type: Login
  url: https://accounts.gettinylawn.com/sign-in
- group: company
  title: ''
  type: Blog
  url: https://gettinylawn.com/blog/
- group: docs
  title: ''
  type: Documentation
  url: https://help.gettinylawn.com/
- group: auth
  href: https://artifacts.apis.io/gettinylawn-com/security/gettinylawn-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/gettinylawn-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://gettinylawn.com/
coverage:
  checked: '2026-11-10'
  detail: OpenAPI spec endpoint https://api.gettinylawn.com/openapi.json returns a 301 redirect with no spec, and no other machine‑readable contract was found despite documentation pages.
  evidence:
  - status: 301
    url: https://api.gettinylawn.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-10'
description: Tinylawn provides an AI-powered receptionist and answering service for landscaping and pest control businesses, handling calls 24/7, qualifying leads, capturing requested timing, and sending intake details to existing tools. It offers a free 14‑day trial with no credit card required, aiming to streamline field service communications and improve customer engagement.
image: https://gettinylawn.com/og-default.png
layout: provider
modified: '2026-11-10'
name: Tinylawn
nav: Providers
network: true
overview: 'Tinylawn is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Receptionist, Landscaping, Pest Control, and Software-as-a-Service.


  Tinylawn''s developer surface includes pricing, engineering blog, documentation, and 11 more developer resources.'
plans:
- name: Tinylawn Plans Pricing
  plan_count: 4
  slug: gettinylawn-com-plans-pricing
random_paper: 10
score:
  band: emerging
  composite: 24.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.78
      facet: regulatory
      mean: 15.1
      score: 20.3
      weight: 0.15
    base: 23.4
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 24.18
  coverage:
    artifact_dirs: 11
    catalog_earned: 44.0
    catalog_earned_first_party: 12.0
    catalog_gap: 71.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 11.6
    discoverability: 75.0
    operational_transparency: 9.5
  previous_composite: 24.2
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 20.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/gettinylawn-com/gettinylawn-com-2026-12-08T212229.png
security:
- kind: domain-security
  name: Tinylawn Domain Security
  slug: gettinylawn-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: gettinylawn-com
tags:
- Artificial Intelligence
- Receptionist
- Landscaping
- Pest Control
- Software-as-a-Service
website: https://gettinylawn.com/
---
