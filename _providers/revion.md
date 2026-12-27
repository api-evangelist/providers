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
- group: company
  title: ''
  type: Blog
  url: https://revion.inc/blog/
- group: company
  title: ''
  type: Website
  url: https://revion.inc
- group: company
  title: ''
  type: About
  url: https://revion.inc/company
- group: start
  title: ''
  type: SignUp
  url: https://revion.inc/contact
- group: start
  title: ''
  type: Login
  url: https://revion.inc/auth
- group: auth
  title: ''
  type: Security
  url: https://revion.inc/security
- group: auth
  title: ''
  type: Compliance
  url: https://revion.inc/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://revion.inc/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://revion.inc/terms
- group: company
  title: ''
  type: Careers
  url: https://revion.inc/careers
- group: company
  title: ''
  type: LinkedIn
  url: https://linkedin.com/company/getrevion
- group: auth
  href: https://artifacts.apis.io/revion/security/revion-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/revion-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/revion/security/revion-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/revion-trust-center.yml
- group: agent
  href: https://artifacts.apis.io/revion/well-known/revion-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/revion-well-known.yml
- group: agent
  href: https://artifacts.apis.io/revion/llms/revion-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/revion-llms.txt
- group: commercial
  href: https://artifacts.apis.io/revion/terms/revion-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/revion-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/revion/privacy/revion-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/revion-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/revion/compliance/revion-compliance.yml
  title: ''
  type: Attestations
  url: compliance/revion-compliance.yml
- group: other
  href: https://artifacts.apis.io/revion/eligibility/revion-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/revion-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/revion/data-license/revion-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/revion-data-license.yml
created: '2026-07-17'
description: Revion builds an AI-powered operating system for automotive retail service operations. Its voice-first platform lets dealership technicians dictate repair information hands-free, automatically structuring their speech into repair orders, multi-point inspections, and service recommendations in real time so shops can service more vehicles and capture more high-margin work. Revion is a Winter 2026 Y Combinator company based in New York City, operating across US and EU regions. As of this profile Revion is an early-stage product company with no public developer API, SDK, or documentation surface; this entry captures its public identity, security posture, and web properties for the API Evangelist network.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/revion.png
layout: provider
modified: '2026-10-06'
name: Revion
nav: Providers
network: true
overview: 'Revion is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Automotive, Dealership Service, and Voice AI.


  Revion''s developer surface includes engineering blog, signup flow, and 18 more developer resources.'
random_paper: 19
score:
  band: emerging
  composite: 19.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.39
      facet: regulatory
      mean: 17.9
      score: 20.5
      weight: 0.15
    base: 18.72
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 19.11
  coverage:
    artifact_dirs: 13
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 57.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 55.4
    operational_transparency: 9.5
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 19.1
  provenance: null
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 20.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/revion/revion-2026-09-02T153721.png
security:
- kind: domain-security
  name: Revion Domain Security
  slug: revion-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Revion Trust Center
  slug: revion-trust-center
  summary_line: SOC 2 Type II, GDPR, CCPA
slug: revion
tags:
- Company
- Artificial Intelligence
- Automotive
- Dealership Service
- Voice AI
- Repair Orders
- Workflow Automation
- Y Combinator
website: https://revion.inc
---
