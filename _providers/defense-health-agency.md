---
access_model:
  confidence: medium
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - finops
  - rate-limits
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
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 15.1
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: 'MHS Genesis, the Department of Defense electronic health record built on Oracle Health (Cerner), exposes a SMART on FHIR interface for authorized clinical applications to read and write patient data. '
  name: MHS Genesis SMART on FHIR API
  slug: mhs-genesis-smart-on-fhir
artifact_total: 6
collections:
- collection_type: open
  name: API Collection
  slug: open-defense-health-agency
common:
- group: commercial
  href: https://artifacts.apis.io/defense-health-agency/finops/defense-health-agency-finops.yml
  title: ''
  type: FinOps
  url: finops/defense-health-agency-finops.yml
- group: auth
  href: https://artifacts.apis.io/defense-health-agency/security/defense-health-agency-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/defense-health-agency-domain-security.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/defense-health-agency
- group: company
  title: ''
  type: Website
  url: https://www.health.mil
- group: company
  title: ''
  type: About
  url: https://www.dha.mil/About-DHA
- group: other
  title: ''
  type: x-Publications
  url: https://www.health.mil/Reference-Center
- group: company
  title: ''
  type: Newsroom
  url: https://www.health.mil/News
- group: design
  href: https://artifacts.apis.io/defense-health-agency/conformance/defense-health-agency-conformance.yml
  title: ''
  type: Conformance
  url: conformance/defense-health-agency-conformance.yml
- group: agent
  href: https://artifacts.apis.io/defense-health-agency/llms/defense-health-agency-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/defense-health-agency-llms.txt
- group: commercial
  href: https://artifacts.apis.io/defense-health-agency/plans/defense-health-agency-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/defense-health-agency-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/defense-health-agency/rate-limits/defense-health-agency-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/defense-health-agency-rate-limits.yml
- group: company
  title: ''
  type: Blog
  url: https://www.health.mil/News/Articles
- group: company
  title: ''
  type: BlogRSS
  url: https://health.mil/RSS/Articles
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://dpcld.defense.gov/Privacy.aspx
- group: other
  title: ''
  type: x-InterfaceControlDocuments
  url: https://health.mil/Military-Health-Topics/Technology/Support-Areas/MDR-M2-ICD-Functional-References-and-Specification-Documents/Interface-Control-Documents-Functional-References-and-Specifications
- group: other
  title: ''
  type: x-TechnologyPrograms
  url: https://www.health.mil/Military-Health-Topics/Technology
coverage:
  checked: '2026-09-07'
  detail: DHA's only published interface reference is a set of 32 Interface Control Documents for MHS Data Repository feeds, served as .DOCX and .PDF from the Health.mil Reference Center, with no OpenAPI, FHIR CapabilityStatement, WSDL or .proto anywhere on health.mil, dha.mil or tricare.mil, and the developer request path behind them (info.health.mil) is served under a DoD-internal PKI certificate that no public client can complete a TLS handshake with.
  evidence:
  - status: 200
    url: https://health.mil/Military-Health-Topics/Technology/Support-Areas/MDR-M2-ICD-Functional-References-and-Specification-Documents/Interface-Control-Documents-Functional-References-and-Specifications
  - status: 200
    url: https://www.health.mil/Reference-Center/Technical-Documents/2015/11/15/ICD-TED-I
  - status: 404
    url: https://www.health.mil/.well-known/api-catalog
  - status: 404
    url: https://www.health.mil/llms.txt
  - status: 0
    url: https://info.health.mil/apps/HIT/services/SitePages/escMenu.aspx
  reason: pdf-only-docs
  state: unreadable
created: '2024-12-03'
description: 'The Defense Health Agency (DHA) is a joint, integrated combat support agency that enables the Army, Navy, and Air Force medical services to provide a medically ready force and ready medical force to combatant commands. DHA operates the Military Health System (MHS), MHS Genesis electronic health record, the Military Health System Data Repository (MDR), and the Enterprise Intelligence and Data Solutions (EIDS) program. Data exchange inside MHS Genesis uses SMART on FHIR APIs, but DHA does not currently publish a general-purpose public developer API, a developer portal, or any machine-readable API contract. What it does publish is human-readable interface documentation: 32 Interface Control Documents for MHS Data Repository feeds, plus MDR and M2 data dictionaries and access guides, all distributed as .DOCX and .PDF through the Health.mil Reference Center.'
finops:
- has_sources: false
  method: generated
  name: Defense Health Agency Finops
  primary_unit: request
  service_category: API
  slug: defense-health-agency-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/defense-health-agency.png
layout: provider
modified: '2026-09-07'
name: Defense Health Agency
nav: Providers
network: true
overview: 'Defense Health Agency is listed with 1 API on the [APIs.io](https://apis.io/) network: MHS Genesis SMART on FHIR API. Tagged areas include Federal Government, Defense, Department of Defense, Health, and Military Health System.


  Defense Health Agency''s developer surface includes engineering blog and 15 more developer resources.'
plans:
- name: Defense Health Agency Plans Pricing
  plan_count: 0
  slug: defense-health-agency-plans-pricing
random_paper: 1
rate_limits:
- limit_count: 0
  name: Defense Health Agency Rate Limits
  slug: defense-health-agency-rate-limits
score:
  band: emerging
  composite: 20.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.76
      facet: regulatory
      mean: 12.1
      score: 17.2
      weight: 0.15
    base: 19.24
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 20.01
  coverage:
    artifact_dirs: 13
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 18.2
    contract_quality: 28.6
    developer_ergonomics: 11.6
    discoverability: 58.9
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 20.0
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 17.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/defense-health-agency/defense-health-agency-2026-06-20T175826.png
security:
- kind: domain-security
  name: Defense Health Agency Domain Security
  slug: defense-health-agency-domain-security
  summary_line: TLSv1.2 · HSTS · DNSSEC · DMARC
slug: defense-health-agency
tags:
- Federal Government
- Defense
- Department of Defense
- Health
- Military Health System
- MHS Genesis
- FHIR
- Health IT
website: https://www.health.mil
---
