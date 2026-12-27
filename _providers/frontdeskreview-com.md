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
    consent_identity: deployed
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
    well_known_catalog: true
  schema_version: '0.2'
  score: 4.9
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Read‑only API providing pricing and specification data for software and hardware categories.
  name: Front Desk Review API
  slug: front-desk-review-api
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/frontdeskreview-com/plans/frontdeskreview-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/frontdeskreview-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/frontdeskreview-com/conformance/frontdeskreview-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/frontdeskreview-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/frontdeskreview-com/llms/frontdeskreview-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/frontdeskreview-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/frontdeskreview-com/well-known/frontdeskreview-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/frontdeskreview-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/frontdeskreview-com/hosts/frontdeskreview-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/frontdeskreview-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/frontdeskreview-com/vendors/frontdeskreview-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/frontdeskreview-com-vendors.yml
- group: commercial
  title: ''
  type: Pricing
  url: https://frontdeskreview.com/call-tracking/pricing/
- group: docs
  title: ''
  type: Documentation
  url: https://frontdeskreview.com/guides/
- group: start
  title: ''
  type: GettingStarted
  url: https://frontdeskreview.com/glossary/setup-fee/
- group: docs
  title: ''
  type: APIReference
  url: https://frontdeskreview.com/llms.txt
- group: auth
  href: https://artifacts.apis.io/frontdeskreview-com/security/frontdeskreview-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/frontdeskreview-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://frontdeskreview.com/
created: '2026-11-08'
description: The Front Desk Review is an independent, provenance‑first price & spec index covering 7,489 products and tools. Every figure is sourced to the public page it was captured from and dated, maintained by an editorial team to one rule — a null beats a guess. The site provides detailed pricing, specifications, and capabilities for front‑office software, ensuring transparency and accuracy for local‑service businesses.
image: https://frontdeskreview.com/og.png
layout: provider
modified: '2026-11-08'
name: The Front Desk Review
nav: Providers
network: true
overview: 'The Front Desk Review is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Data, Pricing, Software, Transparency, and Front Office.


  The Front Desk Review''s developer surface includes pricing, documentation, getting-started guide, API reference, and 8 more developer resources.'
plans:
- name: The Front Desk Review Plans Pricing
  plan_count: 55
  slug: frontdeskreview-com-plans-pricing
random_paper: 38
score:
  band: emerging
  composite: 19.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.23
      facet: regulatory
      mean: 15.1
      score: 6.9
      weight: 0.15
    base: 20.24
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 19.01
  coverage:
    artifact_dirs: 12
    catalog_earned: 49.0
    catalog_earned_first_party: 12.0
    catalog_gap: 66.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 34.0
    contract_governance: 4.5
    contract_quality: 0.0
    developer_ergonomics: 27.9
    discoverability: 73.2
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 19.0
  provenance:
    conformance: derived
    mcp: derived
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
screenshot: https://apis.io/screenshots/frontdeskreview-com/frontdeskreview-com-2026-12-08T210901.png
security:
- kind: domain-security
  name: The Front Desk Review Domain Security
  slug: frontdeskreview-com-domain-security
  summary_line: TLSv1.3 · DMARC
slug: frontdeskreview-com
tags:
- Data
- Pricing
- Software
- Transparency
- Front Office
website: https://frontdeskreview.com/
---
