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
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 18.3
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: agent
  href: https://artifacts.apis.io/mersana/llms/mersana-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/mersana-llms.txt
- group: agent
  href: https://artifacts.apis.io/mersana/well-known/mersana-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/mersana-well-known.yml
- group: other
  href: https://artifacts.apis.io/mersana/hosts/mersana-hosts.yml
  title: ''
  type: Hosts
  url: hosts/mersana-hosts.yml
- group: other
  href: https://artifacts.apis.io/mersana/vendors/mersana-vendors.yml
  title: ''
  type: Vendors
  url: vendors/mersana-vendors.yml
- group: auth
  href: https://artifacts.apis.io/mersana/security/mersana-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/mersana-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.dayonebio.com
- group: docs
  title: ''
  type: Documentation
  url: https://www.dayonebio.com
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.dayonebio.com/terms-of-use/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.dayonebio.com/privacy-notice
- group: operate
  title: ''
  type: Support
  url: https://www.dayonebio.com/our-company/contact-us/
created: '2026-10-22'
description: Mersana is a biotechnology company focused on developing innovative therapies for pediatric and adult cancers. It aims to accelerate drug development through advanced platforms and collaborations, targeting unmet medical needs in oncology.
image: https://www.dayonebio.com/wp-content/uploads/2025/01/image-9.png
layout: provider
modified: '2026-10-22'
name: Mersana
nav: Providers
network: true
overview: 'Mersana is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Biotechnology, Oncology, Therapeutics, Clinical Trials, and Company.


  Mersana''s developer surface includes documentation, support, and 8 more developer resources.'
random_paper: 23
score:
  band: emerging
  composite: 11.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.15
      facet: regulatory
      mean: 12.1
      score: 13.1
      weight: 0.15
    base: 11.74
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.89
  coverage:
    artifact_dirs: 8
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
    developer_ergonomics: 14.0
    discoverability: 55.4
    operational_transparency: 0.0
  previous_composite: 11.9
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 13.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/mersana/mersana-2026-11-03T135504.png
security:
- kind: domain-security
  name: Mersana Domain Security
  slug: mersana-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: mersana
tags:
- Biotechnology
- Oncology
- Therapeutics
- Clinical Trials
- Company
website: https://www.dayonebio.com
---
