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
- description: API documentation is available via the developer portal but no machine‑readable contract was found.
  name: Unite Genomics API
  slug: unite-genomics-api
artifact_total: 2
common:
- group: other
  href: https://artifacts.apis.io/unite-genomics/hosts/unite-genomics-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/unite-genomics-hosts.yml
- group: other
  href: https://artifacts.apis.io/unite-genomics/vendors/unite-genomics-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/unite-genomics-vendors.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.unitegenomics.com/privacy-policy
- group: start
  title: ''
  type: DeveloperPortal
  url: https://portal.unitegenomics.com/
- group: auth
  href: https://artifacts.apis.io/unite-genomics/security/unite-genomics-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/unite-genomics-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://unitegenomics.com
created: '2026-12-24'
description: Unite Genomics provides an AI‑powered health insights platform that enables seamless integration, analysis, and action on patient data. By connecting to over 19,000 health systems, the service accelerates treatment access, drives research insights, and offers comprehensive coverage of the US population. Features include rapid EHR access in under 30 seconds, support for 250,000+ hospitals and clinics, and tools for researchers to derive actionable health intelligence.
layout: provider
modified: '2026-12-24'
name: Unite Genomics
nav: Providers
network: true
overview: Unite Genomics is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Health, Artificial Intelligence, Data Integration, and Research.
random_paper: 7
score:
  band: minimal
  composite: 7.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.14
      facet: regulatory
      mean: 12.1
      score: 4.5
      weight: 0.15
    base: 8.92
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.78
  coverage:
    artifact_dirs: 7
    catalog_earned: 30.0
    catalog_earned_first_party: 0.0
    catalog_gap: 85.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 9.3
    discoverability: 53.6
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 4.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Unite Genomics Domain Security
  slug: unite-genomics-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: unite-genomics
tags:
- Company
- Health
- Artificial Intelligence
- Data Integration
- Research
website: https://unitegenomics.com
---
