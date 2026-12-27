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
- description: Explore Redihealth's solutions for rural hospitals, including chargemaster optimization, denials management, clinical reporting, and analytics.
  name: Redihealth API
  slug: redihealth-api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/redihealth/llms/redihealth-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/redihealth-llms.txt
- group: other
  href: https://artifacts.apis.io/redihealth/hosts/redihealth-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/redihealth-hosts.yml
- group: other
  href: https://artifacts.apis.io/redihealth/vendors/redihealth-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/redihealth-vendors.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://redihealth.com/privacy-policy/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/redihealth
- group: auth
  href: https://artifacts.apis.io/redihealth/security/redihealth-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/redihealth-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://redihealth.com
created: '2026-12-20'
description: REDi Health provides data analytics solutions for rural and underserved healthcare organizations. Their platform aggregates and analyzes operational, financial, and clinical data to help providers improve revenue cycle management, reduce denials, and enhance overall efficiency. By integrating with existing health IT systems, REDi Health delivers actionable insights while adhering to privacy and security standards, aiming to make high‑quality care more accessible and affordable across the United States.
image: https://redihealth.com/wp-content/uploads/2026/01/yes-300x300.png
layout: provider
modified: '2026-12-20'
name: Redihealth
nav: Providers
network: true
overview: Redihealth is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Healthcare, Data Analytics, Rural Health, Revenue Cycle, and Cloud Integration.
random_paper: 10
score:
  band: minimal
  composite: 7.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.23
      facet: regulatory
      mean: 12.1
      score: 3.9
      weight: 0.15
    base: 8.75
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.52
  coverage:
    artifact_dirs: 8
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
    discoverability: 64.3
    operational_transparency: 4.8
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
    score: 3.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Redihealth Domain Security
  slug: redihealth-domain-security
  summary_line: TLSv1.3 · DMARC
slug: redihealth
tags:
- Healthcare
- Data Analytics
- Rural Health
- Revenue Cycle
- Cloud Integration
- Company
website: https://redihealth.com
---
