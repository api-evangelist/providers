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
api_count: 1
apis:
- description: API reference not publicly documented; no machine‑readable specification discovered.
  name: Shennon Bio API
  slug: shennon-bio-api
artifact_total: 2
common:
- group: other
  href: https://artifacts.apis.io/shennon-bio/hosts/shennon-bio-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/shennon-bio-hosts.yml
- group: other
  href: https://artifacts.apis.io/shennon-bio/vendors/shennon-bio-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/shennon-bio-vendors.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.shennonbio.com/privacy-policy
- group: other
  title: ''
  type: Leadership
  url: https://www.shennonbio.com/team
- group: auth
  href: https://artifacts.apis.io/shennon-bio/security/shennon-bio-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/shennon-bio-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.shennonbio.com/
created: '2026-12-21'
description: Shennon Bio is a biotechnology company focused on developing precision T‑cell engager immunotherapies for solid tumors. Leveraging a platform that combines ultra‑high‑throughput microfluidics functional screening, computational binder design, and predictive safety assessment, the company targets cancers such as small‑cell lung cancer, ovarian cancer, and hepatocellular carcinoma. Their integrated approach spans target discovery to preclinical development, aiming to create highly selective and safer therapeutic candidates.
image: https://cdn.prod.website-files.com/63ff68441c6616feb46f90e3/6980f5b06b90eba9daab08c5_Social%20Preview.png
layout: provider
modified: '2026-12-21'
name: Shennon Bio
nav: Providers
network: true
overview: Shennon Bio is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Biotechnology, Immunotherapy, T-Cell Engagers, Oncology, and Precision Medicine.
random_paper: 0
score:
  band: minimal
  composite: 6.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.38
      facet: regulatory
      mean: 15.1
      score: 5.9
      weight: 0.15
    base: 7.59
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 6.21
  coverage:
    artifact_dirs: 6
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 58.9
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
    score: 5.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Shennon Bio Domain Security
  slug: shennon-bio-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: shennon-bio
tags:
- Biotechnology
- Immunotherapy
- T-Cell Engagers
- Oncology
- Precision Medicine
website: https://www.shennonbio.com/
---
