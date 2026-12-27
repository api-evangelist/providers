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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 2.5
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 3
common:
- group: other
  href: https://artifacts.apis.io/alga-biosciences/hosts/alga-biosciences-hosts.yml
  title: ''
  type: Hosts
  url: hosts/alga-biosciences-hosts.yml
- group: other
  href: https://artifacts.apis.io/alga-biosciences/vendors/alga-biosciences-vendors.yml
  title: ''
  type: Vendors
  url: vendors/alga-biosciences-vendors.yml
- group: auth
  href: https://artifacts.apis.io/alga-biosciences/security/alga-biosciences-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/alga-biosciences-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.alga.bio/
- group: other
  title: ''
  type: Leadership
  url: https://www.alga.bio/team
- group: operate
  title: ''
  type: Contact
  url: https://www.alga.bio/contact
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/alga-biosciences/
created: '2026-12-09'
description: Alga Biosciences is a Y Combinator-backed (Winter 2022) agriculture and climate company that makes an algae-based cattle feed additive. Fed as a small share of the diet, the supplement supports rumen propionate production and, according to the company, can cut enteric methane emissions from cattle by up to 97% while reducing the feed each animal needs to grow. Alga does not publish a public API, developer portal or developer documentation; its site offers team, application and contact pages for cattle owners.
image: https://cdn.prod.website-files.com/63d1434312f0f9698647687e/63d41d13a407de65a896cd87_Opengraph%20Image.jpg
layout: provider
modified: '2026-12-09'
name: Alga Biosciences
nav: Providers
network: true
overview: Alga Biosciences is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Agriculture, Climate, Methane Reduction, and Livestock.
plans:
- name: Alga Biosciences Plans Pricing
  plan_count: 0
  slug: alga-biosciences-plans-pricing
random_paper: 9
rate_limits:
- limit_count: 0
  name: Alga Biosciences Rate Limits
  slug: alga-biosciences-rate-limits
score:
  band: minimal
  composite: 3.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.85
      facet: regulatory
      mean: 15.1
      score: 2.8
      weight: 0.15
    base: 5.0
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 3.16
  coverage:
    artifact_dirs: 10
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 50.0
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 2.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Alga Biosciences Domain Security
  slug: alga-biosciences-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC
slug: alga-biosciences
tags:
- Company
- Agriculture
- Climate
- Methane Reduction
- Livestock
- Algae
- Animal Feed
- Y Combinator
website: https://www.alga.bio/
---
