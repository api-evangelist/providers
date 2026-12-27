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
  type: Website
  url: https://www.camber.health
- group: other
  title: ''
  type: Company
  url: https://www.camber.health/company
- group: start
  title: ''
  type: Login
  url: https://app.camber.health/login
- group: company
  title: ''
  type: Blog
  url: https://www.camber.health/company/news
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.camber.health/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.camber.health/privacy-policy
- group: auth
  title: ''
  type: VulnerabilityDisclosure
  url: https://www.camber.health/responsible-disclosure
- group: auth
  href: https://artifacts.apis.io/juniper-behavior-health/security/juniper-behavior-health-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/juniper-behavior-health-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/juniper-behavior-health/security/juniper-behavior-health-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/juniper-behavior-health-domain-security.yml
created: '2026-07-17'
description: Juniper Behavioral Health (now operating as Camber, camber.health) is a healthcare revenue-cycle-management (RCM) software company for specialty and behavioral health providers. Founded in 2021 and backed by a16z, Y Combinator, and Craft Ventures, the company automates medical billing, claims processing, denial management, and payment analytics so behavioral and specialty clinicians (ABA, PT, ENT, allergy) can collect more from insurance and spend less time on administrative overhead. Their platform is built on AI systems trained on more than $2.5B in claims data. This profile was surfaced as an a16z portfolio company and enriched from the public Camber website; the company exposes a customer web application (app.camber.health) and a published responsible-disclosure policy but no public developer API, SDKs, or API documentation at this time.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/juniper-behavior-health.png
layout: provider
modified: '2026-07-19'
name: Juniper Behavioral Health
nav: Providers
network: true
overview: 'Juniper Behavioral Health is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Behavioral Health, Healthcare, Revenue Cycle Management, and Medical Billing.


  Juniper Behavioral Health''s developer surface includes engineering blog and 8 more developer resources.'
random_paper: 13
score:
  band: minimal
  composite: 10.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.83
      facet: regulatory
      mean: 12.1
      score: 17.6
      weight: 0.15
    base: 9.92
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.74
  coverage:
    artifact_dirs: 4
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 48.2
    operational_transparency: 9.5
  previous_composite: 10.7
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 17.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/juniper-behavior-health/juniper-behavior-health-2026-07-25T223321.png
security:
- kind: domain-security
  name: Juniper Behavioral Health Domain Security
  slug: juniper-behavior-health-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Juniper Behavioral Health Vulnerability Disclosure
  slug: juniper-behavior-health-vulnerability-disclosure
  summary_line: no policy recorded
slug: juniper-behavior-health
tags:
- Company
- Behavioral Health
- Healthcare
- Revenue Cycle Management
- Medical Billing
- Claims Processing
- Health Tech
- Software-as-a-Service
website: https://www.camber.health
---
