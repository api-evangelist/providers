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
    agentic_commerce: false
    auth_clarity: bearer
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
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 15.1
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://public-api-pigvision.agrovision.com
  baseurl_source: declared
  description: AgroVision API as documented publicly. Contract generated from the documentation by API Evangelist (2026-12-07); not the provider's own document.
  name: AgroVision API
  slug: agrovision-com-api
artifact_total: 3
common:
- group: design
  href: https://artifacts.apis.io/agrovision-com/rules/agrovision-com-rules.yml
  title: ''
  type: Spectral
  url: rules/agrovision-com-rules.yml
- group: design
  href: https://artifacts.apis.io/agrovision-com/vocabulary/agrovision-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/agrovision-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/agrovision-com/conformance/agrovision-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/agrovision-com-conformance.yml
- group: other
  href: https://artifacts.apis.io/agrovision-com/hosts/agrovision-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/agrovision-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/agrovision-com/vendors/agrovision-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/agrovision-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://agrovision.com/terms-conditions/
- group: operate
  title: ''
  type: Support
  url: https://help.agrovision.com/en/support/home
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://agrovision.com/privacy-policy/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developers.agrovision.com/support/home
- group: docs
  title: ''
  type: Documentation
  url: https://developers.agrovision.com/
- group: auth
  href: https://artifacts.apis.io/agrovision-com/security/agrovision-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/agrovision-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://agrovision.com
created: '2026-12-06'
description: AgroVision develops agricultural software solutions since 1986, offering data-driven tools for pigs, cows, crops, finance and formulation. Their platform helps farmers and agribusinesses make smarter decisions, improve efficiency and adapt to market changes. AgroVision serves clients worldwide with future‑proof, knowledge‑driven applications and a focus on adaptive, farmer‑centric technology.
image: https://agrovision.com/wp-content/uploads/2024/10/AgroVision-logo-icon-outline.png
layout: provider
modified: '2026-12-06'
name: AgroVision
nav: Providers
network: true
overview: 'AgroVision is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Agriculture, Software, Data, and Farming.


  The AgroVision catalog on APIs.io includes 1 Spectral governance ruleset.


  AgroVision''s developer surface includes support, documentation, and 10 more developer resources.'
random_paper: 13
rules:
- authorship: generated
  effective_rule_count: 67
  extends:
  - spectral:oas
  name: AgroVision API Rules
  rule_count: 26
  severity_counts:
    error: 24
    hint: 0
    info: 1
    warn: 1
  slug: agrovision-com-rules
score:
  band: emerging
  composite: 20.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.05
      facet: regulatory
      mean: 15.1
      score: 15.4
      weight: 0.15
    base: 20.69
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 20.73
  coverage:
    artifact_dirs: 14
    catalog_earned: 42.8
    catalog_earned_first_party: 0.0
    catalog_gap: 72.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 22.0
    contract_quality: 13.5
    developer_ergonomics: 23.3
    discoverability: 66.1
    operational_transparency: 0.0
  previous_composite: 20.7
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 15.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/agrovision-com/agrovision-com-2026-12-08T091948.png
security:
- kind: domain-security
  name: AgroVision Domain Security
  slug: agrovision-com-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: agrovision-com
tags:
- Company
- Agriculture
- Software
- Data
- Farming
website: https://agrovision.com
---
