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
- group: company
  title: ''
  type: Website
  url: https://www.stoketalent.com/
- group: auth
  href: https://artifacts.apis.io/stoke-talent/security/stoke-talent-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/stoke-talent-domain-security.yml
created: '2026-07-17'
description: Stoke Talent is a Freelance Management System (FMS) that lets enterprises source, onboard, manage, and pay external freelancers and contractors in one place while handling worker classification, contracts, tax, legal, and compliance. Founded in Israel and backed by Battery Ventures, Stoke was acquired by Fiverr in November 2021 for roughly $95M and subsequently rebranded as Fiverr Enterprise, now offered under the Fiverr Pro / Fiverr Enterprise product line. As of this enrichment pass the company publishes no public developer API, API reference, SDKs, or webhook documentation; this profile is maintained for network completeness.
image: https://kinlane-productions2.s3.amazonaws.com/api-evangelist-site/company-logos/stoke-talent.png
layout: provider
modified: '2026-07-21'
name: Stoke Talent
nav: Providers
network: true
overview: Stoke Talent is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Freelance Management, Contingent Workforce, Contractor Management, and Human Resources.
random_paper: 3
score:
  band: minimal
  composite: 2.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.55
      facet: regulatory
      mean: 19.5
      score: 2.5
      weight: 0.15
    base: 4.82
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 2.27
  coverage:
    artifact_dirs: 3
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 2.3
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 2.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Stoke Talent Domain Security
  slug: stoke-talent-domain-security
  summary_line: DMARC
slug: stoke-talent
tags:
- Company
- Freelance Management
- Contingent Workforce
- Contractor Management
- Human Resources
- Compliance
- Payments
- Fiverr Enterprise
website: https://www.stoketalent.com/
---
