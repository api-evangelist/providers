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
  url: https://gozauber.com
- group: operate
  title: ''
  type: Support
  url: https://gozauber.com/contact
- group: auth
  href: https://artifacts.apis.io/zauber/security/zauber-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/zauber-trust-center.yml
- group: auth
  title: ''
  type: Compliance
  url: https://trust.gozauber.com/
- group: auth
  href: https://artifacts.apis.io/zauber/security/zauber-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/zauber-domain-security.yml
created: '2026-07-17'
description: Zauber is an AI agent platform purpose-built for sea and air freight forwarding operations. Freight forwarders describe their processes in plain language and Zauber's AI agents execute them consistently across global operations, automating rate and booking workflows with exception handling, deploying global workflows with local execution, and giving operators real-time operational visibility into conversion rates, response times, and exception patterns. The platform integrates with existing systems including Office 365, CargoWise One, carrier portals, and proprietary tooling. Zauber is a portfolio company of Point Nine. No public API, developer portal, or developer documentation is currently published; this profile captures the company's identity and security posture.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/zauber.png
layout: provider
modified: '2026-07-21'
name: Zauber
nav: Providers
network: true
overview: 'Zauber is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Freight Forwarding, Logistics, AI Agents, and Supply Chain.


  Zauber''s developer surface includes support and 4 more developer resources.'
random_paper: 9
score:
  band: minimal
  composite: 7.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.07
      facet: regulatory
      mean: 15.1
      score: 8.0
      weight: 0.15
    base: 8.32
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.26
  coverage:
    artifact_dirs: 3
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 12.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 4.7
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 7.3
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 8.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/zauber/zauber-2026-09-02T171455.png
security:
- kind: domain-security
  name: Zauber Domain Security
  slug: zauber-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Zauber Trust Center
  slug: zauber-trust-center
  summary_line: ISO 27001, GDPR
slug: zauber
tags:
- Company
- Freight Forwarding
- Logistics
- AI Agents
- Supply Chain
- Automation
- Ocean Freight
- Air Freight
website: https://gozauber.com
---
