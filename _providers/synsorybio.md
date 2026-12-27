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
  href: https://artifacts.apis.io/synsorybio/hosts/synsorybio-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/synsorybio-hosts.yml
- group: auth
  href: https://artifacts.apis.io/synsorybio/security/synsorybio-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/synsorybio-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.synsorybio.com/
coverage:
  checked: '2026-12-24'
  detail: SynsoryBio is a preclinical synthetic-biology therapeutics startup whose only web presence is a one-page Google Sites site (www.synsorybio.com) with a tagline and no developer, docs, API or SDK links; robots.txt and sitemap.xml 404 and api.synsorybio.com exposed no contract.
  evidence:
  - status: 200
    url: https://www.synsorybio.com/
  - status: 404
    url: https://www.synsorybio.com/robots.txt
  - status: 404
    url: https://www.synsorybio.com/sitemap.xml
  reason: not-a-software-company
  state: none
created: '2026-12-23'
description: SynsoryBio is a Boston synthetic-biology startup (Y Combinator Winter 2024) developing "if-then" gated protein therapeutics that sense where they are in the body and only activate at diseased tissue, aiming to widen the therapeutic window of potent drugs for cancer and autoimmune disease. Its website is a single Google Sites page; it publishes no developer program, API, SDK or machine-readable contract.
image: https://lh7-us.googleusercontent.com/sitesv-images-rt/APXyLQecx7os9uXL58LksWe3-iPGGqv8Qg5TITuBV5kBXNq1lf-ZWDPjh-wK6-w0F0DpXw52l-GZLhaAB4bxJyNQ1f5XRD2pNVTLAgusGFfVXYwv2jqT_eXze08OrkMtJUXpwj8qJPl050Bb7Ein6-nwe21wuUi7DIxjeWWEgh_x7dgLpqa5H0Ln_7u5A-CFcmf8AqfEzgpU2hyOjitoPuXE2IKd1RS0tHUbrT8YFBQc=w1280
layout: provider
modified: '2026-12-24'
name: SynsoryBio
nav: Providers
network: true
overview: SynsoryBio is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Biotechnology, Synthetic Biology, Therapeutics, and Oncology.
plans:
- name: SynsoryBio Plans Pricing
  plan_count: 0
  slug: synsorybio-plans-pricing
random_paper: 1
rate_limits:
- limit_count: 0
  name: SynsoryBio Rate Limits
  slug: synsorybio-rate-limits
score:
  band: minimal
  composite: 2.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.93
      facet: regulatory
      mean: 15.1
      score: 2.2
      weight: 0.15
    base: 4.82
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 2.89
  coverage:
    artifact_dirs: 7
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
    discoverability: 48.2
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
  name: SynsoryBio Domain Security
  slug: synsorybio-domain-security
  summary_line: TLSv1.3 · DMARC
slug: synsorybio
tags:
- Company
- Biotechnology
- Synthetic Biology
- Therapeutics
- Oncology
- Protein Engineering
website: https://www.synsorybio.com/
---
