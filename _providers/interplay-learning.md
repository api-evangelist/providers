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
  url: https://interplaylearning.com/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.interplaylearning.com/pricing/
- group: start
  title: ''
  type: SignUp
  url: https://www.interplaylearning.com/demo-request/
- group: start
  title: ''
  type: Login
  url: https://skilledtrades.interplaylearning.com/catalog
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.interplaylearning.com/privacy/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.interplaylearning.com/terms/
- group: company
  title: ''
  type: Blog
  url: https://www.interplaylearning.com/blog/
- group: operate
  title: ''
  type: Support
  url: https://get.help.interplaylearning.com/
- group: auth
  href: https://artifacts.apis.io/interplay-learning/security/interplay-learning-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/interplay-learning-trust-center.yml
- group: auth
  title: ''
  type: Compliance
  url: https://trust.interplaylearning.com/
- group: auth
  href: https://artifacts.apis.io/interplay-learning/security/interplay-learning-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/interplay-learning-domain-security.yml
- group: other
  href: https://artifacts.apis.io/interplay-learning/privacy/interplay-learning-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/interplay-learning-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/interplay-learning/eligibility/interplay-learning-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/interplay-learning-eligibility.yml
created: '2026-07-17'
description: Interplay Learning is an Austin, Texas edtech company delivering always-on, immersive skilled trades training through online video courses, 3D simulations, and VR for HVAC, plumbing, electrical, facilities maintenance, and solar. Its SkillMill platform has trained more than 500,000 workers to be job-ready, pairing hands-on simulations with custom learning paths, certification prep, and skill assessments. For employers, Interplay exposes an enterprise data-integration API plus SSO and LMS integrations so training data can flow into an organization's own systems; it publishes no public self-serve developer portal or OpenAPI. Backed by Sierra Ventures. This profile was enriched from the company's public web surface.
image: https://www.interplaylearning.com/wp-content/uploads/2022/06/Screen-Shot-2022-06-05-at-8.14.17-PM-1024x470.png
layout: provider
modified: '2026-07-19'
name: Interplay Learning
nav: Providers
network: true
overview: 'Interplay Learning is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, EdTech, Skilled Trades, Training, and LMS.


  Interplay Learning''s developer surface includes pricing, signup flow, engineering blog, support, and 9 more developer resources.'
random_paper: 37
score:
  band: emerging
  composite: 16.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.79
      facet: regulatory
      mean: 18.4
      score: 13.1
      weight: 0.15
    base: 17.28
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 16.49
  coverage:
    artifact_dirs: 7
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 55.3
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 16.5
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 13.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/interplay-learning/interplay-learning-2026-07-25T222714.png
security:
- kind: domain-security
  name: Interplay Learning Domain Security
  slug: interplay-learning-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: trust-center
  name: Interplay Learning Trust Center
  slug: interplay-learning-trust-center
  summary_line: SOC 2 Type 2, TX-RAMP
slug: interplay-learning
tags:
- Company
- EdTech
- Skilled Trades
- Training
- LMS
- Workforce Development
- HVAC
- Simulation
- Virtual Reality
website: https://interplaylearning.com/
---
