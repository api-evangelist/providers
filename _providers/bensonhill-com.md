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
- group: other
  href: https://artifacts.apis.io/bensonhill-com/hosts/bensonhill-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/bensonhill-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/bensonhill-com/vendors/bensonhill-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/bensonhill-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://confluence.ag/legal/terms-of-use/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://confluence.ag/legal/privacy-policy/
- group: auth
  href: https://artifacts.apis.io/bensonhill-com/security/bensonhill-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/bensonhill-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: http://bensonhill.com
coverage:
  checked: '2026-12-10'
  detail: 'Identity guard (roadmap#1203): the record names Benson Hill *, but the body the pass wrote describes a different business -- the recorded name ''Benson Hill *'' was replaced with ''Confluence Genetics'', which shares nothing with it'
  evidence:
  - status: 200
    url: https://confluence.ag
  reason: domain-reassigned
  state: none
created: '2026-12-10'
description: 'Benson Hill * is a company surfaced via the API Evangelist harvest backlog (source: vc-portfolio; backed by gv) and added to the network as a stub for full-pipeline profiling.'
image: https://confluence.ag/wp-content/uploads/2025/08/08262025-Confluence-Turkey-Release-Image-scaled.jpg
layout: provider
modified: '2026-12-10'
name: Benson Hill *
nav: Providers
network: true
overview: Benson Hill * is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company.
random_paper: 34
score:
  band: minimal
  composite: 5.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.66
      facet: regulatory
      mean: 15.1
      score: 10.7
      weight: 0.15
    base: 6.44
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 5.78
  coverage:
    artifact_dirs: 5
    catalog_earned: 17.0
    catalog_earned_first_party: 0.0
    catalog_gap: 98.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 30.4
    operational_transparency: 0.0
  previous_composite: 5.8
  provenance: null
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
  name: Benson Hill * Domain Security
  slug: bensonhill-com-domain-security
  summary_line: TLSv1.3 · DMARC
slug: bensonhill-com
tags:
- Company
website: http://bensonhill.com
---
