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
api_count: 0
artifact_total: 2
common:
- group: commercial
  href: https://artifacts.apis.io/tiana-co-com/plans/tiana-co-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/tiana-co-com-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/tiana-co-com/llms/tiana-co-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/tiana-co-com-llms.txt
- group: other
  href: https://artifacts.apis.io/tiana-co-com/hosts/tiana-co-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/tiana-co-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/tiana-co-com/vendors/tiana-co-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/tiana-co-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.tiana-co.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.tiana-co.com/privacy
- group: docs
  title: ''
  type: Documentation
  url: https://www.tiana-co.com/guides
- group: auth
  href: https://artifacts.apis.io/tiana-co-com/security/tiana-co-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/tiana-co-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://tiana-co.com/
coverage:
  detail: the company publishes no developer documentation host and no machine-readable contract on its own domain
  evidence:
  - status: null
    url: https://www.tiana-co.com/api/mcp
  - status: 200
    url: https://tiana-co.com/
  reason: no-developer-program
  state: none
created: '2026-11-26'
description: Tiana & Co. provides import intelligence for small importers, offering free checks for CPSC certification needs, supplier screening against forced‑labor and sanctions lists, and tools to draft certificates. All findings are cited to government sources, with no subscription required.
image: https://www.tiana-co.com/opengraph-image?5d810fdeea0088a6
layout: provider
modified: '2026-11-26'
name: Tiana & Co.
nav: Providers
network: true
overview: 'Tiana & Co. is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Import Intelligence, Customs Compliance, and Small Importers.


  Tiana & Co.''s developer surface includes documentation and 8 more developer resources.'
plans:
- name: Tiana & Co. Plans Pricing
  plan_count: 1
  slug: tiana-co-com-plans-pricing
random_paper: 24
score:
  band: emerging
  composite: 12.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.66
      facet: regulatory
      mean: 15.1
      score: 10.7
      weight: 0.15
    base: 13.3
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.64
  coverage:
    artifact_dirs: 9
    catalog_earned: 30.0
    catalog_earned_first_party: 8.0
    catalog_gap: 85.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 34.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 9.3
    discoverability: 46.4
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 12.6
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Tiana & Co. Domain Security
  slug: tiana-co-com-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: tiana-co-com
tags:
- Import Intelligence
- Customs Compliance
- Small Importers
website: https://tiana-co.com/
---
