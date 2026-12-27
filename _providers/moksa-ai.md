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
  url: https://moksa.ai/
- group: company
  title: ''
  type: About
  url: https://moksa.ai/about
- group: other
  title: ''
  type: Features
  url: https://moksa.ai/features
- group: other
  title: ''
  type: CaseStudies
  url: https://moksa.ai/casestudies
- group: operate
  title: ''
  type: Contact
  url: https://moksa.ai/contact
- group: auth
  href: https://artifacts.apis.io/moksa-ai/security/moksa-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/moksa-ai-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/moksa-ai/security/moksa-ai-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/moksa-ai-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/moksa-ai/security/moksa-ai-trust-center.yml
  title: ''
  type: Compliance
  url: security/moksa-ai-trust-center.yml
- group: design
  href: https://artifacts.apis.io/moksa-ai/conformance/moksa-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/moksa-ai-conformance.yml
created: '2026-07-17'
description: mokSa AI (moksa.ai) is an AI-powered surveillance and video-analytics platform that delivers real-time threat detection, automated alerts, and smarter operational decision-making from a single intelligent system. The platform integrates with existing camera and monitoring infrastructure and applies real-time training and analysis to detect security and safety threats across retail spaces, hospitality and lodging, educational institutions, fuel and service stations, and food-handling environments. mokSa AI states SOC 2 Type 2 certification and GDPR compliance for its data handling. The company was surfaced as a Techstars portfolio company and added to the API Evangelist network. No public API, developer documentation, or SDK surface was found during enrichment.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/moksa-ai.png
layout: provider
modified: '2026-07-20'
name: mokSa AI
nav: Providers
network: true
overview: mokSa AI is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Surveillance, Video Analytics, and Security.
random_paper: 26
score:
  band: minimal
  composite: 9.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.34
      facet: regulatory
      mean: 15.1
      score: 12.8
      weight: 0.15
    base: 9.56
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.22
  coverage:
    artifact_dirs: 4
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 12.8
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 9.2
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 12.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/moksa-ai/moksa-ai-2026-08-07T184059.png
security:
- kind: domain-security
  name: mokSa AI Domain Security
  slug: moksa-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: mokSa AI Trust Center
  slug: moksa-ai-trust-center
  summary_line: SOC 2 Type 2, GDPR
slug: moksa-ai
tags:
- Company
- Artificial Intelligence
- Surveillance
- Video Analytics
- Security
- Computer Vision
- Threat Detection
website: https://moksa.ai/
---
