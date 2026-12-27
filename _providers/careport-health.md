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
  href: https://artifacts.apis.io/careport-health/security/careport-health-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/careport-health-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://careporthealth.com
- group: company
  title: ''
  type: Blog
  url: https://careporthealth.com/resources/blog/
- group: operate
  title: ''
  type: Support
  url: https://careporthealth.com/contact-support/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://careporthealth.com/privacy-policy/
- group: start
  title: ''
  type: Login
  url: https://guide.careporthealth.com/sign_in
- group: other
  href: https://artifacts.apis.io/careport-health/privacy/careport-health-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/careport-health-privacy-policy.yml
created: '2026-07-17'
description: CarePort Health, powered by WellSky, is a healthcare technology company providing care coordination and patient transition management across the entire care continuum. Its platform connects hospitals, health systems, ACOs, physician groups, payers, and post-acute providers to manage discharge planning, referrals, transitions of care, emergency department optimization, utilization and authorization management, and value-based programs. Products include Guide, Connect, Insight, Care Management, Transition, Referral Management, Intake, and Discharge, with EHR integrations for Epic and Cerner. CarePort reports covering 14M lives across roughly 2,000 hospitals in 43 U.S. states. It was added to the API Evangelist network as a portfolio lead (500 Global, Techstars); no public developer API, developer portal, or documentation surface was found during enrichment.
image: https://careporthealth.com/wp-content/uploads/2023/12/lives-covered.png
layout: provider
modified: '2026-07-18'
name: Careport Health
nav: Providers
network: true
overview: 'Careport Health is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Healthcare, Care Coordination, Discharge Planning, and Post-Acute Care.


  Careport Health''s developer surface includes engineering blog, support, and 5 more developer resources.'
random_paper: 19
score:
  band: minimal
  composite: 9.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.96
      facet: regulatory
      mean: 12.1
      score: 5.7
      weight: 0.15
    base: 10.9
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.94
  coverage:
    artifact_dirs: 7
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 23.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 9.9
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 5.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/careport-health/careport-health-2026-07-25T204555.png
security:
- kind: domain-security
  name: Careport Health Domain Security
  slug: careport-health-domain-security
  summary_line: TLSv1.3 · DMARC
slug: careport-health
tags:
- Company
- Healthcare
- Care Coordination
- Discharge Planning
- Post-Acute Care
- Transitional Care
- Health IT
- Interoperability
- Value-Based Care
- Referral Management
- Utilization Management
website: https://careporthealth.com
---
