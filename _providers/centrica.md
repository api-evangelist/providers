---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Self-serve signup
  onboarding: self-serve
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - rate-limits
  - security
  - sandbox
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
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
    openapi_examples: verified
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
  score: 31.0
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://api.dev.fieldops.centrica.com/api/v1/identity
  baseurl_source: declared
  description: The Oauth2 API from Centrica — 1 operation(s) for oauth2.
  name: Centrica Oauth2 API
  phrasing_intents:
  - id: oauth-access-token
    intent: Get an OAuth access token
    question: How do I exchange a refresh token for a new access token?
  phrasing_ops: 1
  slug: centrica-oauth2-api
artifact_total: 10
collections:
- collection_type: open
  name: Identity API
  slug: open-centrica-fieldops-identity-api
common:
- group: other
  href: https://artifacts.apis.io/centrica/overlays/centrica-fieldops-identity-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/centrica-fieldops-identity-api-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/centrica/mcp/centrica-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/centrica-mcp.yml
- group: auth
  href: https://artifacts.apis.io/centrica/security/centrica-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/centrica-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/centrica/authentication/centrica-authentication.yml
  title: ''
  type: Authentication
  url: authentication/centrica-authentication.yml
- group: auth
  href: https://artifacts.apis.io/centrica/security/centrica-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/centrica-vulnerability-disclosure.yml
- group: auth
  title: British Gas responsible disclosure policy
  type: Security
  url: https://www.britishgas.co.uk/global-maintenance/responsible-disclosure.html
- group: agent
  href: https://artifacts.apis.io/centrica/well-known/centrica-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/centrica-well-known.yml
- group: auth
  href: https://artifacts.apis.io/centrica/well-known/centrica-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/centrica-security.txt
- group: design
  href: https://artifacts.apis.io/centrica/conformance/centrica-conformance.yml
  title: ''
  type: Conformance
  url: conformance/centrica-conformance.yml
- group: design
  href: https://artifacts.apis.io/centrica/conventions/centrica-conventions.yml
  title: ''
  type: Conventions
  url: conventions/centrica-conventions.yml
- group: design
  href: https://artifacts.apis.io/centrica/lifecycle/centrica-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/centrica-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/centrica/data-model/centrica-data-model.yml
  title: ''
  type: DataModel
  url: data-model/centrica-data-model.yml
- group: build
  href: https://artifacts.apis.io/centrica/packages/centrica-packages.yml
  title: ''
  type: Packages
  url: packages/centrica-packages.yml
- group: start
  href: https://artifacts.apis.io/centrica/sandbox/centrica-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/centrica-sandbox.yml
- group: operate
  href: https://artifacts.apis.io/centrica/rate-limits/centrica-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/centrica-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/centrica/plans/centrica-plans.yml
  title: Centrica FieldOps APIM products, captured
  type: Plans
  url: plans/centrica-plans.yml
- group: agent
  href: https://artifacts.apis.io/centrica/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/centrica/llms/centrica-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/centrica-llms.txt
- group: company
  title: ''
  type: Website
  url: https://www.centrica.com/
- group: docs
  title: ''
  type: Documentation
  url: https://api-developer.dev.fieldops.centrica.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://api-developer.dev.fieldops.centrica.com/
- group: start
  title: ''
  type: SignUp
  url: https://api-developer.dev.fieldops.centrica.com/signup
- group: commercial
  title: ''
  type: Plans
  url: https://api-developer.dev.fieldops.centrica.com/products
- group: docs
  title: ''
  type: APIReference
  url: https://api-developer.dev.fieldops.centrica.com/apis
- group: start
  title: ''
  type: Login
  url: https://api-developer.dev.fieldops.centrica.com/signin
- group: company
  title: ''
  type: Blog
  url: https://www.britishgas.co.uk/business/blog
- group: commercial
  title: British Gas terms and conditions
  type: TermsOfService
  url: https://www.britishgas.co.uk/terms-and-conditions.html
- group: commercial
  title: British Gas privacy policy
  type: PrivacyPolicy
  url: https://www.britishgas.co.uk/privacy-policy.html
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/centrica
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/ConnectedHomes
- group: commercial
  href: https://artifacts.apis.io/centrica/terms/centrica-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/centrica-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/centrica/privacy/centrica-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/centrica-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/centrica/eligibility/centrica-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/centrica-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/centrica/data-license/centrica-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/centrica-data-license.yml
