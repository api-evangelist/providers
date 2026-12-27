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
    markdown_negotiation: true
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
  score: 0.7
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: auth
  href: https://artifacts.apis.io/opalite-health/security/opalite-health-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/opalite-health-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/opalite-health/security/opalite-health-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/opalite-health-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://opalitehealth.com
- group: other
  title: ''
  type: Product
  url: https://opalitehealth.com/product
- group: company
  title: ''
  type: About
  url: https://opalitehealth.com/company
- group: company
  title: ''
  type: Blog
  url: https://opalitehealth.com/blog
- group: auth
  title: ''
  type: Security
  url: https://opalitehealth.com/security
- group: auth
  title: ''
  type: Compliance
  url: https://opalitehealth.com/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://opalitehealth.com/privacy
- group: operate
  title: ''
  type: Support
  url: https://opalitehealth.com/contact
- group: start
  title: ''
  type: SignUp
  url: https://opalitehealth.com/demo
- group: other
  href: https://artifacts.apis.io/opalite-health/privacy/opalite-health-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/opalite-health-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/opalite-health/compliance/opalite-health-compliance.yml
  title: ''
  type: Attestations
  url: compliance/opalite-health-compliance.yml
created: '2026-07-17'
description: Opalite Health is building the language layer for healthcare. Its platform delivers real-time, AI-powered medical interpretation across 150+ languages, validated against certified human interpreters and engineered for HIPAA-aligned, clinical-grade use. Opalite connects providers and patients with limited English proficiency in seconds — through EHR workflows and rapid healthcare deployment — to close language gaps that drive health inequities and poor outcomes. The company publishes a marketing and validation-study presence but does not operate a public developer API program; api.opalitehealth.com is a private application backend. This profile was surfaced as a Y Combinator portfolio company and enriched with the company's real identity, compliance posture (HIPAA, SOC 2 Type II, AES-256 encryption), and domain-security probes.
image: https://opalitehealth.com/opengraph-image
layout: provider
modified: '2026-07-20'
name: Opalite Health
nav: Providers
network: true
overview: 'Opalite Health is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Healthcare, Medical Interpretation, Artificial Intelligence, and Language Access.


  Opalite Health''s developer surface includes engineering blog, support, signup flow, and 10 more developer resources.'
random_paper: 25
score:
  band: emerging
  composite: 16.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.15
      facet: regulatory
      mean: 12.1
      score: 13.1
      weight: 0.15
    base: 16.26
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 16.41
  coverage:
    artifact_dirs: 8
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 40.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 9.5
  previous_composite: 16.4
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 13.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/opalite-health/opalite-health-2026-08-07T190444.png
security:
- kind: domain-security
  name: Opalite Health Domain Security
  slug: opalite-health-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Opalite Health Trust Center
  slug: opalite-health-trust-center
  summary_line: SOC 2, HIPAA
slug: opalite-health
tags:
- Company
- Healthcare
- Medical Interpretation
- Artificial Intelligence
- Language Access
- Translation
- HIPAA
- Health Equity
- Digital Health
website: https://opalitehealth.com
---
