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
  href: https://artifacts.apis.io/ambient-clinical-analytics/security/ambient-clinical-analytics-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ambient-clinical-analytics-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://ambientclinical.com/
- group: company
  title: ''
  type: Blog
  url: https://ambientclinical.com/category/blog/
- group: company
  title: ''
  type: BlogRSS
  url: https://ambientclinical.com/feed/
- group: operate
  title: ''
  type: Support
  url: https://ambientclinical.com/contact/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://ambientclinical.com/ambient-clinical-analytics-privacy-policy/
- group: other
  title: ''
  type: Publications
  url: https://ambientclinical.com/publications/
- group: design
  href: https://artifacts.apis.io/ambient-clinical-analytics/conformance/ambient-clinical-analytics-conformance.yml
  title: ''
  type: Conformance
  url: conformance/ambient-clinical-analytics-conformance.yml
- group: agent
  href: https://artifacts.apis.io/ambient-clinical-analytics/llms/ambient-clinical-analytics-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/ambient-clinical-analytics-llms.txt
- group: other
  href: https://artifacts.apis.io/ambient-clinical-analytics/privacy/ambient-clinical-analytics-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/ambient-clinical-analytics-privacy-policy.yml
coverage:
  checked: '2026-08-06'
  detail: Ambient Clinical Analytics sells an FDA-cleared bedside EMR "bolt-on" whose hospital integration is performed by third-party data-integration partners, so the marketing WordPress site is the entire public surface — no api., developer., docs., portal. or app. subdomain of ambientclinical.com resolves in DNS, and the site names no interoperability standard (no HL7, no FHIR) anywhere.
  evidence:
  - status: 200
    url: https://ambientclinical.com/installation/
  - status: 404
    url: https://ambientclinical.com/openapi.json
  - status: 404
    url: https://ambientclinical.com/.well-known/agent-card.json
  - status: 404
    url: https://ambientclinical.com/llms.txt
  - status: 404
    url: https://api.github.com/orgs/ambient-clinical-analytics
  reason: no-developer-program
  state: none
created: '2026-08-06'
description: Ambient Clinical Analytics is a Rochester, Minnesota clinical decision support company spun out of Mayo Clinic in 2013 and operating from the Mayo Clinic Business Accelerator. Its AWARE Patient Surveillance and AWARE Sepsis DART products are FDA Class II cleared, EMR-agnostic "bolt-on" dashboards that apply more than 1,200 licensed Mayo Clinic rules and algorithms to live patient data, delivering point-of-care data visualization, situational awareness of a patient's total condition, and smart notifications for conditions such as sepsis across ICU, tele-ICU and remote patient monitoring settings. Deployment is carried out by third-party EMR data-integration partners rather than by hospital IT; the company publishes no public developer program, API documentation, or machine-readable API contract.
image: https://ambientclinical.com/wp-content/themes/ambient/images/content/logo-color.png
layout: provider
modified: '2026-08-06'
name: Ambient Clinical Analytics
nav: Providers
network: true
overview: 'Ambient Clinical Analytics is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Healthcare, Clinical Decision Support, Patient Monitoring, and Sepsis.


  Ambient Clinical Analytics'' developer surface includes engineering blog, support, and 8 more developer resources.'
random_paper: 25
score:
  band: minimal
  composite: 10.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.68
      facet: regulatory
      mean: 12.1
      score: 7.6
      weight: 0.15
    base: 10.96
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.29
  coverage:
    artifact_dirs: 9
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
    developer_ergonomics: 7.0
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 10.3
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 7.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/ambient-clinical-analytics/ambient-clinical-analytics-2026-08-07T161316.png
security:
- kind: domain-security
  name: Ambient Clinical Analytics Domain Security
  slug: ambient-clinical-analytics-domain-security
  summary_line: TLSv1.3 · DMARC
slug: ambient-clinical-analytics
tags:
- Company
- Healthcare
- Clinical Decision Support
- Patient Monitoring
- Sepsis
- Medical Devices
- Electronic Health Records
- Analytics
- Tele-ICU
website: https://ambientclinical.com/
---
