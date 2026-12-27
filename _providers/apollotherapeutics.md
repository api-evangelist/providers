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
  href: https://artifacts.apis.io/apollotherapeutics/hosts/apollotherapeutics-hosts.yml
  title: ''
  type: Hosts
  url: hosts/apollotherapeutics-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.apollotx.com/legal-notice/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.apollotx.com/privacy-policy/
- group: company
  title: ''
  type: Newsroom
  url: https://www.apollotx.com/news/
- group: other
  title: ''
  type: Leadership
  url: https://www.apollotx.com/team/
- group: auth
  href: https://artifacts.apis.io/apollotherapeutics/security/apollotherapeutics-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/apollotherapeutics-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.apollotx.com
- group: commercial
  href: https://artifacts.apis.io/apollotherapeutics/terms/apollotherapeutics-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/apollotherapeutics-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/apollotherapeutics/privacy/apollotherapeutics-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/apollotherapeutics-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/apollotherapeutics/eligibility/apollotherapeutics-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/apollotherapeutics-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/apollotherapeutics/data-license/apollotherapeutics-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/apollotherapeutics-data-license.yml
coverage:
  checked: 2026-09-25
  detail: Apollotherapeutics is a biopharmaceutical company with no public API surface documented.
  evidence:
  - status: 200
    url: https://www.apollotx.com
  reason: not-a-software-company
  state: none
created: '2026-09-25'
description: Apollotherapeutics is a portfolio biopharmaceutical company focused on translating breakthroughs in biology and basic medical research into innovative medicines. With over 20 active therapeutic programs across multiple disease areas, it operates in Cambridge, Oxford, Boston, and Chicago, backed by specialist investors. The company offers a scalable R&D platform and in-licenses clinical-stage programs to accelerate growth.
layout: provider
modified: '2026-09-25'
name: Apollotherapeutics
nav: Providers
network: true
overview: Apollotherapeutics is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Biopharma, Portfolio, R&D, and Investor.
random_paper: 24
score:
  band: minimal
  composite: 10.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.66
      facet: regulatory
      mean: 15.1
      score: 10.7
      weight: 0.15
    base: 10.78
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.12
  coverage:
    artifact_dirs: 13
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 29.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 10.1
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
screenshot: https://apis.io/screenshots/apollotherapeutics/apollotherapeutics-2026-10-11T095947.png
security:
- kind: domain-security
  name: Apollotherapeutics Domain Security
  slug: apollotherapeutics-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: apollotherapeutics
tags:
- Company
- Biopharma
- Portfolio
- R&D
- Investor
website: https://www.apollotx.com
---
