---
access_model:
  confidence: low
  gated_conflict: 'x-api-posture: private but 1 published API entry'
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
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
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: documented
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
  score: 7.7
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: The League platform API, served from the Kong-fronted gateway at api.league.com. Unauthenticated requests return an RFC-shaped JSON:API error document (content-type application/vnd.api+json) and carry
  name: League Platform API
  slug: league-platform-api
artifact_total: 7
common:
- group: operate
  href: https://artifacts.apis.io/league/rate-limits/league-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/league-rate-limits.yml
- group: auth
  href: https://artifacts.apis.io/league/security/league-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/league-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/league/security/league-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/league-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://league.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://league.com/digital-healthcare-developer-program/
- group: start
  title: ''
  type: SignUp
  url: https://league.com/digital-healthcare-developer-program/join/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://league.com/developer-program-terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://league.com/privacy-policy/
- group: operate
  title: ''
  type: Support
  url: https://help.league.com/ca-en
- group: company
  title: ''
  type: Blog
  url: https://league.com/blog/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/leagueinc
- group: auth
  href: https://artifacts.apis.io/league/conformance/league-conformance.yml
  title: ''
  type: Compliance
  url: conformance/league-conformance.yml
- group: design
  href: https://artifacts.apis.io/league/conformance/league-conformance.yml
  title: ''
  type: Conformance
  url: conformance/league-conformance.yml
- group: operate
  href: https://artifacts.apis.io/league/changelog/league-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/league-changelog.yml
- group: operate
  href: https://artifacts.apis.io/league/lifecycle/league-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/league-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/league/lifecycle/league-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/league-lifecycle.yml
- group: commercial
  href: https://artifacts.apis.io/league/plans/league-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/league-plans-pricing.yml
- group: build
  href: https://artifacts.apis.io/league/packages/league-packages.yml
  title: ''
  type: Packages
  url: packages/league-packages.yml
- group: agent
  href: https://artifacts.apis.io/league/llms/league-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/league-llms.txt
- group: commercial
  href: https://artifacts.apis.io/league/terms/league-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/league-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/league/privacy/league-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/league-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/league/eligibility/league-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/league-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/league/ai-preferences/league-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/league-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/league/data-license/league-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/league-data-license.yml
created: '2026-08-25'
description: 'League is a Toronto-founded (2014) healthcare platform company whose Health OS powers consumer healthcare experiences for payers, providers, consumer health brands and employers, and which now positions itself as a healthcare-grade agentic experience platform shipping pre-built AI Agent Teams for benefits navigation, care navigation and health coaching. Its data platform is built on the HL7 FHIR standard, using FHIR resources such as QuestionnaireResponse and CarePlan to model both integrated healthcare data and member-generated data across a longitudinal health record. League runs a Developer Program that gives contracted customers SDKs, a server-driven UI framework, back-end extensions and data integrations for embedding League into existing applications. The platform API is served from a live Kong-fronted gateway at api.league.com that answers with the JSON:API media type, but neither the API reference nor any machine-readable contract is published publicly: the documentation
  portal sits behind an Auth0 login and developer access is granted through a contact-sales form.'
image: https://e3r429ujnza.exactdn.com/wp-content/uploads/2022/06/league-logo.svg
layout: provider
modified: '2026-08-25'
name: League
nav: Providers
network: true
overview: 'League is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Health, Healthcare, Digital Health, and Health Benefits.


  League''s developer surface includes signup flow, support, engineering blog, changelog, and 20 more developer resources.'
plans:
- name: League Plans Pricing
  plan_count: 0
  slug: league-plans-pricing
random_paper: 27
rate_limits:
- limit_count: 1
  name: League Rate Limits
  slug: league-rate-limits
score:
  band: thin
  composite: 33.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.09
      facet: regulatory
      mean: 12.1
      score: 19.4
      weight: 0.15
    base: 32.02
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 33.12
  coverage:
    artifact_dirs: 21
    catalog_earned: 45.0
    catalog_earned_first_party: 8.0
    catalog_gap: 70.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 55.3
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 27.9
    discoverability: 73.2
    operational_transparency: 45.2
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - canada
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 33.1
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 19.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/league/league-2026-09-02T150232.png
security:
- kind: authentication
  name: League Authentication
  slug: league-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: League Domain Security
  slug: league-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: vulnerability-disclosure
  name: League Vulnerability Disclosure
  slug: league-vulnerability-disclosure
  summary_line: Hackerone
- kind: trust-center
  name: League Trust Center
  slug: league-trust-center
  summary_line: SOC 2 Type 2, HITRUST, ISO/IEC 27001, HIPAA, NIST 800-53 Rev. 5, NIST 800-171 Rev. 3, NIST CSF, NIST AI RMF, FIPS 140-2, 21 CFR Part 11, 23 NYCRR 500, CPCSC Level 1, Canada PBMM, WCAG
slug: league
tags:
- Company
- Health
- Healthcare
- Digital Health
- Health Benefits
- Interoperability
- FHIR
- Agents
- Artificial Intelligence
- Patient Engagement
- Insurance
- Software-as-a-Service
- Canada
website: https://league.com/
---