created: '2026-07-27'
description: 'Centrica plc is the FTSE-listed British energy and services group behind British Gas, the United Kingdom''s largest household energy supplier, along with Bord Gais Energy in Ireland, Centrica Business Solutions, Centrica Energy (its wholesale power, gas and LNG trading arm) and the Hive connected-home brand. It sits across the whole value chain — upstream gas and storage at Rough, generation and battery flexibility, wholesale trading and route-to-market, retail supply to roughly ten million UK homes, and a field-service engineering business — after exiting North America with the sale of Direct Energy to NRG in January 2021 to refocus on the UK and Ireland. Its API posture is honestly closed: Britain mandated the smart-metering INFRASTRUCTURE (the licensed Smart DCC monopoly and the SMETS2 rollout) rather than a consumer data right, so Centrica has no Consumer Data Right, no Green Button and no standards-conformant consumer usage endpoint. The DESNZ non-domestic smart meter
  data access requirement that does bind it is discharged by a written request answered within ten working days, not by an API. Household consumers reach their own data only through the British Gas app and account login; business customers through the Energy360 DataView portal. The single publicly reachable developer surface found is the Centrica FieldOps Azure API Management developer portal — a partner field-operations platform in its development environment — and Centrica publishes no open grid or market data of its own, leaving that to NESO, Elexon and the DNOs.'
finops:
- has_sources: true
  method: derived
  name: Centrica Finops
  primary_unit: requests
  service_category: ''
  slug: centrica-finops
  template: false
image: https://www.britishgas.co.uk/aem6/etc/designs/britishgas/favicons/favicon-152x152.png
layout: provider
modified: '2026-07-27'
name: Centrica
nav: Providers
network: true
overview: 'Centrica publishes 1 API contract indexed on the [APIs.io](https://apis.io/) network: Oauth2 API. Tagged areas include Energy, United Kingdom, Utilities, Electricity, and Gas.


  The Centrica catalog on APIs.io includes 1 Spectral governance ruleset.


  Centrica''s developer surface includes authentication, sandbox, documentation, signup flow, API reference, engineering blog, and 28 more developer resources.'
plans:
- name: Centrica Plans
  plan_count: 2
  slug: centrica-plans
random_paper: 1
rate_limits:
- limit_count: 3
  name: Centrica Rate Limits
  slug: centrica-rate-limits
rules:
- authorship: generated
  effective_rule_count: 87
  extends:
  - spectral:oas
  name: Centrica API Rules
  rule_count: 46
  severity_counts:
    error: 44
    hint: 0
    info: 1
    warn: 1
  slug: centrica-rules
score:
  band: developing
  composite: 51.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.94
      facet: regulatory
      mean: 13.2
      score: 26.1
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 50.0
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 51.23
  coverage:
    artifact_dirs: 33
    catalog_earned: 64.5
    catalog_earned_first_party: 20.0
    catalog_gap: 50.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 63.8
    contract_governance: 18.2
    contract_quality: 50.0
    developer_ergonomics: 48.3
    discoverability: 73.2
    operational_transparency: 42.9
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - ireland
    - united-kingdom
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - united-kingdom-ireland
  previous_composite: 51.2
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 1
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 26.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/centrica/centrica-2026-08-07T163224.png
security:
- kind: authentication
  name: Centrica Authentication
  slug: centrica-authentication
  summary_line: apiKey · 2 schemes
- kind: domain-security
  name: Centrica Domain Security
  slug: centrica-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Centrica Vulnerability Disclosure
  slug: centrica-vulnerability-disclosure
  summary_line: Hackerone · security.txt
skill_count: 1
skills:
- name: centrica-fieldops-access-token
  slug: centrica-fieldops-access-token
  url: https://artifacts.apis.io/centrica/skills/centrica-fieldops-access-token.md
slug: centrica
tags:
- Energy
- United Kingdom
- Utilities
- Electricity
- Gas
- Smart Metering
- Energy Retail
- Energy Markets
- Ireland
- Field Service Management
website: https://www.centrica.com/
---
