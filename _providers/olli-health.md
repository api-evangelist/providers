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
  url: https://ollihomehealth.ai/
- group: company
  title: ''
  type: Blog
  url: https://ollihomehealth.ai/resources
- group: operate
  title: ''
  type: Support
  url: mailto:support@ollihomehealth.ai
- group: auth
  title: ''
  type: Compliance
  url: https://ollihomehealth.ai/compliance
- group: design
  href: https://artifacts.apis.io/olli-health/conformance/olli-health-conformance.yml
  title: ''
  type: Conformance
  url: conformance/olli-health-conformance.yml
- group: auth
  href: https://artifacts.apis.io/olli-health/security/olli-health-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/olli-health-domain-security.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/olli-home-health/
- group: other
  href: https://artifacts.apis.io/olli-health/compliance/olli-health-compliance.yml
  title: ''
  type: Attestations
  url: compliance/olli-health-compliance.yml
created: '2026-07-17'
description: Olli Health is an AI-powered managed service for home health agencies that automates medical coding and OASIS (clinical assessment) and Plan of Care quality review. It pairs clinical artificial intelligence with certified human coders to ingest patient documentation (faxes, handwritten notes, and digital records), produce ICD-10 coding and OASIS review, and push approvals back into existing EHR workflows. The company reports 98%+ accuracy, roughly 4x faster turnaround, and about half the cost of traditional coding vendors, serving 100+ agencies and 200,000+ patients. Olli Health is HIPAA compliant, SOC 2 certified, and its OASIS/Plan of Care quality review service is CHAP Verified. Added to the API Evangelist network as a Techstars portfolio company; as of this enrichment pass Olli Health publishes no public API, developer portal, or machine-readable API specification.
image: https://framerusercontent.com/assets/gdAG4olJkmijT8aV4XP1GXPo.png
layout: provider
modified: '2026-07-20'
name: Olli Health
nav: Providers
network: true
overview: 'Olli Health is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Healthcare, Home Care, Medical Coding, and OASIS.


  Olli Health''s developer surface includes engineering blog, support, and 6 more developer resources.'
random_paper: 27
score:
  band: minimal
  composite: 10.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.38
      facet: regulatory
      mean: 12.1
      score: 9.6
      weight: 0.15
    base: 10.52
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.15
  coverage:
    artifact_dirs: 7
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 10.6
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 10.1
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: US
      standard: hipaa
    jurisdictions_satisfied: 1
    matched_via: tags
    regime: Health
    regime_id: health
    score: 9.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/olli-health/olli-health-2026-08-07T190121.png
security:
- kind: domain-security
  name: Olli Health Domain Security
  slug: olli-health-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: olli-health
tags:
- Company
- Healthcare
- Home Care
- Medical Coding
- OASIS
- Artificial Intelligence
- Clinical Documentation
- Revenue Cycle
website: https://ollihomehealth.ai/
---
