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
    agentic_commerce: platform
    auth_clarity: false
    cli: na
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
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
  score: 6.1
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: auth
  title: ''
  type: Security
  url: https://clarity.com/vdp
- group: agent
  href: https://artifacts.apis.io/meati/llms/meati-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/meati-llms.txt
- group: agent
  href: https://artifacts.apis.io/meati/well-known/meati-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/meati-well-known.yml
- group: other
  href: https://artifacts.apis.io/meati/hosts/meati-hosts.yml
  title: ''
  type: Hosts
  url: hosts/meati-hosts.yml
- group: other
  href: https://artifacts.apis.io/meati/vendors/meati-vendors.yml
  title: ''
  type: Vendors
  url: vendors/meati-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.meati.com/policies/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.meati.com/policies/privacy-policy
- group: company
  title: ''
  type: Newsroom
  url: https://www.meati.com/blogs/news
- group: auth
  href: https://artifacts.apis.io/meati/security/meati-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/meati-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/meati/security/meati-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/meati-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.meati.com/
coverage:
  checked: '2026-12-15'
  detail: The homepage returns a JavaScript shell with no machine‑readable API documentation.
  evidence:
  - status: 200
    url: https://www.meati.com/
  reason: js-rendered-docs
  state: unreadable
created: '2026-12-15'
description: Meati Foods creates sustainable, mycelium‑based vegan meat products that deliver high‑quality protein with a low environmental footprint. Their product line includes classic cutlets, crispy cutlets, steaks, and breakfast patties, all made from nutrient‑rich fungal mycelium. The company emphasizes clean ingredients, plant‑based nutrition, and innovative food technology to offer meat‑like texture and flavor without animal agriculture.
layout: provider
modified: '2026-12-15'
name: Meati Foods
nav: Providers
network: true
overview: Meati Foods is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Vegan Meat, Mycelium, and Sustainable Food.
random_paper: 8
score:
  band: minimal
  composite: 10.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.14
      facet: regulatory
      mean: 15.1
      score: 22.7
      weight: 0.15
    base: 9.1
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.24
  coverage:
    artifact_dirs: 9
    catalog_earned: 20.0
    catalog_earned_first_party: 0.0
    catalog_gap: 95.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 44.6
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 10.2
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 22.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Meati Foods Domain Security
  slug: meati-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Meati Foods Vulnerability Disclosure
  slug: meati-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: meati
tags:
- Vegan Meat
- Mycelium
- Sustainable Food
website: https://www.meati.com/
---
