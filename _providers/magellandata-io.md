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
  score: 10.6
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: commercial
  href: https://artifacts.apis.io/magellandata-io/plans/magellandata-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/magellandata-io-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/magellandata-io/llms/magellandata-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/magellandata-io-llms.txt
- group: agent
  href: https://artifacts.apis.io/magellandata-io/well-known/magellandata-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/magellandata-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/magellandata-io/hosts/magellandata-io-hosts.yml
  title: ''
  type: Hosts
  url: hosts/magellandata-io-hosts.yml
- group: other
  href: https://artifacts.apis.io/magellandata-io/vendors/magellandata-io-vendors.yml
  title: ''
  type: Vendors
  url: vendors/magellandata-io-vendors.yml
- group: company
  title: ''
  type: Blog
  url: https://blog.magellandata.io/
- group: auth
  href: https://artifacts.apis.io/magellandata-io/security/magellandata-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/magellandata-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://magellandata.io/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.magellandata.io/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.magellandata.io/
- group: commercial
  title: ''
  type: Pricing
  url: https://magellandata.io/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://magellandata.io/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://magellandata.io/privacy-policy
- group: operate
  title: ''
  type: Support
  url: https://help.magellandata.io/
coverage:
  checked: '2026-11-17'
  detail: Documentation pages are JavaScript-rendered and no machine‑readable OpenAPI, GraphQL, AsyncAPI or WSDL contracts were found.
  evidence:
  - status: 200
    url: https://docs.magellandata.io/
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-17'
description: Magellan Data provides corporate ownership intelligence for AI agents, offering an API to retrieve parent companies, private equity backers, corporate families, and portfolio siblings across thousands of companies. Users can obtain free credits, access batch processing, and integrate ownership data into workflows without needing complex logins or CSV exports.
image: https://magellandata.io/og-image-v3.png
layout: provider
modified: '2026-11-17'
name: Magellan Data
nav: Providers
network: true
overview: 'Magellan Data is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Data, Ownership, and Artificial Intelligence.


  Magellan Data''s developer surface includes engineering blog, documentation, API reference, pricing, support, and 9 more developer resources.'
plans:
- name: Magellan Data Plans Pricing
  plan_count: 10
  slug: magellandata-io-plans-pricing
random_paper: 24
score:
  band: emerging
  composite: 19.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.3
      facet: regulatory
      mean: 15.1
      score: 13.1
      weight: 0.15
    base: 19.52
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 19.22
  coverage:
    artifact_dirs: 12
    catalog_earned: 34.0
    catalog_earned_first_party: 12.0
    catalog_gap: 81.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 23.3
    discoverability: 46.4
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 19.2
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 13.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/magellandata-io/magellandata-io-2026-12-08T225730.png
security:
- kind: domain-security
  name: Magellan Data Domain Security
  slug: magellandata-io-domain-security
  summary_line: TLSv1.3 · DMARC
slug: magellandata-io
tags:
- Company
- Data
- Ownership
- Artificial Intelligence
website: https://magellandata.io/
---
