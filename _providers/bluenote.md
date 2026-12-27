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
  href: https://artifacts.apis.io/bluenote/security/bluenote-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/bluenote-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.bluenote.ai/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.bluenote.ai/privacy-policy
- group: auth
  title: ''
  type: TrustCenter
  url: https://trust.bluenote.ai/
- group: company
  title: ''
  type: Website
  url: https://bluenote.ai/
- group: other
  href: https://artifacts.apis.io/bluenote/compliance/bluenote-compliance.yml
  title: ''
  type: Attestations
  url: compliance/bluenote-compliance.yml
created: '2026-07-17'
description: Bluenote is an AI platform for life sciences that automates regulatory and clinical documentation for pharmaceutical, medical device, diagnostic, and CDMO companies. Its AI agents, workflow builder, document generation, dataset search, and translation tooling accelerate regulatory submissions by 50-75% across the pre-clinical, clinical, CMC, regulatory, quality, and commercial stages of the product lifecycle. Bluenote is an enterprise, sales-led company with no public API, developer portal, or OpenAPI surface published as of this profile; it maintains a Vanta-hosted trust center and a public privacy policy. Backed by Electric Capital and Lux Capital, tracked in the API Evangelist network as a healthcare / life-sciences AI company.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/bluenote.png
layout: provider
modified: '2026-07-18'
name: Bluenote
nav: Providers
network: true
overview: Bluenote is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Healthcare, Life Sciences, Artificial Intelligence, and Regulatory.
random_paper: 22
score:
  band: minimal
  composite: 8.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.48
      facet: regulatory
      mean: 12.1
      score: 8.9
      weight: 0.15
    base: 8.64
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.16
  coverage:
    artifact_dirs: 4
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 19.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 8.2
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 8.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/bluenote/bluenote-2026-07-25T203456.png
security:
- kind: domain-security
  name: Bluenote Domain Security
  slug: bluenote-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: bluenote
tags:
- Company
- Healthcare
- Life Sciences
- Artificial Intelligence
- Regulatory
- Clinical Documentation
- Pharmaceuticals
- AI Agents
- Clinical Development
website: https://www.bluenote.ai/
---
