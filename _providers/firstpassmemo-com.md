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
    agentic_access: derived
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
  score: 1.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 1
  human_in_the_loop: 0
  name: firstpassmemo-com Agentic Access
  operation_count: 1
  slug: firstpassmemo-com-agentic-access
  summary_line: 1 operation · 1 acting
api_count: 1
apis:
- description: Red-flag check for small online-business listings. Stateless free endpoint.
  name: FirstPass Memo Listing Check API
  slug: firstpass-memo-listing-check-api
artifact_total: 5
common:
- group: agent
  href: https://artifacts.apis.io/firstpassmemo-com/agentic-access/firstpassmemo-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/firstpassmemo-com-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/firstpassmemo-com/plans/firstpassmemo-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/firstpassmemo-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/firstpassmemo-com/rules/firstpassmemo-com-rules.yml
  title: ''
  type: Spectral
  url: rules/firstpassmemo-com-rules.yml
- group: design
  href: https://artifacts.apis.io/firstpassmemo-com/conformance/firstpassmemo-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/firstpassmemo-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/firstpassmemo-com/llms/firstpassmemo-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/firstpassmemo-com-llms.txt
- group: other
  href: https://artifacts.apis.io/firstpassmemo-com/hosts/firstpassmemo-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/firstpassmemo-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/firstpassmemo-com/vendors/firstpassmemo-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/firstpassmemo-com-vendors.yml
- group: commercial
  title: ''
  type: Pricing
  url: https://firstpassmemo.com/pricing/
- group: docs
  title: ''
  type: Documentation
  url: https://firstpassmemo.com/guides/
- group: docs
  title: ''
  type: APIReference
  url: https://firstpassmemo.com/llms.txt
- group: auth
  href: https://artifacts.apis.io/firstpassmemo-com/security/firstpassmemo-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/firstpassmemo-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://firstpassmemo.com/
created: '2026-11-08'
description: FirstPass Memo provides a free red‑flag checker and paid first‑pass memos for business‑for‑sale listings. It reads the listing text in the browser, flags inconsistencies and compares the listing against buyer‑set criteria, delivering the memo to buyers within 24 hours. After the first free memo, each additional memo costs $79 and is aimed at buyers considering listings priced between $10 k and $150 k.
image: https://firstpassmemo.com/og/home.png
layout: provider
modified: '2026-11-08'
name: firstpassmemo-com
nav: Providers
network: true
overview: 'firstpassmemo-com is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Red‑flag checker, Business For Sale, Deal screening, and Buyer tools.


  The firstpassmemo-com catalog on APIs.io includes 1 Spectral governance ruleset.


  firstpassmemo-com''s developer surface includes pricing, documentation, API reference, and 9 more developer resources.'
plans:
- name: firstpassmemo-com Plans Pricing
  plan_count: 2
  slug: firstpassmemo-com-plans-pricing
random_paper: 25
rules:
- authorship: generated
  effective_rule_count: 69
  extends:
  - spectral:oas
  name: firstpassmemo-com API Rules
  rule_count: 28
  severity_counts:
    error: 26
    hint: 0
    info: 1
    warn: 1
  slug: firstpassmemo-com-rules
score:
  band: emerging
  composite: 15.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.23
      facet: regulatory
      mean: 15.1
      score: 6.9
      weight: 0.15
    base: 16.97
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 15.74
  coverage:
    artifact_dirs: 12
    catalog_earned: 44.5
    catalog_earned_first_party: 8.0
    catalog_gap: 70.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 25.5
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 16.3
    discoverability: 64.3
    operational_transparency: 0.0
  previous_composite: 15.7
  provenance:
    agentic_access: derived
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
security:
- kind: domain-security
  name: firstpassmemo-com Domain Security
  slug: firstpassmemo-com-domain-security
  summary_line: TLSv1.3 · DMARC
slug: firstpassmemo-com
tags:
- Red‑flag checker
- Business For Sale
- Deal screening
- Buyer tools
website: https://firstpassmemo.com/
---
