---
access_model:
  confidence: low
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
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
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 0.6
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: 'The BD Incada Connected Care Platform is a scalable, AI-enabled, cloud-based platform launched in October 2025 that unifies BD device data from infusion pumps, patient monitors, and pharmacy robotics '
  name: BD Incada Connected Care Platform
  slug: bd-incada-platform
- description: BD Pyxis is a medication management and dispensing system used in hospitals to control medication access, reduce errors, and streamline pharmacy workflows. Pyxis connects to hospital information syste
  name: BD Pyxis Medication Management System
  slug: pyxis
artifact_total: 23
common:
- group: commercial
  href: https://artifacts.apis.io/becton-dickinson/plans/becton-dickinson-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/becton-dickinson-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/becton-dickinson/rate-limits/becton-dickinson-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/becton-dickinson-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/becton-dickinson/finops/becton-dickinson-finops.yml
  title: ''
  type: FinOps
  url: finops/becton-dickinson-finops.yml
- group: auth
  href: https://artifacts.apis.io/becton-dickinson/security/becton-dickinson-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/becton-dickinson-domain-security.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/becton-dickinson-and-company
- group: company
  title: ''
  type: Website
  url: https://www.bd.com/
- group: auth
  title: ''
  type: Security
  url: https://www.bd.com/en-us/about-bd/cybersecurity
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.bd.com/en-us/about-bd/policies/privacy-policy-statement
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.bd.com/en-us/about-bd/policies/terms-of-use
- group: agent
  href: https://artifacts.apis.io/becton-dickinson/llms/becton-dickinson-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/becton-dickinson-llms.txt
- group: auth
  href: https://artifacts.apis.io/becton-dickinson/security/becton-dickinson-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/becton-dickinson-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/becton-dickinson/security/becton-dickinson-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/becton-dickinson-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/becton-dickinson/security/becton-dickinson-trust-center.yml
  title: ''
  type: Compliance
  url: security/becton-dickinson-trust-center.yml
- group: design
  href: https://artifacts.apis.io/becton-dickinson/conformance/becton-dickinson-conformance.yml
  title: ''
  type: Conformance
  url: conformance/becton-dickinson-conformance.yml
- group: build
  href: https://artifacts.apis.io/becton-dickinson/packages/becton-dickinson-packages.yml
  title: ''
  type: Packages
  url: packages/becton-dickinson-packages.yml
- group: operate
  title: ''
  type: Support
  url: https://www.bd.com/en-us/support/contact-us
- group: company
  title: ''
  type: Blog
  url: https://news.bd.com/press-releases
created: '2026-03-21'
description: Becton Dickinson (BD) is a global medical technology company that develops, manufactures, and sells medical devices, instrument systems, and reagents. In October 2025, BD launched the BD Incada Connected Care Platform, an AI-enabled, cloud-based platform built on AWS that unifies data from nearly 3 million connected BD devices including infusion pumps, patient monitors, and pharmacy robotics. BD also produces the Pyxis medication management system and integrates with EMRs via HL7 FHIR standards for clinical data exchange.
features:
- description: AI-enabled cloud platform launched in 2025 that unifies data from nearly 3 million BD connected medical devices on AWS infrastructure.
  name: BD Incada Connected Care Platform
- description: Natural language search and AI-powered insights for medication inventory, device utilization, and clinical operational analytics.
  name: AI-Powered Analytics
- description: Healthcare interoperability using HL7 and FHIR standards for EMR integration with Mirth, Cloverleaf, and Rhapsody interface engines.
  name: HL7 FHIR Integration
- description: Pyxis automated dispensing system with connected pharmacy workflow, medication safety, and inventory management.
  name: Medication Management
- description: Connectivity for infusion pumps, vital signs monitors, and pharmacy robotics to hospital information systems.
  name: Device Connectivity
- description: Customizable dashboards and analytics enabling frontline clinical teams to act on device and medication data insights.
  name: Enterprise Analytics
finops:
- has_sources: true
  method: generated
  name: Becton Dickinson Finops
  primary_unit: device
  service_category: Healthcare / Medical Device Connectivity
  slug: becton-dickinson-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/becton-dickinson.png
