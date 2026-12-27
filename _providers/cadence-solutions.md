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
artifact_total: 2
common:
- group: auth
  href: https://artifacts.apis.io/cadence-solutions/security/cadence-solutions-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/cadence-solutions-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.cadence.care/
- group: company
  title: ''
  type: About
  url: https://www.cadence.care/about
- group: operate
  title: ''
  type: Support
  url: https://www.cadence.care/patient-support
- group: start
  title: ''
  type: Login
  url: https://www.cadence.care/log-in
- group: start
  title: ''
  type: SignUp
  url: https://www.cadence.care/sign-up
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.cadence.care/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.cadence.care/privacy-policy
- group: auth
  title: ''
  type: Security
  url: https://www.cadence.care/disclosure
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/cadencerpm
- group: company
  title: ''
  type: Careers
  url: https://www.cadence.care/open-roles
- group: auth
  href: https://artifacts.apis.io/cadence-solutions/security/cadence-solutions-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/cadence-solutions-vulnerability-disclosure.yml
- group: agent
  href: https://artifacts.apis.io/cadence-solutions/llms/cadence-solutions-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/cadence-solutions-llms.txt
- group: commercial
  href: https://artifacts.apis.io/cadence-solutions/terms/cadence-solutions-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/cadence-solutions-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/cadence-solutions/privacy/cadence-solutions-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/cadence-solutions-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/cadence-solutions/eligibility/cadence-solutions-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/cadence-solutions-eligibility.yml
coverage:
  checked: '2026-08-08'
  detail: Cadence is a clinical-AI health-tech company that ships no public developer program at all — every developer-surface path on its only host 404s (/developers, /docs, /api, /openapi.json, /llms.txt, all /.well-known/*), no api./docs./developers. subdomain resolves on either cadence.care or cadencerpm.com, and EHR interoperability with Epic/Cerner/athenahealth is delivered as bilateral health-system integrations rather than a self-serve API.
  evidence:
  - status: 404
    url: https://www.cadence.care/developers
  - status: 404
    url: https://www.cadence.care/openapi.json
  - status: 404
    url: https://www.cadence.care/.well-known/agent-card.json
  - status: 404
    url: https://www.cadence.care/llms.txt
  - status: 200
    url: https://www.cadence.care/disclosure
  reason: no-developer-program
  state: none
created: '2026-08-08'
description: 'Cadence Solutions, Inc. — operating as Cadence — is a New York-based clinical AI and remote patient monitoring company founded in 2020 by Chris Altchek. Cadence partners with large health systems and payers to deliver continuous chronic-care management between clinic visits: FDA-cleared connected devices (blood pressure cuffs, glucometers, weight scales) stream daily vitals to a 24/7 clinical care team backed by supervised AI agents that flag out-of-range readings, close care gaps, and escalate to clinicians for medication titration. The platform covers hypertension, type 2 diabetes, heart failure and COPD, is integrated two-way into partner EHRs (Epic, Oracle Cerner, athenahealth), and supports Medicare RPM/CCM and the CMS ACCESS model. Cadence serves more than 100,000 patients across systems including Community Health Systems, LifePoint Health, Providence, Rush, MemorialCare, Corewell Health, Ardent Health and Duke Health. It raised a $100M Series C led by Spark Capital in
  June 2026 ($241M total, ~$1.23B valuation). Cadence publishes no public developer program or API: EHR interoperability is delivered as bilateral health system integrations, not a self-serve API surface.'
image: https://www.cadence.care/og-image.webp
layout: provider
modified: '2026-08-08'
name: Cadence Solutions
nav: Providers
network: true
overview: 'Cadence Solutions is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Healthcare, Digital Health, Remote Patient Monitoring, and Chronic Care Management.


  Cadence Solutions'' developer surface includes support, signup flow, and 14 more developer resources.'
random_paper: 0
score:
  band: emerging
  composite: 16.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.96
      facet: regulatory
      mean: 12.1
      score: 18.5
      weight: 0.15
    base: 15.28
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 16.24
  coverage:
    artifact_dirs: 8
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 38.3
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 4.7
    discoverability: 48.2
    operational_transparency: 14.3
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 16.2
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 18.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/cadence-solutions/cadence-solutions-2026-09-02T145001.png
security:
- kind: domain-security
  name: Cadence Solutions Domain Security
  slug: cadence-solutions-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Cadence Solutions Vulnerability Disclosure
  slug: cadence-solutions-vulnerability-disclosure
  summary_line: contact published
slug: cadence-solutions
tags:
- Company
- Healthcare
- Digital Health
- Remote Patient Monitoring
- Chronic Care Management
- Clinical AI
- Medicare
- Care Delivery
website: https://www.cadence.care/
---
