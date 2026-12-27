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
artifact_total: 2
common:
- group: company
  title: ''
  type: Website
  url: https://ferrumhealth.com
- group: company
  title: ''
  type: Blog
  url: https://44308974.hs-sites.com/ferrum-health-blog
- group: operate
  title: ''
  type: Support
  url: https://www.ferrumhealth.com/contact-us
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.ferrumhealth.com/privacy-policy
- group: auth
  href: https://artifacts.apis.io/ferrum-health/security/ferrum-health-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/ferrum-health-trust-center.yml
- group: auth
  title: ''
  type: Compliance
  url: https://app.drata.com/trust/c68fe3bd-9955-4410-a324-c18c407d03a5/
- group: design
  href: https://artifacts.apis.io/ferrum-health/conformance/ferrum-health-conformance.yml
  title: ''
  type: Conformance
  url: conformance/ferrum-health-conformance.yml
- group: auth
  href: https://artifacts.apis.io/ferrum-health/security/ferrum-health-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ferrum-health-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/ferrum-health/well-known/ferrum-health-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/ferrum-health-well-known.yml
- group: agent
  href: https://artifacts.apis.io/ferrum-health/llms/ferrum-health-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/ferrum-health-llms.txt
created: '2026-07-17'
description: Ferrum Health is a healthcare AI governance company whose AI Governance Suite lets health systems deploy, validate, orchestrate, and monitor clinical AI models securely behind their own firewall, without protected health information leaving the health system. The vendor-neutral, privately deployed platform integrates once with existing EMR, PACS, and worklist infrastructure, then routes every clinical AI model — FDA-cleared, CE-marked, open-source, or homegrown — through a single secure path via its Deployment Fabric, curates 60+ applications in its Model Hub across radiology, cardiology, oncology, neurology, and musculoskeletal specialties, and continuously links predictions, ground truth, and outcomes for bias and drift detection through its Observability Lens. It is SOC 2 Type II, ISO 27001, HIPAA, and GDPR aligned, and is used by Sutter Health, Carle Health, and 250+ sites.
image: https://cdn.prod.website-files.com/68dab5010b8629fb1e89546e/6910cd4eae66f90dd22eaad3_Ferrum_Social-preview.jpg
layout: provider
modified: '2026-07-19'
name: Ferrum Health
nav: Providers
network: true
overview: 'Ferrum Health is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Healthcare AI, Clinical AI, AI Governance, and Medical Imaging.


  Ferrum Health''s developer surface includes engineering blog, support, and 8 more developer resources.'
random_paper: 12
score:
  band: minimal
  composite: 10.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.63
      facet: regulatory
      mean: 12.1
      score: 7.9
      weight: 0.15
    base: 10.74
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.11
  coverage:
    artifact_dirs: 8
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 12.8
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 55.4
    operational_transparency: 0.0
  previous_composite: 10.1
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    - jurisdiction: US
      standard: hipaa
    jurisdictions_satisfied: 2
    matched_via: tags
    regime: Health
    regime_id: health
    score: 7.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/ferrum-health/ferrum-health-2026-07-25T214349.png
security:
- kind: domain-security
  name: Ferrum Health Domain Security
  slug: ferrum-health-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: trust-center
  name: Ferrum Health Trust Center
  slug: ferrum-health-trust-center
  summary_line: SOC 2, ISO 27001
slug: ferrum-health
tags:
- Company
- Healthcare AI
- Clinical AI
- AI Governance
- Medical Imaging
- Radiology
- Patient Safety
- Machine Learning
- Healthcare
- Compliance
website: https://ferrumhealth.com
---