integrations:
- description: Integration with Epic electronic medical records for medication order and administration workflow connectivity.
  name: Epic EMR
- description: Integration with Cerner/Oracle Health for clinical data exchange and medication management.
  name: Cerner EMR
- description: Open-source HL7 interface engine used with BD systems for healthcare data exchange.
  name: Mirth Connect
- description: Amazon Web Services infrastructure powering the BD Incada Connected Care Platform cloud analytics.
  name: AWS
- description: Healthcare integration engine used with BD systems for interfacing with hospital information systems.
  name: Cloverleaf
layout: provider
modified: '2026-09-04'
name: Becton Dickinson
nav: Providers
network: true
overview: 'Becton Dickinson is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Healthcare, Medical Devices, Infusion Therapy, Medication Management, and Connected Health.


  Becton Dickinson''s developer surface includes support, engineering blog, and 15 more developer resources.'
plans:
- name: Becton Dickinson Plans Pricing
  plan_count: 1
  slug: becton-dickinson-plans-pricing
press:
- date: ''
  title: Press releases
  url: https://news.bd.com/press-releases?l=100&o=100
- date: ''
  title: BD Launches Next Generation Hemodynamic Monitoring ...
  url: https://investors.bd.com/news-events/press-releases/detail/881/bd-launches-next-generation-hemodynamic-monitoring-solution-providing-clinicians-with-ai-driven-clinical-decision-support
- date: ''
  title: New Data Reveals BD's Artificial Intelligence Software Highly ...
  url: https://investors.bd.com/news-events/press-releases/detail/851/new-data-reveals-bds-artificial-intelligence-software-highly-effective-in-detecting-indicators-of-controlled-substance-diversion
- date: ''
  title: Becton Dickinson Unveils Artificial Intelligence Powered ...
  url: https://www.2minutemedicine.com/becton-dickinson-unveils-artificial-intelligence-powered-monitor-for-surgery/
- date: ''
  title: BD Helps Scientists Advance Immunology and Cancer ...
  url: https://www.prnewswire.com/news-releases/bd-helps-scientists-advance-immunology-and-cancer-research-with-ai-powered-insights-and-automation-302668624.html
random_paper: 2
rate_limits:
- limit_count: 2
  name: Becton Dickinson Rate Limits
  slug: becton-dickinson-rate-limits
score:
  band: emerging
  composite: 23.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.82
      facet: regulatory
      mean: 12.1
      score: 24.2
      weight: 0.15
    base: 21.81
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 23.63
  coverage:
    artifact_dirs: 15
    catalog_earned: 39.0
    catalog_earned_first_party: 0.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 40.4
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 16.3
    discoverability: 64.3
    operational_transparency: 14.3
  previous_composite: 23.6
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
screenshot: https://apis.io/screenshots/becton-dickinson/becton-dickinson-2026-06-20T173125.png
security:
- kind: domain-security
  name: Becton Dickinson Domain Security
  slug: becton-dickinson-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: vulnerability-disclosure
  name: Becton Dickinson Vulnerability Disclosure
  slug: becton-dickinson-vulnerability-disclosure
  summary_line: contact published
- kind: trust-center
  name: Becton Dickinson Trust Center
  slug: becton-dickinson-trust-center
  summary_line: ISO/IEC 27001:2022, ISO/IEC 27001:2022, ISO/IEC 27001:2022, SOC 2+, UL CAP / UL 2900-2-1, MDS2 (Manufacturer Disclosure Statement for Medical Device Security)
slug: becton-dickinson
tags:
- Healthcare
- Medical Devices
- Infusion Therapy
- Medication Management
- Connected Health
- Diagnostics
- Fortune 500
use_cases:
- description: Reduce medication errors by connecting BD dispensing systems with EMR medication orders and administration verification.
  name: Medication Safety
- description: Enable hospital IT to integrate BD device data into clinical workflows using HL7 FHIR standards.
  name: Clinical Data Interoperability
- description: Gain enterprise-wide visibility into medication inventory, dispensing patterns, and waste reduction opportunities.
  name: Pharmacy Analytics
- description: Unify data from infusion pumps, patient monitors, and pharmacy systems to support coordinated clinical care decisions.
  name: Connected Care Workflows
website: https://www.bd.com/
---
