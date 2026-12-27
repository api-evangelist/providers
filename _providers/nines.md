---
access_model:
  confidence: low
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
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
artifact_total: 3
common:
- group: auth
  href: https://artifacts.apis.io/nines/security/nines-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/nines-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/nines/plans/nines-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/nines-plans-pricing.yml
- group: company
  title: ''
  type: Website
  url: https://sironamedical.com
- group: company
  title: ''
  type: About
  url: https://sironamedical.com/company
- group: company
  title: ''
  type: Blog
  url: https://sironamedical.com/resources/blog
- group: company
  title: ''
  type: Press
  url: https://sironamedical.com/company/press
- group: commercial
  title: ''
  type: Pricing
  url: https://sironamedical.com/pro
- group: start
  title: ''
  type: SignUp
  url: https://sironamedical.com/see-sirona
- group: agent
  href: https://artifacts.apis.io/nines/llms/nines-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/nines-llms.txt
- group: design
  href: https://artifacts.apis.io/nines/conformance/nines-conformance.yml
  title: ''
  type: Conformance
  url: conformance/nines-conformance.yml
- group: auth
  href: https://artifacts.apis.io/nines/conformance/nines-conformance.yml
  title: ''
  type: Compliance
  url: conformance/nines-conformance.yml
- group: auth
  href: https://artifacts.apis.io/nines/security/nines-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/nines-trust-center.yml
created: '2026-07-17'
description: Nines was a teleradiology and medical-imaging AI startup founded in 2017 and backed by Accel and 8VC (a $16.5M Series A in 2019), co-founded by CEO David Stavens. It built FDA-cleared AI algorithms — NinesAI Emergent Triage (for intracranial hemorrhage and mass effect) and NinesMeasure (a lung-nodule algorithm) — alongside a live teleradiology practice. On 2022-02-18, Sirona Medical acquired Nines' AI technology, clinical data pipeline, machine-learning engines, and key personnel, folding the FDA-cleared devices into RadOS, Sirona's cloud-native Radiology Operating System (reporter, viewer, PACS, worklist, and platform AI). The nines.com domain now redirects to sironamedical.com. There is no public developer API today; a RadOS "Amplify" SDK (TypeScript/Python, REST + streaming APIs, event subscriptions) is on Sirona's roadmap as an early-access program for design partners.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/nines.png
layout: provider
modified: '2026-07-20'
name: Nines
nav: Providers
network: true
overview: 'Nines is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Radiology, Medical Imaging, and Healthcare.


  Nines'' developer surface includes engineering blog, pricing, signup flow, and 9 more developer resources.'
plans:
- name: Nines Plans Pricing
  plan_count: 0
  slug: nines-plans-pricing
random_paper: 21
score:
  band: emerging
  composite: 15.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.6
      facet: regulatory
      mean: 12.1
      score: 16.1
      weight: 0.15
    base: 14.73
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 15.33
  coverage:
    artifact_dirs: 7
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 31.9
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 57.1
    operational_transparency: 0.0
  previous_composite: 15.3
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
    score: 16.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/nines/nines-2026-08-07T185320.png
security:
- kind: domain-security
  name: Nines Domain Security
  slug: nines-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Nines Trust Center
  slug: nines-trust-center
  summary_line: SOC 2 Type II, HIPAA, FDA Class I, ISO 13485, EU MDR
slug: nines
tags:
- Company
- Artificial Intelligence
- Radiology
- Medical Imaging
- Healthcare
- Teleradiology
- DICOM
website: https://sironamedical.com
---
