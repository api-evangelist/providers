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
api_count: 0
artifact_total: 1
common:
- group: agent
  href: https://artifacts.apis.io/dallmeier/llms/dallmeier-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/dallmeier-llms.txt
- group: other
  href: https://artifacts.apis.io/dallmeier/hosts/dallmeier-hosts.yml
  title: ''
  type: Hosts
  url: hosts/dallmeier-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.dallmeier.com/terms-and-conditions
- group: operate
  title: ''
  type: Support
  url: https://support.dallmeier.com/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.dallmeier.com/privacy-protection
- group: auth
  href: https://artifacts.apis.io/dallmeier/security/dallmeier-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/dallmeier-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.dallmeier.com
- group: company
  title: ''
  type: Blog
  url: https://www.dallmeier.com/about-us/dallmeier-blog
coverage:
  checked: '2026-11-09'
  detail: No public API contracts were found after probing api.dallmeier.com and related well-known paths.
  evidence:
  - status: 0
    url: https://api.dallmeier.com/openapi.json
  reason: tenant-only
  state: none
created: '2026-11-09'
description: Dallmeier electronic is a German technology company providing video security solutions for safe cities, airports, industry, logistics and casinos worldwide. Their portfolio includes cameras, storage, transmission, intelligent video analysis and customized video management systems, focusing on GDPR‑compliant surveillance and IoT integration.
image: https://www.dallmeier.com/var/www/typo3/public//fileadmin/_processed_/a/9/csm_BlogHeader_Cybersecurity_1200px_630px_240514-1_61c168aaa6.jpg
layout: provider
modified: '2026-11-09'
name: Dallmeier electronic
nav: Providers
network: true
overview: 'Dallmeier electronic is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Video Security, Surveillance, IoT, GDPR, and Germany.


  Dallmeier electronic''s developer surface includes support, engineering blog, and 6 more developer resources.'
random_paper: 23
score:
  band: minimal
  composite: 9.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.66
      facet: regulatory
      mean: 15.1
      score: 10.7
      weight: 0.15
    base: 10.34
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.68
  coverage:
    artifact_dirs: 10
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - germany
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - dach
    - europe
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 9.7
  provenance:
    mcp: unknown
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
  name: Dallmeier electronic Domain Security
  slug: dallmeier-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: dallmeier
tags:
- Video Security
- Surveillance
- IoT
- GDPR
- Germany
website: https://www.dallmeier.com
---
