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
    agent_skills: documented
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
  score: 0.4
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: 'Business verification (KYB) for Africa: search, company records and decision-ready verification verdicts.'
  name: Fylings API
  slug: fylings-api
artifact_total: 4
common:
- group: commercial
  href: https://artifacts.apis.io/fylings-com/plans/fylings-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/fylings-com-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/fylings-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/fylings-com/conformance/fylings-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/fylings-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/fylings-com/llms/fylings-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/fylings-com-llms.txt
- group: other
  href: https://artifacts.apis.io/fylings-com/hosts/fylings-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/fylings-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/fylings-com/vendors/fylings-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/fylings-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://fylings.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://fylings.com/privacy
- group: company
  title: ''
  type: Newsroom
  url: https://fylings.com/press
- group: auth
  href: https://artifacts.apis.io/fylings-com/security/fylings-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/fylings-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://fylings.com/
- group: docs
  title: ''
  type: APIReference
  url: https://fylings.com/api
- group: commercial
  title: ''
  type: Pricing
  url: https://fylings.com/pricing
- group: company
  title: ''
  type: Blog
  url: https://fylings.com/blog
created: '2026-11-09'
description: Fylings is an African company‑intelligence platform that enables users to search, verify and monitor businesses across official company registries throughout Africa. It aggregates public register data into clean company pages, providing source citations, last‑checked dates and confidence signals, and offers API access for automated KYB verification and data enrichment.
image: https://fylings.com/og.png
layout: provider
modified: '2026-11-09'
name: Fylings
nav: Providers
network: true
overview: 'Fylings is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, African, Intelligence, KYB, and Data.


  Fylings'' developer surface includes API reference, pricing, engineering blog, and 11 more developer resources.'
plans:
- name: Fylings Plans Pricing
  plan_count: 4
  slug: fylings-com-plans-pricing
random_paper: 8
score:
  band: emerging
  composite: 20.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.3
      facet: regulatory
      mean: 15.1
      score: 13.1
      weight: 0.15
    base: 20.46
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 20.16
  coverage:
    artifact_dirs: 16
    catalog_earned: 49.0
    catalog_earned_first_party: 12.0
    catalog_gap: 66.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 4.5
    contract_quality: 0.0
    developer_ergonomics: 11.0
    discoverability: 75.0
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - africa
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 20.2
  provenance:
    conformance: derived
    mcp: unknown
    skills: derived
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
screenshot: https://apis.io/screenshots/fylings-com/fylings-com-2026-12-08T211155.png
security:
- kind: domain-security
  name: Fylings Domain Security
  slug: fylings-com-domain-security
  summary_line: TLSv1.3 · DMARC
skill_count: 1
skills:
- name: get-company
  slug: fylings-com-get-company
  url: https://artifacts.apis.io/fylings-com/skills/fylings-com-get-company.md
slug: fylings-com
tags:
- Company
- African
- Intelligence
- KYB
- Data
website: https://fylings.com/
---
