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
  href: https://artifacts.apis.io/inbound-health/security/inbound-health-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/inbound-health-domain-security.yml
coverage:
  checked: '2026-08-23'
  detail: Inbound Health ceased operations in December 2025 and MedArrive bought its care-navigation technology assets in March 2026; inboundhealth.com now answers Cloudflare HTTP 526 on every HTTPS path because its origin is gone, plain HTTP returns an identical "Site is not available" 404 page on every path including a nonsense control, none of the api/docs/developer/app/portal/status subdomains resolve in DNS, and the InboundHealth GitHub organization has zero public repositories, so there is no surface left to profile.
  evidence:
  - status: 526
    url: https://inboundhealth.com/
  - status: 526
    url: https://inboundhealth.com/openapi.json
  - status: 526
    url: https://inboundhealth.com/.well-known/agent-card.json
  - status: 526
    url: https://inboundhealth.com/llms.txt
  - status: 404
    url: http://inboundhealth.com/zzz-does-not-exist-9f3a
  - status: 200
    url: https://api.github.com/users/InboundHealth
  reason: defunct
  state: none
created: '2026-08-23'
description: 'Inbound Health was a Minneapolis, Minnesota company that enabled health systems and health plans to deliver hospital-level and skilled-nursing-level care in patients'' homes. It was spun out of Allina Health''s own Hospital-at-Home and SNF-at-Home programs in October 2022 with $20 million from Flare Capital Partners, and was led by co-founder and chief executive Dave Kerwar, previously chief product officer at Mount Sinai Health System, with Dr. Chi Huang as chief medical officer and Dave Zimmerman as chief operating officer. The company raised a $30 million Series B in September 2023 led by HealthQuest Capital, and in February 2024 released Inbound InHome, a proprietary patient-management and analytics platform for advanced care in the home: AI/ML-assisted identification and eligibility screening of candidate patients, device-agnostic biometric monitoring across devices, wearables and in-home sensors, a virtual care module carrying real-time video, audio, text and alerting
  between patient and care team, a workflow application automating logistics across the care episode, supply-chain management, and integration points into multiple EMRs. Inbound Health ceased operations in December 2025 after regulatory uncertainty over the federal Acute Hospital Care at Home (AHCAH) waiver stalled its next financing round; MedArrive acquired its AI-backed care-navigation technology assets in March 2026. Inbound InHome was sold only under signed health-system and health-plan agreements, and no public developer portal, API reference, SDK, or machine-readable specification (OpenAPI, AsyncAPI, GraphQL SDL, MCP manifest or A2A agent card) was ever published on an Inbound Health host. Both inboundhealth.com and www.inboundhealth.com now fail at the origin behind Cloudflare (HTTP 526) and every api/docs/developer/app/portal/status subdomain has been removed from DNS, so there is no live API surface to catalog. This profile is retained as a historical record.'
layout: provider
modified: '2026-08-23'
name: Inbound Health
nav: Providers
network: true
overview: Inbound Health is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Defunct, Healthcare, Hospital at Home, and Home Care.
random_paper: 26
score:
  band: minimal
  composite: 0.0
  coverage:
    artifact_dirs: 2
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 0.0
    operational_transparency: 0.0
  lifecycle: defunct
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: no_resolvable_host
  previous_composite: 0.0
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 1.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Inbound Health Domain Security
  slug: inbound-health-domain-security
  summary_line: TLSv1.3
slug: inbound-health
tags:
- Company
- Defunct
- Healthcare
- Hospital at Home
- Home Care
- Remote Patient Monitoring
- Value-Based Care
- Care Coordination
- Health Systems
- Digital Health
---
