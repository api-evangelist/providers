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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: signal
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
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 23.8
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: API documentation hosted at docs.blinka.co
  name: Blinka API
  slug: blinka-api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/blinka/llms/blinka-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/blinka-llms.txt
- group: other
  href: https://artifacts.apis.io/blinka/a2a/blinka-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/blinka-a2a.yml
- group: agent
  href: https://artifacts.apis.io/blinka/well-known/blinka-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/blinka-well-known.yml
- group: other
  href: https://artifacts.apis.io/blinka/hosts/blinka-hosts.yml
  title: ''
  type: Hosts
  url: hosts/blinka-hosts.yml
- group: other
  href: https://artifacts.apis.io/blinka/vendors/blinka-vendors.yml
  title: ''
  type: Vendors
  url: vendors/blinka-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://docs.blinka.co/legal/terms-of-service
- group: operate
  title: ''
  type: Support
  url: https://help.blinka.co/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://docs.blinka.co/legal/privacy-policy
- group: docs
  title: ''
  type: Documentation
  url: https://docs.blinka.co/
- group: auth
  href: https://artifacts.apis.io/blinka/security/blinka-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/blinka-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://blinka.co
coverage:
  detail: Docs are served as a JavaScript-rendered site with no machine‑readable spec.
  evidence:
  - status: 200
    url: https://docs.blinka.co
  reason: js-rendered-docs
  state: unreadable
created: '2026-12-10'
description: Blinka provides banking and treasury services for global companies, offering USD accounts, global payments, Visa Infinite cards, and comprehensive financial management tools. Their platform enables businesses to manage finances across borders, streamline payments, and access corporate card solutions, all through a modern API-driven experience.
image: https://blinka.co/favicons/og-image.png?v=2
layout: provider
modified: '2026-12-10'
name: Blinka
nav: Providers
network: true
overview: 'Blinka is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Banking, Payments, Treasury, Cards, and Financial Technology.


  Blinka''s developer surface includes support, documentation, and 9 more developer resources.'
random_paper: 25
score:
  band: emerging
  composite: 11.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.69
      facet: regulatory
      mean: 19.5
      score: 14.9
      weight: 0.15
    base: 12.63
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.94
  coverage:
    artifact_dirs: 8
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 14.0
    discoverability: 64.3
    operational_transparency: 0.0
  previous_composite: 11.9
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 14.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Blinka Domain Security
  slug: blinka-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: blinka
tags:
- Banking
- Payments
- Treasury
- Cards
- Financial Technology
- Global Payments
- Stablecoins
website: https://blinka.co
---
