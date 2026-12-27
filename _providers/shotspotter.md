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
    error_semantics: false
    event_surface_described: verified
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
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 19.4
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: REST data APIs for ShotSpotter gunfire detection — incident data, CAD incident ID lookup, and ILS (Investigative Lead Summary) retrieval.
  name: ShotSpotter Data APIs
  slug: shotspotter-data-apis
- description: REST data APIs for SafePointe AI weapons detection — alert data and line-crossing data.
  name: SafePointe Data APIs
  slug: safepointe-data-apis
artifact_total: 4
asyncapis:
- description: ''
  name: Shotspotter Napi Webhooks
  slug: shotspotter-napi-webhooks
common:
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.soundthinking.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.soundthinking.com/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.soundthinking.com/api/overview
- group: auth
  title: ''
  type: Authentication
  url: https://docs.soundthinking.com/api/authentication
- group: design
  href: https://artifacts.apis.io/shotspotter/asyncapi/shotspotter-napi-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/shotspotter-napi-webhooks.yml
- group: operate
  title: ''
  type: Support
  url: https://www.soundthinking.com/contact/support-and-training/support/
- group: company
  title: ''
  type: Blog
  url: https://www.soundthinking.com/blog/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.soundthinking.com/privacy-policy/
- group: agent
  href: https://artifacts.apis.io/shotspotter/well-known/shotspotter-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/shotspotter-well-known.yml
- group: agent
  href: https://artifacts.apis.io/shotspotter/llms/shotspotter-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/shotspotter-llms.txt
- group: agent
  href: https://artifacts.apis.io/shotspotter/mcp/shotspotter-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/shotspotter-mcp.yml
- group: auth
  href: https://artifacts.apis.io/shotspotter/security/shotspotter-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/shotspotter-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.soundthinking.com
- group: other
  href: https://artifacts.apis.io/shotspotter/privacy/shotspotter-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/shotspotter-privacy-policy.yml
created: '2026-07-17'
description: 'ShotSpotter is the flagship acoustic gunshot detection service of SoundThinking, Inc. (Nasdaq: SSTI), the public safety technology company formerly named ShotSpotter, Inc. SoundThinking operates a portfolio of law-enforcement and security products including ShotSpotter gunfire detection, SafePointe AI weapons detection, PlateRanger license-plate recognition, CrimeTracer investigative search, CaseBuilder case management, and ResourceRouter patrol analytics. Developers integrate via the SoundThinking developer documentation at docs.soundthinking.com, which publishes REST data APIs for ShotSpotter (incident data, CAD incident ID, ILS) and SafePointe (alert data, line-crossing data), plus NAPI, a webhook/push notification interface that delivers real-time XML alert documents (ShotSpotter IALRT incident presentations and SafePointe SPALRT alerts) to a customer network endpoint, alongside an Applications IT Resource Guide.'
image: https://www.soundthinking.com/wp-content/themes/soundthinking/assets/images/soundthinking-logo.svg
layout: provider
modified: '2026-07-21'
name: ShotSpotter (SoundThinking)
nav: Providers
network: true
overview: 'ShotSpotter (SoundThinking) is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Public Safety, Gunshot Detection, Law Enforcement, and Weapons Detection.


  The ShotSpotter (SoundThinking) catalog on APIs.io includes 1 event-driven AsyncAPI specification.


  ShotSpotter (SoundThinking)''s developer surface includes documentation, API reference, authentication, support, engineering blog, and 9 more developer resources.'
random_paper: 31
score:
  band: emerging
  composite: 20.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.27
      facet: regulatory
      mean: 13.3
      score: 11.5
      weight: 0.15
    base: 21.06
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 20.79
  coverage:
    artifact_dirs: 11
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 12.8
    contract_governance: 0.0
    contract_quality: 39.0
    developer_ergonomics: 7.0
    discoverability: 64.3
    operational_transparency: 7.1
  previous_composite: 20.8
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Government & Public Sector
    regime_id: government
    score: 11.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/shotspotter/shotspotter-2026-09-02T155315.png
security:
- kind: domain-security
  name: ShotSpotter (SoundThinking) Domain Security
  slug: shotspotter-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: shotspotter
tags:
- Company
- Public Safety
- Gunshot Detection
- Law Enforcement
- Weapons Detection
- Acoustic Sensors
- Government
- Security
- Webhook
website: https://www.soundthinking.com
---
