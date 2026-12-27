---
access_model:
  confidence: medium
  label: Paid · Requires approval
  onboarding: approval
  pricing: paid
  public: false
  source:
  - finops
  - rate-limits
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 2.5
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: The Alaris Infusion Interoperability solution connects the Alaris System (large-volume pump modules and syringe modules) to hospital EMR platforms so that physician infusion orders flow wirelessly int
  name: Alaris Infusion Interoperability
  slug: alaris-infusion-interoperability
- description: 'Pyxis MedStation and Pyxis ES automated dispensing cabinets integrate with hospital pharmacy information systems and EMRs so that medication profiles, inventory, and dispense events are synchronized. '
  name: Pyxis Automated Dispensing Integration
  slug: pyxis-automated-dispensing
artifact_total: 8
common:
- group: commercial
  href: https://artifacts.apis.io/carefusion/plans/carefusion-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/carefusion-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/carefusion/rate-limits/carefusion-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/carefusion-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/carefusion/finops/carefusion-finops.yml
  title: ''
  type: FinOps
  url: finops/carefusion-finops.yml
- group: company
  title: ''
  type: Website
  url: https://www.bd.com/
- group: other
  title: ''
  type: Solutions
  url: https://www.bd.com/en-us/products-and-solutions/products/product-brands/alaris
- group: other
  title: ''
  type: Solutions
  url: https://www.bd.com/en-us/products-and-solutions/products/product-brands/pyxis
- group: operate
  title: ''
  type: Support
  url: https://www.bd.com/en-us/support
- group: operate
  title: ''
  type: Contact
  url: https://www.bd.com/en-us/support/contact-us
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.bd.com/en-us/about-bd/policies/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.bd.com/en-us/about-bd/policies/privacy-policy-statement
- group: auth
  title: ''
  type: Security
  url: https://www.bd.com/en-us/about-bd/cybersecurity?active-tab=3
- group: auth
  href: https://artifacts.apis.io/carefusion/security/carefusion-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/carefusion-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/carefusion/security/carefusion-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/carefusion-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/carefusion/security/carefusion-trust-center.yml
  title: ''
  type: Compliance
  url: security/carefusion-trust-center.yml
- group: design
  href: https://artifacts.apis.io/carefusion/conformance/carefusion-conformance.yml
  title: ''
  type: Conformance
  url: conformance/carefusion-conformance.yml
- group: design
  href: https://artifacts.apis.io/carefusion/lifecycle/carefusion-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/carefusion-lifecycle.yml
- group: agent
  href: https://artifacts.apis.io/carefusion/llms/carefusion-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/carefusion-llms.txt
- group: auth
  href: https://artifacts.apis.io/carefusion/security/carefusion-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/carefusion-domain-security.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/bd1/
- group: other
  title: ''
  type: X
  url: https://x.com/BDandCo
created: '2026-03-23'
description: CareFusion is a medical technology brand, acquired by BD (Becton, Dickinson and Company) in 2015, best known for the Alaris infusion system and the Pyxis automated dispensing product line. CareFusion does not expose a public developer API; instead, its devices and dispensing systems interoperate with hospital EMRs and pharmacy systems over HL7 v2 messaging, smart-pump interoperability middleware, and vendor-managed integration services. The Alaris Infusion Interoperability program wirelessly transmits orders from EMRs (such as Epic and Cerner) into Alaris large-volume and syringe modules and returns infusion status back to the EMR in near real time, using the Alaris Guardrails drug library as a safety layer.
finops:
- has_sources: false
  method: generated
  name: CareFusion (BD) Finops
  primary_unit: request
  service_category: API
  slug: carefusion-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/carefusion.png
layout: provider
modified: '2026-09-06'
name: CareFusion (BD)
nav: Providers
network: true
overview: 'CareFusion (BD) is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Automated Dispensing, BD, CareFusion, Connected Devices, and EMR Integration.


  CareFusion (BD)''s developer surface includes support and 19 more developer resources.'
plans:
- name: CareFusion (BD) Plans Pricing
  plan_count: 0
  slug: carefusion-plans-pricing
press:
- date: ''
  title: Becton Dickinson to buy CareFusion for $12 billion in cash, ...
  url: https://www.reuters.com/article/business/becton-dickinson-to-buy-carefusion-for-12-billion-in-cash-stock-idUSKCN0HU0U3/
- date: ''
  title: Becton Dickinson Completes Acquisition Of CareFusion
  url: https://www.prnewswire.com/news-releases/becton-dickinson-completes-acquisition-of-carefusion-300051582.html
- date: ''
  title: Becton Dickinson releases 1st joint BD-CareFusion product
  url: https://www.massdevice.com/becton-dickinson-releases-1st-joint-bd-carefusion-product/
- date: ''
  title: BD to Acquire CareFusion, But Not Without Controversy
  url: https://www.mddionline.com/business/bd-to-acquire-carefusion-but-not-without-controversy
- date: ''
  title: 5 takeaways from Becton Dickinson's $24B acquisition of ...
  url: https://medcitynews.com/2017/04/5-takeaways-becton-dickinsons-24b-acquisition-c-r-bard/
random_paper: 31
rate_limits:
- limit_count: 0
  name: CareFusion (BD) Rate Limits
  slug: carefusion-rate-limits
score:
  band: emerging
  composite: 20.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.82
      facet: regulatory
      mean: 12.1
      score: 24.2
      weight: 0.15
    base: 18.61
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 20.42
  coverage:
    artifact_dirs: 14
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 29.8
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 14.0
    discoverability: 64.3
    operational_transparency: 9.5
  previous_composite: 20.4
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 24.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/carefusion/carefusion-2026-06-20T174000.png
security:
- kind: domain-security
  name: CareFusion (BD) Domain Security
  slug: carefusion-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: vulnerability-disclosure
  name: CareFusion (BD) Vulnerability Disclosure
  slug: carefusion-vulnerability-disclosure
  summary_line: Hackerone
- kind: trust-center
  name: CareFusion (BD) Trust Center
  slug: carefusion-trust-center
  summary_line: ISO/IEC 27001:2022, UL 2900-2-1 (UL Cybersecurity Assurance Program), SOC 2+ (Security, Availability), MDS2 (Manufacturer Disclosure Statement for Medical Device Security)
slug: carefusion
tags:
- Automated Dispensing
- BD
- CareFusion
- Connected Devices
- EMR Integration
- Healthcare
- HL7
- Infusion Pumps
- Medical Devices
- Pyxis
- Smart Pumps
website: https://www.bd.com/
---
