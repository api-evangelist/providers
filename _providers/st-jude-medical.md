---
access_model:
  confidence: low
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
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
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_server: false
    mcp_tool_quality: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
    pagination_ratio: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 0.6
  scored_at: '2026-11-28'
api_count: 1
apis:
- description: 'The Merlin.net Patient Care Network is Abbott''s (formerly St. Jude Medical''s) remote cardiac monitoring platform. It allows clinicians to receive scheduled transmissions and daily alert notifications '
  name: Merlin.net Patient Care Network API
  slug: merlin-net
artifact_total: 9
common:
- group: commercial
  href: https://artifacts.apis.io/st-jude-medical/plans/st-jude-medical-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/st-jude-medical-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/st-jude-medical/rate-limits/st-jude-medical-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/st-jude-medical-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/st-jude-medical/finops/st-jude-medical-finops.yml
  title: ''
  type: FinOps
  url: finops/st-jude-medical-finops.yml
- group: auth
  href: https://artifacts.apis.io/st-jude-medical/security/st-jude-medical-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/st-jude-medical-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.cardiovascular.abbott/us/en/home.html
- group: company
  title: ''
  type: Website
  url: https://www.st-jude-medical.com
- group: company
  title: ''
  type: Website
  url: https://www.abbott.com
- group: docs
  title: ''
  type: Documentation
  url: https://www.cardiovascular.abbott/us/en/hcp/products/cardiac-rhythm-management/connectivity-remote-care/merlin-patient-care-network.html
- group: design
  href: https://artifacts.apis.io/st-jude-medical/json-ld/st-jude-medical-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/st-jude-medical-context.jsonld
- group: docs
  href: https://artifacts.apis.io/st-jude-medical/json-schema/st-jude-medical-cardiac-device-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/st-jude-medical-cardiac-device-schema.json
- group: design
  href: https://artifacts.apis.io/st-jude-medical/vocabulary/st-jude-medical-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/st-jude-medical-vocabulary.yml
created: '2026-03-24'
description: St. Jude Medical was a global medical device company specializing in cardiovascular devices including implantable cardioverter defibrillators (ICDs), pacemakers, cardiac resynchronization therapy (CRT) devices, and electrophysiology products. The company was acquired by Abbott in January 2017 and now operates as Abbott's cardiac rhythm management division. Its flagship remote monitoring platform, Merlin.net Patient Care Network, enables clinicians to remotely monitor patients with implanted cardiac devices via the Merlin@home transmitter and the myMerlinPulse mobile application.
finops:
- has_sources: false
  method: generated
  name: St. Jude Medical Finops
  primary_unit: request
  service_category: API
  slug: st-jude-medical-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/st-jude-medical.png
json_schemas:
- name: Cardiac Device
  property_count: 12
  slug: st-jude-medical-cardiac-device
json_structures:
- name: St. Jude Medical Cardiac Device Structure
  property_count: 11
  slug: st-jude-medical-cardiac-device-structure
jsonld:
- class_count: 27
  name: St Jude Medical Context
  property_count: 6
  slug: st-jude-medical-context
layout: provider
modified: '2026-05-02'
name: St. Jude Medical
nav: Providers
network: true
overview: 'St. Jude Medical is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Cardiac, Cardiovascular, Healthcare, Medical Devices, and Patient Monitoring.


  The St. Jude Medical catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  St. Jude Medical''s developer surface includes documentation and 10 more developer resources.'
plans:
- name: St. Jude Medical Plans Pricing
  plan_count: 3
  slug: st-jude-medical-plans-pricing
press:
- date: ''
  title: The Impact of Artificial Intelligence on Medical Innovation in ...
  url: https://www.arnoldporter.com/-/media/files/perspectives/publications/2017/08/the-impact-of-artificial-inteelligence-on-medical-innovation.pdf
- date: ''
  title: Abbott Completes Acquisition of St. Jude Medical | DAIC
  url: https://www.dicardiology.com/content/abbott-completes-acquisition-st-jude-medical
- date: ''
  title: Abbott Completes the Acquisition of St. Jude Medical
  url: https://www.prnewswire.com/news-releases/abbott-completes-the-acquisition-of-st-jude-medical-300385823.html
- date: ''
  title: MN-ST.-JUDE-MEDICAL,-INC | Business Wire
  url: https://via.ritzau.dk/pressemeddelelse/5856506/mn-st-jude-medical-inc?publisherId=90456
- date: ''
  title: Cybersecurity
  url: https://www.fda.gov/medical-devices/digital-health-center-excellence/cybersecurity
random_paper: 8
rate_limits:
- limit_count: 5
  name: St. Jude Medical Rate Limits
  slug: st-jude-medical-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: St. Jude Medical — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: st-jude-medical-jsonschema-spectral-rules
score:
  band: emerging
  composite: 16.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.23
      facet: regulatory
      mean: 12.1
      score: 3.9
      weight: 0.15
    base: 18.07
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 16.84
  coverage:
    artifact_dirs: 14
    catalog_earned: 55.8
    catalog_earned_first_party: 0.0
    catalog_gap: 59.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 23.5
    contract_quality: 12.7
    developer_ergonomics: 19.0
    discoverability: 60.7
    operational_transparency: 7.1
  previous_composite: 16.8
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 3.9
  schema_version: 0.30.0
  scored_at: '2026-11-28'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/st-jude-medical/st-jude-medical-2026-06-20T194437.png
security:
- kind: domain-security
  name: St. Jude Medical Domain Security
  slug: st-jude-medical-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: st-jude-medical
tags:
- Cardiac
- Cardiovascular
- Healthcare
- Medical Devices
- Patient Monitoring
- Remote Care
- Fortune 500
website: https://www.cardiovascular.abbott/us/en/home.html
---
