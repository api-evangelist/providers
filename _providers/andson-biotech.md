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
  href: https://artifacts.apis.io/andson-biotech/hosts/andson-biotech-hosts.yml
  title: ''
  type: Hosts
  url: hosts/andson-biotech-hosts.yml
- group: auth
  href: https://artifacts.apis.io/andson-biotech/security/andson-biotech-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/andson-biotech-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://andsonbiotech.com/
- group: company
  title: ''
  type: Blog
  url: https://andsonbiotech.com/resources/
- group: operate
  title: ''
  type: Support
  url: https://andsonbiotech.com/contact-us/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://andsonbiotech.com/privacy-policy/
created: '2026-12-09'
description: Andson Biotech Inc. is an Atlanta-based, Y Combinator-backed biotechnology company that builds tools to broaden access to mass spectrometry for advanced biotherapeutics. Its DynaChip X1 is a benchtop device built on proprietary microfluidic chip technology. It performs rapid, automated online buffer exchange to simplify mass spec sample preparation, including native MS and CDMS workflows. The company was co-founded by CEO Dr. Mason Chilmonczyk and Professor Andrei Fedorov out of Georgia Tech research. It publishes no public API or developer documentation.
image: https://andsonbiotech.com/wp-content/uploads/2025/05/Andson-OG.jpg
layout: provider
modified: '2026-12-09'
name: Andson Biotech
nav: Providers
network: true
overview: 'Andson Biotech is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Biotechnology, Mass Spectrometry, Microfluidics, and Sample Preparation.


  Andson Biotech''s developer surface includes engineering blog, support, and 4 more developer resources.'
plans:
- name: Andson Biotech Plans Pricing
  plan_count: 0
  slug: andson-biotech-plans-pricing
random_paper: 22
rate_limits:
- limit_count: 0
  name: Andson Biotech Rate Limits
  slug: andson-biotech-rate-limits
score:
  band: minimal
  composite: 6.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.04
      facet: regulatory
      mean: 12.1
      score: 5.2
      weight: 0.15
    base: 7.92
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 6.89
  coverage:
    artifact_dirs: 10
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 48.2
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
    matched_via: tags
    regime: Health
    regime_id: health
    score: 5.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Andson Biotech Domain Security
  slug: andson-biotech-domain-security
  summary_line: TLSv1.3 · DMARC
slug: andson-biotech
tags:
- Company
- Biotechnology
- Mass Spectrometry
- Microfluidics
- Sample Preparation
- Biotherapeutics
- Life Sciences
website: https://andsonbiotech.com/
---
