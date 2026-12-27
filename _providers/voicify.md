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
- group: other
  href: https://artifacts.apis.io/voicify/hosts/voicify-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/voicify-hosts.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://voicify.com/company/privacy
- group: auth
  href: https://artifacts.apis.io/voicify/security/voicify-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/voicify-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://voicify.com
coverage:
  checked: '2026-12-25'
  detail: Provider website renders documentation via client‑side JavaScript with no machine‑readable OpenAPI spec discovered.
  evidence:
  - status: 200
    url: https://voicify.com
  reason: js-rendered-docs
  state: unreadable
created: '2026-12-24'
description: Voicify provides an enterprise conversational voice AI platform that transforms inbound phone calls into seamless, AI‑driven interactions. Serving industries such as restaurants, healthcare, hotels, automotive, and dental, Voicify automates ordering, reservations, patient scheduling, concierge services, and service bookings. The platform offers integrations with POS, EHR, and DMS systems, and maintains compliance certifications including SOC 2 Type II, ISO 27001, PCI DSS, and HIPAA. It aims to reimagine the phone call experience for businesses seeking scalable, intelligent voice solutions.
image: https://voicify.com/images/voicify-logo.png
layout: provider
modified: '2026-12-24'
name: Voicify
nav: Providers
network: true
overview: Voicify is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Voice AI, Conversational AI, Enterprise, and Software-as-a-Service.
random_paper: 1
score:
  band: minimal
  composite: 4.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.63
      facet: regulatory
      mean: 17.9
      score: 7.0
      weight: 0.15
    base: 6.52
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 4.89
  coverage:
    artifact_dirs: 7
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 48.2
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 7.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Voicify Domain Security
  slug: voicify-domain-security
  summary_line: TLSv1.3 · DMARC
slug: voicify
tags:
- Company
- Voice AI
- Conversational AI
- Enterprise
- Software-as-a-Service
website: https://voicify.com
---
