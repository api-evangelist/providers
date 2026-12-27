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
  href: https://artifacts.apis.io/yoneda-research/plans/yoneda-research-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/yoneda-research-plans-pricing.yml
- group: other
  href: https://artifacts.apis.io/yoneda-research/hosts/yoneda-research-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/yoneda-research-hosts.yml
- group: other
  href: https://artifacts.apis.io/yoneda-research/vendors/yoneda-research-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/yoneda-research-vendors.yml
- group: auth
  href: https://artifacts.apis.io/yoneda-research/security/yoneda-research-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/yoneda-research-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.y0n3da.xyz/
coverage:
  checked: '2026-12-24'
  detail: www.y0n3da.xyz is a Vercel-hosted single-page app for a biobank/plasma business whose rendered "Documentation" link goes to a six-step how-it-works marketing page; it serves the same 845-byte shell for /llms.txt, /robots.txt and unknown paths, names no developer docs, API reference, SDK or contract, and the YC profile links only this site.
  evidence:
  - status: 200
    url: https://www.y0n3da.xyz/
  - status: 200
    url: https://www.y0n3da.xyz/how-it-works
  - status: 200
    url: https://www.y0n3da.xyz/llms.txt
  reason: no-developer-program
  state: none
created: '2026-12-24'
description: Yoneda Research, trading as Y0N3DA, is a Nairobi, Kenya based biobank and biotech company (Y Combinator W20) that preserves biological materials in its Giga facilities, licenses African samples and genetic data to researchers through its African Genome program, collects plasma and manufactures plasma-derived medicines in Africa, and runs managed long-term preservation for pharmaceutical, research, industrial and government customers. It publishes no public developer API.
layout: provider
modified: '2026-12-24'
name: Yoneda Research
nav: Providers
network: true
overview: Yoneda Research is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Biobanking, Biotechnology, Genomics, Plasma, and Preservation Services.
plans:
- name: Yoneda Research Plans Pricing
  plan_count: 1
  slug: yoneda-research-plans-pricing
random_paper: 10
score:
  band: minimal
  composite: 5.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.93
      facet: regulatory
      mean: 15.1
      score: 2.2
      weight: 0.15
    base: 7.86
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 5.93
  coverage:
    artifact_dirs: 7
    catalog_earned: 33.0
    catalog_earned_first_party: 8.0
    catalog_gap: 82.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 44.6
    operational_transparency: 0.0
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 2.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Yoneda Research Domain Security
  slug: yoneda-research-domain-security
  summary_line: TLSv1.3 · HSTS
slug: yoneda-research
tags:
- Biobanking
- Biotechnology
- Genomics
- Plasma
- Preservation Services
- Research Support
website: https://www.y0n3da.xyz/
---
