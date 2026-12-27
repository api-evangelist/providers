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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 18.3
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: design
  href: https://artifacts.apis.io/universal-health-services/json-ld/universal-health-services-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/universal-health-services-context.jsonld
- group: design
  href: https://artifacts.apis.io/universal-health-services/vocabulary/universal-health-services-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/universal-health-services-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/universal-health-services/llms/universal-health-services-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/universal-health-services-llms.txt
- group: agent
  href: https://artifacts.apis.io/universal-health-services/well-known/universal-health-services-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/universal-health-services-well-known.yml
- group: other
  href: https://artifacts.apis.io/universal-health-services/hosts/universal-health-services-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/universal-health-services-hosts.yml
- group: other
  href: https://artifacts.apis.io/universal-health-services/vendors/universal-health-services-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/universal-health-services-vendors.yml
- group: auth
  href: https://artifacts.apis.io/universal-health-services/security/universal-health-services-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/universal-health-services-domain-security.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/uhs
- group: company
  title: ''
  type: Website
  url: https://uhs.com
- group: other
  title: ''
  type: Wikipedia
  url: https://en.wikipedia.org/wiki/Universal_Health_Services
- group: company
  title: ''
  type: Blog
  url: https://uhs.com/feed/
coverage:
  checked: '2026-12-23'
  detail: No public API specifications were found for Universal Health Services.
  evidence:
  - status: 0
    url: https://api.uhs.com/openapi.json
  reason: not-a-software-company
  state: none
created: '2026-05-03'
description: Universal Health Services (UHS) is one of the nation's largest hospital management companies, operating acute care hospitals, behavioral health facilities, and ambulatory care access points across the United States and the United Kingdom. UHS manages approximately 400 facilities across 37 states, Washington DC, and the United Kingdom, providing acute care, behavioral health, and outpatient services. As a healthcare provider, UHS operates under CMS interoperability mandates using HL7 FHIR standards for patient data access.
image: https://www.universal-health-services.com/favicon.ico
jsonld:
- class_count: 10
  name: Universal Health Services Context
  property_count: 13
  slug: universal-health-services-context
layout: provider
modified: '2026-05-03'
name: Universal Health Services
nav: Providers
network: true
overview: 'Universal Health Services is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Healthcare, Hospitals, Behavioral Health, Acute Care, and FHIR.


  The Universal Health Services catalog on APIs.io includes 1 JSON-LD context.


  Universal Health Services'' developer surface includes engineering blog and 10 more developer resources.'
press:
- date: ''
  title: UNIVERSAL HEALTH SERVICES, INC. ANNOUNCES ...
  url: https://www.prnewswire.com/news-releases/universal-health-services-inc-announces-financial-results-for-the-three-month-period-ended-march-31-2026-302754586.html
- date: ''
  title: Stories Archives - Page 32 of 153
  url: https://uhs.com/our-stories/page/32/
- date: ''
  title: Universal Health Services Launches Hippocratic AI's ...
  url: https://uhs.com/news/universal-health-services-launches-hippocratic-ais-generative-ai-healthcare-agents-to-assist-with-post-discharge-patient-engagement/
- date: ''
  title: Advancing Behavioral Health Outcomes Using Innovative ...
  url: https://uhs.com/news/advancing-behavioral-health-outcomes-using-innovative-artificial-intelligence-ai/
- date: ''
  title: UHS News Releases | UHS, King of Prussia, PA
  url: https://uhs.com/news-releases/
random_paper: 13
score:
  band: emerging
  composite: 11.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.18
      facet: regulatory
      mean: 12.1
      score: 10.9
      weight: 0.15
    base: 12.01
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.83
  coverage:
    artifact_dirs: 14
    catalog_earned: 42.5
    catalog_earned_first_party: 0.0
    catalog_gap: 72.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 3.4
  facets:
    access_clarity: 0.0
    contract_governance: 13.6
    contract_quality: 17.5
    developer_ergonomics: 2.3
    discoverability: 55.4
    operational_transparency: 0.0
  previous_composite: 8.4
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 10.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Universal Health Services Domain Security
  slug: universal-health-services-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: universal-health-services
tags:
- Healthcare
- Hospitals
- Behavioral Health
- Acute Care
- FHIR
- Interoperability
- Fortune 500
website: https://uhs.com
---
