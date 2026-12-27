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
  href: https://artifacts.apis.io/pluto/security/pluto-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/pluto-trust-center.yml
- group: auth
  title: ''
  type: Compliance
  url: https://trust.pluto.health/
- group: auth
  href: https://artifacts.apis.io/pluto/security/pluto-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/pluto-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://pluto.health/
- group: company
  title: ''
  type: Blog
  url: https://pluto.health/news
- group: operate
  title: ''
  type: Support
  url: mailto:hello@pluto.health
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://pluto.health/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://pluto.health/terms-of-use
- group: commercial
  href: https://artifacts.apis.io/pluto/terms/pluto-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/pluto-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/pluto/privacy/pluto-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/pluto-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/pluto/compliance/pluto-compliance.yml
  title: ''
  type: Attestations
  url: compliance/pluto-compliance.yml
- group: other
  href: https://artifacts.apis.io/pluto/eligibility/pluto-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/pluto-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/pluto/ai-preferences/pluto-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/pluto-ai-preferences.yml
created: '2026-07-17'
description: Pluto (Pluto Health, trypluto.com now pluto.health) is an AI-powered clinical intelligence and care-delivery platform that unifies fragmented health data from roughly 90% of US health systems. It aggregates medical records, insurance data, and social determinants of health, then applies AI-driven clinical intelligence to surface care gaps, coordinate preventive care, screenings, vaccines and at-home lab testing, and match patients to clinical trials. Pluto offers turnkey, white-label, or API-based deployment of its clinical operations. It is backed by Sierra Ventures. As of this enrichment pass the company publishes no public developer portal, API reference, SDKs, or documentation.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/pluto.png
layout: provider
modified: '2026-07-20'
name: Pluto
nav: Providers
network: true
overview: 'Pluto is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Healthcare, Clinical Intelligence, and Health Data.


  Pluto''s developer surface includes engineering blog, support, and 11 more developer resources.'
random_paper: 4
score:
  band: minimal
  composite: 8.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.56
      facet: regulatory
      mean: 12.1
      score: 1.7
      weight: 0.15
    base: 10.44
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.88
  coverage:
    artifact_dirs: 10
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 23.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 4.7
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 8.9
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 1.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/pluto/pluto-2026-09-02T151554.png
security:
- kind: domain-security
  name: Pluto Domain Security
  slug: pluto-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Pluto Trust Center
  slug: pluto-trust-center
  summary_line: SOC 2, ISO 27001, HIPAA
slug: pluto
tags:
- Company
- Artificial Intelligence
- Healthcare
- Clinical Intelligence
- Health Data
- Care Coordination
- Digital Health
- Interoperability
website: https://pluto.health/
---
