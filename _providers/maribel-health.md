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
- group: auth
  href: https://artifacts.apis.io/maribel-health/security/maribel-health-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/maribel-health-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.maribelhealth.com
created: '2026-07-17'
description: Maribel Health provides AI-native operational intelligence for healthcare organizations delivering out-of-facility care, including home health, hospice, hospital-at-home, and community paramedicine programs. Its platform acts as a real-time operational layer that connects clinical workflows, patient records, and financial systems to help provider organizations monitor, coordinate, and control care delivery across settings. Maribel Health is backed by General Catalyst. As of this enrichment pass, no public developer program, API, SDK, or documentation surface was found on the company's website.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/maribel-health.png
layout: provider
modified: '2026-07-20'
name: Maribel Health
nav: Providers
network: true
overview: Maribel Health is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Healthcare, Operational Intelligence, Home Care, and Hospice.
random_paper: 7
score:
  band: minimal
  composite: 3.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.44
      facet: regulatory
      mean: 12.1
      score: 2.5
      weight: 0.15
    base: 4.82
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 3.38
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
  previous_composite: 3.4
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 2.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/maribel-health/maribel-health-2026-07-25T230148.png
security:
- kind: domain-security
  name: Maribel Health Domain Security
  slug: maribel-health-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: maribel-health
tags:
- Company
- Healthcare
- Operational Intelligence
- Home Care
- Hospice
- Community Paramedicine
- Artificial Intelligence
- Care Coordination
- Health IT
website: https://www.maribelhealth.com
---
