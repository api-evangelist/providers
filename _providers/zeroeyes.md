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
- group: commercial
  href: https://artifacts.apis.io/zeroeyes/plans/zeroeyes-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/zeroeyes-plans-pricing.yml
- group: auth
  href: https://artifacts.apis.io/zeroeyes/security/zeroeyes-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/zeroeyes-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://zeroeyes.com/
- group: operate
  title: ''
  type: Support
  url: https://zeroeyes.com/contact-us
- group: company
  title: ''
  type: Blog
  url: https://zeroeyes.com/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://zeroeyes.com/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://zeroeyes.com/terms-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://zeroeyes.com/privacy-policy
- group: auth
  title: ''
  type: Compliance
  url: https://zeroeyes.com/certifications-designations
- group: auth
  href: https://artifacts.apis.io/zeroeyes/security/zeroeyes-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/zeroeyes-trust-center.yml
- group: agent
  href: https://artifacts.apis.io/zeroeyes/llms/zeroeyes-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/zeroeyes-llms.txt
- group: design
  href: https://artifacts.apis.io/zeroeyes/conformance/zeroeyes-conformance.yml
  title: ''
  type: Conformance
  url: conformance/zeroeyes-conformance.yml
- group: design
  href: https://artifacts.apis.io/zeroeyes/lifecycle/zeroeyes-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/zeroeyes-lifecycle.yml
- group: company
  title: ''
  type: Partners
  url: https://zeroeyes.com/technology-partnership
- group: other
  title: ''
  type: SecondaryMarket
  url: https://forgeglobal.com/zeroeyes_stock/
- group: commercial
  href: https://artifacts.apis.io/zeroeyes/terms/zeroeyes-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/zeroeyes-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/zeroeyes/privacy/zeroeyes-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/zeroeyes-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/zeroeyes/compliance/zeroeyes-compliance.yml
  title: ''
  type: Attestations
  url: compliance/zeroeyes-compliance.yml
- group: other
  href: https://artifacts.apis.io/zeroeyes/eligibility/zeroeyes-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/zeroeyes-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/zeroeyes/ai-preferences/zeroeyes-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/zeroeyes-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/zeroeyes/data-license/zeroeyes-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/zeroeyes-data-license.yml
created: '2026-08-02'
description: ZeroEyes is an AI-powered visual firearm detection company founded in 2018 by former U.S. Navy SEALs and technologists after the Marjory Stoneman Douglas shooting, headquartered in Conshohocken, Pennsylvania. Its computer-vision platform layers onto a customer's existing IP security cameras (any RTSP-capable camera, 720p or better, 2017 or newer) to detect brandished firearms, and every AI detection is human-verified in the 24/7 ZeroEyes Operations Center (ZOC) before an alert carrying imagery, camera location, and a first-responder link is dispatched. The company sells into K-12 and higher education, commercial and industrial facilities, houses of worship, gaming, smart cities and transit, and federal government (ZeroEyes Federal / ZEGS), and complements detection with 3D site mapping and analytics. It holds FedRAMP Moderate authorization, SOC 2 Type 2, ISO/IEC 27001 certification, and a DHS SAFETY Act designation. ZeroEyes publishes no public developer API, OpenAPI definition,
  SDKs, or developer portal; integration is delivered through partner ecosystems (VMS, mass notification, mapping, robotics, RapidSOS, ATAK/iTAK) and camera RTSP streams rather than a self-serve API.
image: https://cdn.sanity.io/images/bz515bsx/production/7a1ae0e7360f342f0542a360963453f2ddeb92d3-1920x1080.png?w=1200&h=627&q=80&fit=crop&auto=format
layout: provider
modified: '2026-08-02'
name: ZeroEyes
nav: Providers
network: true
overview: 'ZeroEyes is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Security, Physical Security, Artificial Intelligence, and Computer Vision.


  ZeroEyes'' developer surface includes support, engineering blog, pricing, and 18 more developer resources.'
plans:
- name: ZeroEyes Plans Pricing
  plan_count: 0
  slug: zeroeyes-plans-pricing
random_paper: 6
score:
  band: emerging
  composite: 20.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.12
      facet: regulatory
      mean: 18.4
      score: 17.6
      weight: 0.15
    base: 20.6
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 20.48
  coverage:
    artifact_dirs: 16
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 57.4
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  previous_composite: 20.5
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 17.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/zeroeyes/zeroeyes-2026-09-02T171647.png
security:
- kind: domain-security
  name: ZeroEyes Domain Security
  slug: zeroeyes-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: trust-center
  name: ZeroEyes Trust Center
  slug: zeroeyes-trust-center
  summary_line: FedRAMP Moderate, SOC 2 Type 2, ISO/IEC 27001:2013, DHS SAFETY Act Designation, BreachBits Cyber Score, EU-U.S. Data Privacy Framework
slug: zeroeyes
tags:
- Company
- Security
- Physical Security
- Artificial Intelligence
- Computer Vision
- Video Surveillance
- Weapons Detection
- Public Safety
- Education
- Government
- Smart Cities
website: https://zeroeyes.com/
---
