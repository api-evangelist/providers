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
  href: https://artifacts.apis.io/force-therapeutics/security/force-therapeutics-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/force-therapeutics-domain-security.yml
- group: design
  href: https://artifacts.apis.io/force-therapeutics/conformance/force-therapeutics-conformance.yml
  title: ''
  type: Conformance
  url: conformance/force-therapeutics-conformance.yml
- group: auth
  title: ''
  type: Compliance
  url: https://www.forcetherapeutics.com/blog/how-force-therapeutics-protects-your-practice-and-patient-data
- group: agent
  href: https://artifacts.apis.io/force-therapeutics/llms/force-therapeutics-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/force-therapeutics-llms.txt
- group: company
  title: ''
  type: Website
  url: https://www.forcetherapeutics.com/
- group: operate
  title: ''
  type: HelpCenter
  url: https://help.forcetherapeutics.com/en/
- group: company
  title: ''
  type: Blog
  url: https://www.forcetherapeutics.com/blog
- group: start
  title: ''
  type: SignUp
  url: https://www.forcetherapeutics.com/book-a-demo
- group: start
  title: ''
  type: Login
  url: https://app.forcetherapeutics.com/login/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.forcetherapeutics.com/terms-and-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.forcetherapeutics.com/privacy-policy
- group: other
  href: https://artifacts.apis.io/force-therapeutics/privacy/force-therapeutics-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/force-therapeutics-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/force-therapeutics/compliance/force-therapeutics-compliance.yml
  title: ''
  type: Attestations
  url: compliance/force-therapeutics-compliance.yml
created: '2026-07-17'
description: Force Therapeutics is a healthcare technology company providing a digital patient-engagement and remote-monitoring platform for surgical and musculoskeletal care. The platform delivers personalized patient education, automated collection of Patient-Reported Outcome Measures (PROMs), preoperative optimization, postoperative recovery management, direct patient messaging, and actionable clinical insights for hospitals, ambulatory surgery centers, and private practices. Force integrates with major EHR systems (Epic, Cerner, MEDITECH, NextGen) through the Redox Connection Network and FHIR/HL7-based workflows rather than a public developer API. The platform is SOC 2 Type II and HIPAA compliant, hosted on Amazon Web Services, and backed by Insight Partners.
image: https://cdn.prod.website-files.com/65e051ecc6c50b11add870c4/660fd50be67707657735bf48_FT%20Icons%202.jpg
layout: provider
modified: '2026-07-19'
name: Force Therapeutics
nav: Providers
network: true
overview: 'Force Therapeutics is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Healthcare, Digital Health, Patient Engagement, and Remote Patient Monitoring.


  Force Therapeutics'' developer surface includes engineering blog, signup flow, and 11 more developer resources.'
random_paper: 29
score:
  band: emerging
  composite: 18.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.46
      facet: regulatory
      mean: 12.1
      score: 15.2
      weight: 0.15
    base: 17.64
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 18.11
  coverage:
    artifact_dirs: 9
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 0.0
  previous_composite: 18.1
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
    score: 15.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/force-therapeutics/force-therapeutics-2026-07-25T214925.png
security:
- kind: domain-security
  name: Force Therapeutics Domain Security
  slug: force-therapeutics-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: force-therapeutics
tags:
- Company
- Healthcare
- Digital Health
- Patient Engagement
- Remote Patient Monitoring
- PROMs
- Surgical Care
- EHR Integration
- HIPAA
website: https://www.forcetherapeutics.com/
---
