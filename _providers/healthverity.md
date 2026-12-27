---
access_model:
  confidence: low
  label: Requires approval
  onboarding: approval
  pricing: unknown
  public: false
  source:
  - plans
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
api_count: 1
apis:
- description: Gated, enterprise real-time de-identification API named on the HealthVerity Identity Manager product page. Under the "sync on demand" modality, customers write records to the HealthVerity Identity API
  name: HealthVerity Identity API
  slug: healthverity-identity-api
artifact_total: 6
common:
- group: company
  title: ''
  type: Website
  url: https://healthverity.com/
- group: company
  title: ''
  type: Blog
  url: https://blog.healthverity.com/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/healthverity
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/healthverity
- group: operate
  title: ''
  type: Support
  url: https://healthverity.com/contact/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://healthverity.com/privacy-policy/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://healthverity.com/terms-and-conditions/
- group: auth
  href: https://artifacts.apis.io/healthverity/well-known/healthverity-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/healthverity-security.txt
- group: agent
  href: https://artifacts.apis.io/healthverity/well-known/healthverity-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/healthverity-well-known.yml
- group: auth
  href: https://artifacts.apis.io/healthverity/security/healthverity-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/healthverity-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/healthverity/security/healthverity-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/healthverity-vulnerability-disclosure.yml
- group: auth
  title: ''
  type: Security
  url: https://healthverity.com/vulnerability-disclosure/
- group: auth
  title: ''
  type: TrustCenter
  url: https://healthverity.com/trust/
- group: agent
  href: https://artifacts.apis.io/healthverity/llms/healthverity-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/healthverity-llms.txt
- group: start
  title: ''
  type: Login
  url: https://marketplace.healthverity.com/
- group: start
  title: ''
  type: SignUp
  url: https://healthverity.com/exos-demo/
- group: build
  href: https://artifacts.apis.io/healthverity/packages/healthverity-packages.yml
  title: ''
  type: Packages
  url: packages/healthverity-packages.yml
- group: design
  href: https://artifacts.apis.io/healthverity/conformance/healthverity-conformance.yml
  title: ''
  type: Conformance
  url: conformance/healthverity-conformance.yml
- group: design
  href: https://artifacts.apis.io/healthverity/lifecycle/healthverity-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/healthverity-lifecycle.yml
- group: commercial
  href: https://artifacts.apis.io/healthverity/plans/healthverity-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/healthverity-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/healthverity/rate-limits/healthverity-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/healthverity-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/healthverity/terms/healthverity-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/healthverity-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/healthverity/privacy/healthverity-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/healthverity-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/healthverity/eligibility/healthverity-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/healthverity-eligibility.yml
coverage:
  checked: '2026-08-15'
  detail: The vendor-named HealthVerity Identity API has no reference anywhere on the public web - /api and /developers return 404, every api./docs./developer./ portal./platform. subdomain is NXDOMAIN, and the only route to it is the identity-manager-request sales form; the single live application host, marketplace.healthverity.com, 301s to /login/ and its robots.txt disallows all crawling.
  evidence:
  - status: 404
    url: https://healthverity.com/api
  - status: 200
    url: https://healthverity.com/identity-manager-request/
  - status: 301
    url: https://marketplace.healthverity.com/
  - status: 404
    url: https://healthverity.com/openapi.json
  - status: 404
    url: https://healthverity.com/.well-known/agent-card.json
  reason: sales-gate
  state: gated
created: '2026-07-24'
description: HealthVerity is a United States life-sciences data platform, headquartered in Philadelphia, Pennsylvania, that operates what it describes as the nation's largest real-world data (RWD) ecosystem - more than 150 billion de-identified transactions covering over 330 million U.S. patients across 75-plus data sources spanning medical and pharmacy claims, labs, and EHR (following its integration of Symphony Health). Its products are organized around the IPGE framework (Identity, Privacy, Governance, Exchange) and include HealthVerity Marketplace (verified RWD datasets), Identity Manager and Census (privacy-safe probabilistic identity resolution that replaces PII with a universal HealthVerity ID / HVID), Governance Manager, HealthVerity FLOW, and eXOs (an AI-native real-world-evidence agent). HealthVerity is a HIPAA-aligned, tokenization-and-de-identification company serving pharma, payers, and government - not a self-serve, standards-based clinical interoperability vendor. Unlike EHR
  and FHIR-network players, it exposes no public developer portal, no FHIR CapabilityStatement, and no downloadable OpenAPI; the only vendor-named programmatic surface is the gated, enterprise HealthVerity Identity API for real-time de-identification, described conceptually on the Identity Manager product page but without public reference documentation, base URL, or self-serve onboarding.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/apis-json-logo.jpg
layout: provider
modified: '2026-08-15'
name: HealthVerity
nav: Providers
network: true
overview: 'HealthVerity is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Healthcare, United States, Life Sciences, Real-World Data, and Identity Resolution.


  HealthVerity''s developer surface includes engineering blog, support, signup flow, and 21 more developer resources.'
plans:
- name: HealthVerity Plans Pricing
  plan_count: 0
  slug: healthverity-plans-pricing
random_paper: 25
rate_limits:
- limit_count: 0
  name: HealthVerity Rate Limits
  slug: healthverity-rate-limits
score:
  band: emerging
  composite: 24.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.09
      facet: regulatory
      mean: 12.1
      score: 26.0
      weight: 0.15
    base: 22.67
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 24.76
  coverage:
    artifact_dirs: 18
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 44.7
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 16.3
    discoverability: 64.3
    operational_transparency: 14.3
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 24.8
  provenance:
    conformance: first-party
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 26.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/healthverity/healthverity-2026-07-25T220843.png
security:
- kind: domain-security
  name: HealthVerity Domain Security
  slug: healthverity-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: HealthVerity Vulnerability Disclosure
  slug: healthverity-vulnerability-disclosure
  summary_line: Hackerone · security.txt · contact published
- kind: trust-center
  name: HealthVerity Trust Center
  slug: healthverity-trust-center
  summary_line: trust center published
slug: healthverity
tags:
- Healthcare
- United States
- Life Sciences
- Real-World Data
- Identity Resolution
- De-Identification
- Tokenization
- Data Marketplace
- HIPAA
- Claims
website: https://healthverity.com/
---
