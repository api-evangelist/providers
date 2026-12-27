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
  href: https://artifacts.apis.io/tricares/hosts/tricares-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/tricares-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.tricares.com/terms-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.tricares.com/privacy-policy
- group: company
  title: ''
  type: Newsroom
  url: https://www.tricares.com/news
- group: auth
  href: https://artifacts.apis.io/tricares/security/tricares-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/tricares-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.tricares.com
coverage:
  checked: '2026-12-23'
  detail: No public API documentation or machine-readable contracts were found on tricares.com or api.tricares.com.
  evidence:
  - status: 0
    url: https://api.tricares.com/openapi.json
  reason: no-developer-program
  state: none
created: '2026-12-23'
description: TRiCares GmbH is a German-based health technology company focused on providing integrated care solutions. It offers a platform that connects patients, caregivers, and healthcare providers to streamline medical services, data sharing, and telehealth interactions. The company emphasizes data security, compliance with European health regulations, and user-friendly interfaces for both clinicians and patients. Through its services, TRiCares aims to improve care coordination, reduce administrative burdens, and enhance patient outcomes across the healthcare ecosystem.
layout: provider
modified: '2026-12-23'
name: TRiCares GmbH
nav: Providers
network: true
overview: TRiCares GmbH is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Healthcare, Platform, Telehealth, Data Security, and Germany.
random_paper: 21
score:
  band: minimal
  composite: 7.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.78
      facet: regulatory
      mean: 12.1
      score: 6.9
      weight: 0.15
    base: 8.04
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.26
  coverage:
    artifact_dirs: 6
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 46.4
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 6.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: TRiCares GmbH Domain Security
  slug: tricares-domain-security
  summary_line: TLSv1.3 · DMARC
slug: tricares
tags:
- Healthcare
- Platform
- Telehealth
- Data Security
- Germany
- Company
website: https://www.tricares.com
---
