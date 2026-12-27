---
access_model:
  confidence: low
  gated: partner
  gated_source:
  - tag:No Public API
  - description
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
  href: https://artifacts.apis.io/naranga/security/naranga-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/naranga-domain-security.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/naranga-llc
- group: company
  title: ''
  type: Website
  url: https://naranga.com
created: '2026-07-04'
description: 'Naranga is a cloud-based franchise management platform for franchisors and multi-location brands, covering franchise sales CRM and lead management (emaximation), operations and multi-location support (nCompass), employee and franchisee training (nSpire), field audits and inspections, task and job scheduling, and local/multi-channel marketing. API access model: Naranga does NOT publish a documented public or self-serve developer API. There is no developer portal, no published API reference, no OpenAPI/Swagger definition, no SDKs, and no self-serve API keys as of this entry. Integrations with third-party systems (for example Twilio, RingCentral, Microsoft 365, AssureSign, and lead-capture/Zapier-style connectors) exist but are delivered through Naranga''s partner and professional-services onboarding (typically a multi-week implementation scoped per brand), not through open, documented, developer-facing endpoints. Pricing is quote-based / contact-sales.'
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/naranga.png
layout: provider
modified: '2026-07-04'
name: Naranga
nav: Providers
network: true
overview: Naranga is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Franchise Management, Lead Management, CRM, Training, and Field Audits.
random_paper: 8
score:
  band: minimal
  composite: 3.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.85
      facet: regulatory
      mean: 15.1
      score: 2.8
      weight: 0.15
    base: 4.82
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 2.98
  coverage:
    artifact_dirs: 3
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 3.0
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 2.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Naranga Domain Security
  slug: naranga-domain-security
  summary_line: DMARC
slug: naranga
tags:
- Franchise Management
- Lead Management
- CRM
- Training
- Field Audits
- Multi-Location
- Software-as-a-Service
website: https://naranga.com
---
