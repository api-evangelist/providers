---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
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
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 5.3
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 5
common:
- group: commercial
  href: https://artifacts.apis.io/holmusk/plans/holmusk-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/holmusk-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/holmusk/rate-limits/holmusk-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/holmusk-rate-limits.yml
- group: agent
  href: https://artifacts.apis.io/holmusk/llms/holmusk-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/holmusk-llms.txt
- group: design
  href: https://artifacts.apis.io/holmusk/conformance/holmusk-conformance.yml
  title: ''
  type: Conformance
  url: conformance/holmusk-conformance.yml
- group: operate
  href: https://artifacts.apis.io/holmusk/changelog/holmusk-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/holmusk-changelog.yml
- group: design
  href: https://artifacts.apis.io/holmusk/lifecycle/holmusk-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/holmusk-lifecycle.yml
- group: auth
  href: https://artifacts.apis.io/holmusk/security/holmusk-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/holmusk-trust-center.yml
- group: auth
  title: ''
  type: Security
  url: https://app.neuroblu.ai/.well-known/security.txt
- group: auth
  href: https://artifacts.apis.io/holmusk/well-known/holmusk-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/holmusk-security.txt
- group: agent
  href: https://artifacts.apis.io/holmusk/well-known/holmusk-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/holmusk-well-known.yml
- group: build
  href: https://artifacts.apis.io/holmusk/packages/holmusk-packages.yml
  title: ''
  type: Packages
  url: packages/holmusk-packages.yml
- group: auth
  href: https://artifacts.apis.io/holmusk/security/holmusk-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/holmusk-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/holmusk/security/holmusk-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/holmusk-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.holmusk.com/
- group: other
  title: NeuroBlu
  type: Product
  url: https://www.neuroblu.ai/
- group: start
  title: ''
  type: Login
  url: https://app.neuroblu.ai/
- group: operate
  title: ''
  type: Support
  url: https://www.holmusk.com/contact-us
- group: company
  title: ''
  type: Blog
  url: https://info.holmusk.com/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Holmusk
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.neuroblu.ai/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.neuroblu.ai/platform-privacy-statement
- group: auth
  title: ''
  type: Compliance
  url: https://policy.holmusk.com/
- group: commercial
  href: https://artifacts.apis.io/holmusk/terms/holmusk-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/holmusk-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/holmusk/privacy/holmusk-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/holmusk-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/holmusk/compliance/holmusk-compliance.yml
  title: ''
  type: Attestations
  url: compliance/holmusk-compliance.yml
- group: other
  href: https://artifacts.apis.io/holmusk/eligibility/holmusk-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/holmusk-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/holmusk/ai-preferences/holmusk-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/holmusk-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/holmusk/data-license/holmusk-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/holmusk-data-license.yml
coverage:
  checked: '2026-08-22'
  detail: 'Holmusk ships NeuroBlu as a hosted analytics product for research teams and markets no API at all: neither holmusk.com nor neuroblu.ai contains the word API outside blog prose, /developers 404s on both, there is no self-serve signup (every call to action is a "Request a demo" form), and the only machine-facing host, app.neuroblu.ai, answers every path including /openapi.json and /.well-known/agent-card.json with the same 827-byte React shell whose one XHR path (/api/rwe/...) is the application''s own authenticated internal layer, not an integration surface.'
  evidence:
  - status: 404
    url: https://www.holmusk.com/developers
  - status: 404
    url: https://www.neuroblu.ai/developers
  - status: 200
    url: https://app.neuroblu.ai/openapi.json
  - status: 404
    url: https://www.neuroblu.ai/.well-known/api-catalog
  - status: 200
    url: https://app.neuroblu.ai/.well-known/security.txt
  reason: no-developer-program
  state: none
created: '2026-08-22'
description: Holmusk is a health data science company building real-world evidence (RWE) infrastructure for neuropsychiatry and behavioral health. Its flagship product, NeuroBlu, pairs NeuroBlu Data — a de-identified, NLP-enriched longitudinal dataset covering 46.5M+ US patients across 20+ years of inpatient, outpatient, emergency, crisis and community care — with NeuroBlu Analytics, a hosted research platform offering no-code cohort building (Cohort Explorer), Data Explorer, Category Mapper and an in-platform R / Python / SQL code studio. Customers are pharma R&D, medical affairs, market access/HEOR, payors and health systems. Holmusk is headquartered in Singapore with offices in New York, London and Basel, and also ships MindLinc and MAST behavioral-health software. The NeuroBlu common data model is being aligned with the OHDSI OMOP Common Data Model. As of this profile Holmusk publishes no public developer program, API reference, or machine-readable API contract; the platform and its
  data dictionary are reachable only after a commercial agreement and login at app.neuroblu.ai.
image: https://cdn.prod.website-files.com/6078f42d748b85659b713f70/607950e3293570d1a0a53b03_Navbar%3ALogo.svg
layout: provider
modified: '2026-08-22'
name: Holmusk
nav: Providers
network: true
overview: 'Holmusk is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Healthcare, Real-World Evidence, Behavioral Health, and Mental Health.


  Holmusk''s developer surface includes changelog, support, engineering blog, and 25 more developer resources.'
plans:
- name: Holmusk Plans Pricing
  plan_count: 0
  slug: holmusk-plans-pricing
random_paper: 11
rate_limits:
- limit_count: 0
  name: Holmusk Rate Limits
  slug: holmusk-rate-limits
score:
  band: emerging
  composite: 25.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.82
      facet: regulatory
      mean: 12.1
      score: 24.2
      weight: 0.15
    base: 23.42
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 25.23
  coverage:
    artifact_dirs: 19
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 59.6
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 48.2
    operational_transparency: 23.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - singapore
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  previous_composite: 25.2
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
    score: 24.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/holmusk/holmusk-2026-09-02T145741.png
security:
- kind: domain-security
  name: Holmusk Domain Security
  slug: holmusk-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Holmusk Vulnerability Disclosure
  slug: holmusk-vulnerability-disclosure
  summary_line: Hackerone · security.txt · contact published
- kind: trust-center
  name: Holmusk Trust Center
  slug: holmusk-trust-center
  summary_line: HITRUST CSF, HIPAA / HITECH
slug: holmusk
tags:
- Company
- Healthcare
- Real-World Evidence
- Behavioral Health
- Mental Health
- Neuropsychiatry
- Clinical Data
- Data Analytics
- Life Sciences
- HIPAA
website: https://www.holmusk.com/
---
