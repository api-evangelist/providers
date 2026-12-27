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
artifact_total: 1
common:
- group: auth
  href: https://artifacts.apis.io/hayden-ai/security/hayden-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/hayden-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://hayden.ai/
- group: company
  title: ''
  type: Blog
  url: https://hayden.ai/blog
- group: operate
  title: ''
  type: Support
  url: https://hayden.ai/contact
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://hayden.ai/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://hayden.ai/terms-of-use
- group: auth
  title: ''
  type: Compliance
  url: https://hayden.ai/compliance
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/HaydenAI
- group: agent
  href: https://artifacts.apis.io/hayden-ai/well-known/hayden-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/hayden-ai-well-known.yml
- group: design
  href: https://artifacts.apis.io/hayden-ai/conformance/hayden-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/hayden-ai-conformance.yml
- group: agent
  href: https://artifacts.apis.io/hayden-ai/llms/hayden-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/hayden-ai-llms.txt
- group: build
  href: https://artifacts.apis.io/hayden-ai/packages/hayden-ai-packages.yml
  title: ''
  type: Packages
  url: packages/hayden-ai-packages.yml
- group: commercial
  href: https://artifacts.apis.io/hayden-ai/terms/hayden-ai-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/hayden-ai-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/hayden-ai/privacy/hayden-ai-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/hayden-ai-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/hayden-ai/eligibility/hayden-ai-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/hayden-ai-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/hayden-ai/ai-preferences/hayden-ai-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/hayden-ai-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/hayden-ai/data-license/hayden-ai-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/hayden-ai-data-license.yml
created: '2026-08-04'
description: Hayden AI is a San Francisco based artificial intelligence and spatial analytics company that builds a mobile perception platform for public transit agencies and city governments. The company mounts a purpose-built AI camera and edge compute box on transit buses and other municipal fleet vehicles, then uses computer vision to detect bus lane, bus stop, bike lane, double parking and tram blocking violations in real time. Detections are reviewed by authorized agency staff in the Hayden AI Data Portal, which also carries traffic rule management, city asset monitoring and aggregated traffic analytics, and which hands verified evidence off to an agency's existing violations processing system for citation issuance. Hayden AI publishes no public developer program, API documentation, SDK or machine-readable API contract; the platform is sold and integrated directly with transit agencies and municipalities.
image: https://cdn.sanity.io/images/q6pmksqm/production/bdddb692160a09d5666ec6c13fbfd79f55e2419d-1200x630.png
layout: provider
modified: '2026-08-04'
name: Hayden AI
nav: Providers
network: true
overview: 'Hayden AI is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Computer Vision, Transportation, and Transit.


  Hayden AI''s developer surface includes engineering blog, support, and 15 more developer resources.'
random_paper: 0
score:
  band: emerging
  composite: 18.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.8
      facet: regulatory
      mean: 13.3
      score: 18.6
      weight: 0.15
    base: 17.41
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 18.2
  coverage:
    artifact_dirs: 13
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 38.3
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 4.8
  previous_composite: 18.2
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    - jurisdiction: US
      standard: ccpa-cpra
    jurisdictions_satisfied: 2
    matched_via: tags
    regime: Government & Public Sector
    regime_id: government
    score: 18.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/hayden-ai/hayden-ai-2026-08-07T170050.png
security:
- kind: domain-security
  name: Hayden AI Domain Security
  slug: hayden-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: hayden-ai
tags:
- Company
- Artificial Intelligence
- Computer Vision
- Transportation
- Transit
- Smart Cities
- Government
- Traffic Enforcement
- Spatial Analytics
- Mobility
website: https://hayden.ai/
---
