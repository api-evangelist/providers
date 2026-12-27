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
  href: https://artifacts.apis.io/obento-health/hosts/obento-health-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/obento-health-hosts.yml
- group: auth
  href: https://artifacts.apis.io/obento-health/security/obento-health-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/obento-health-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.getobento.com
coverage:
  checked: '2026-12-23'
  detail: 'Both company domains are dead: www.getobento.com (the YC-listed website) fails the TLS handshake and answers HTTP with a Cloudflare Error 1000 "DNS points to prohibited IP" page, and obentohealth.com serves a Framer "Site not found" 404, so no site, docs or API surface remains to read.'
  evidence:
  - status: 403
    url: http://getobento.com
  - status: TLS handshake failure (no HTTP status)
    url: https://www.getobento.com
  - status: 404
    url: https://obentohealth.com
  reason: defunct
  state: none
created: '2026-12-23'
description: Obento Health is a San Francisco healthtech startup from Y Combinator's Summer 2023 batch that built a mobile-first, AI-assisted CRM co-pilot for medical device field sales reps, aimed at cutting documentation time and helping reps personalize interactions with healthcare customers. As of December 2026 neither of its web domains serves a site, and no public API, developer documentation or SDK was found.
layout: provider
modified: '2026-12-23'
name: Obento Health
nav: Providers
network: true
overview: Obento Health is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, CRM, Healthcare, Medical Devices, and Sales.
random_paper: 2
score:
  band: minimal
  composite: 2.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.65
      facet: regulatory
      mean: 12.1
      score: 1.1
      weight: 0.15
    base: 4.46
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 2.81
  coverage:
    artifact_dirs: 5
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 44.6
    operational_transparency: 0.0
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 1.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Obento Health Domain Security
  slug: obento-health-domain-security
  summary_line: DMARC
slug: obento-health
tags:
- Company
- CRM
- Healthcare
- Medical Devices
- Sales
- Artificial Intelligence
- B2B
website: https://www.getobento.com
---
