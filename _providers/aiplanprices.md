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
    mcp_server: false
    mcp_tool_quality: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
    oss_agent_tooling: na
    pagination_ratio: na
    protected_resource_metadata: false
    rate_limit_signal: false
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 0.0
  scored_at: '2026-12-12'
api_count: 0
artifact_total: 2
common:
- group: commercial
  href: https://artifacts.apis.io/aiplanprices/plans/aiplanprices-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/aiplanprices-plans-pricing.yml
- group: other
  href: https://artifacts.apis.io/aiplanprices/hosts/aiplanprices-hosts.yml
  title: ''
  type: Hosts
  url: hosts/aiplanprices-hosts.yml
- group: other
  href: https://artifacts.apis.io/aiplanprices/vendors/aiplanprices-vendors.yml
  title: ''
  type: Vendors
  url: vendors/aiplanprices-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://aiplanprices.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://aiplanprices.com/privacy
- group: auth
  href: https://artifacts.apis.io/aiplanprices/security/aiplanprices-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/aiplanprices-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://aiplanprices.com
- group: docs
  title: ''
  type: Documentation
  url: https://aiplanprices.com/data
coverage:
  checked: '2026-12-05'
  detail: Documentation page provides pricing data in HTML but no machine‑readable API spec.
  evidence:
  - status: 200
    url: https://aiplanprices.com/data
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-05'
description: AI Plan Prices aggregates and publishes up‑to‑date pricing information for a wide range of AI tools and services, including large language models, image generators, and AI‑powered development platforms. The site tracks daily price changes, usage limits, and plan details for over twenty vendors, providing a historical record of how costs evolve over time. This data helps developers, businesses, and researchers compare options and budget AI workloads effectively.
image: https://aiplanprices.com/og.png
layout: provider
modified: '2026-12-05'
name: AI Plan Prices
nav: Providers
network: true
overview: 'AI Plan Prices is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Pricing, Tools, and Data.


  AI Plan Prices'' developer surface includes documentation and 7 more developer resources.'
plans:
- name: AI Plan Prices Plans Pricing
  plan_count: 13
  slug: aiplanprices-plans-pricing
random_paper: 15
score:
  band: emerging
  composite: 14.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.17
      facet: regulatory
      mean: 15.1
      score: 7.3
      weight: 0.15
    base: 15.2
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.03
  coverage:
    artifact_dirs: 9
    catalog_earned: 39.0
    catalog_earned_first_party: 12.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 42.6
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
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 7.3
  schema_version: 0.35.0
  scored_at: '2026-12-12'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/aiplanprices/aiplanprices-2026-12-08T092247.png
security:
- kind: domain-security
  name: AI Plan Prices Domain Security
  slug: aiplanprices-domain-security
  summary_line: TLSv1.3 · DMARC
slug: aiplanprices
tags:
- Company
- Artificial Intelligence
- Pricing
- Tools
- Data
- Aggregator
website: https://aiplanprices.com
---
