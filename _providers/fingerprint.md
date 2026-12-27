---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Self-serve signup
  onboarding: self-serve
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: verified
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: deployed
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 30.4
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 2
  human_in_the_loop: 0
  name: Fingerprint Agentic Access
  operation_count: 6
  slug: fingerprint-agentic-access
  summary_line: 6 operations · 2 acting
api_count: 1
apis:
- baseURL: https://api.fpjs.io
  baseurl_source: declared
  description: Search identification events with filters.
  name: Fingerprint Event Search API
  slug: fingerprint-event-search-api
- baseURL: https://api.fpjs.io
  baseurl_source: declared
  description: Get and update individual identification events.
  name: Fingerprint Events API
  slug: fingerprint-events-api
- baseURL: https://api.fpjs.io
  baseurl_source: declared
  description: Find visitorIds likely belonging to the same person.
  name: Fingerprint Related Visitors API
  slug: fingerprint-related-visitors-api
- baseURL: https://api.fpjs.io
  baseurl_source: declared
  description: Get visit history and delete visitor data.
  name: Fingerprint Visitors API
  slug: fingerprint-visitors-api
- description: Fraud detection API offering highly accurate browser fingerprinting
  name: FingerprintJS Pro
  slug: fingerprintjs-pro
artifact_total: 18
collections:
- collection_type: open
  name: Fingerprint Server Event Search API
  slug: open-fingerprint-event-search-api
- collection_type: open
  name: Fingerprint Server Event Search Events API
  slug: open-fingerprint-events-api
- collection_type: open
  name: Fingerprint Server Event Search Related Visitors API
  slug: open-fingerprint-related-visitors-api
- collection_type: open
  name: Fingerprint Server Event Search Visitors API
  slug: open-fingerprint-visitors-api
- collection_type: open
  name: Fingerprint Server API
  slug: open-fingerprint
common:
- group: other
  href: https://artifacts.apis.io/fingerprint/capabilities/fingerprint-capability-edges.yml
  title: Fingerprint Business Capability Map
  type: CapabilityMap
  url: capabilities/fingerprint-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/fingerprint/agentic-access/fingerprint-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/fingerprint-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/fingerprint/security/fingerprint-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/fingerprint-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/fingerprint/security/fingerprint-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/fingerprint-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/fingerprint/authentication/fingerprint-authentication.yml
  title: ''
  type: Authentication
  url: authentication/fingerprint-authentication.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/fingerprintjs
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/fingerprintjs
- group: company
  title: ''
  type: Website
  url: https://fingerprint.com
- group: docs
  title: ''
  type: Documentation
  url: https://dev.fingerprint.com/docs
- group: commercial
  href: https://artifacts.apis.io/fingerprint/plans/fingerprint-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/fingerprint-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/fingerprint/rate-limits/fingerprint-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/fingerprint-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/fingerprint/finops/fingerprint-finops.yml
  title: ''
  type: FinOps
  url: finops/fingerprint-finops.yml
- group: company
  title: ''
  type: Blog
  url: https://fingerprint.com/rss.xml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/fingerprintjs/skills
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://fingerprint.com/.well-known/agent-skills/index.json
created: '2026-06-25'
description: Fingerprint (formerly FingerprintJS) is a device-identification and fraud-prevention platform. Its browser and mobile agents generate a stable visitorId, and the Server API returns detailed identification events enriched with Smart Signals (bot, VPN, proxy, tampering, emulator, and more) for account takeover, payment fraud, and bot-mitigation use cases.
finops:
- has_sources: true
  method: generated
  name: Fingerprint Finops
  primary_unit: ''
  service_category: Identity and Fraud Prevention
  slug: fingerprint-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/fingerprint.png
layout: provider
modified: '2026-06-25'
name: Fingerprint
nav: Providers
network: true
overview: 'Fingerprint publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 5 APIs, including Event Search API, Events API, Related Visitors API, and 2 more. Tagged areas include Device Identification, Fraud Prevention, Bot Detection, Smart Signals, and Identity.


  The Fingerprint catalog on APIs.io includes 1 Spectral governance ruleset.


  Fingerprint''s developer surface includes authentication, documentation, engineering blog, and 12 more developer resources.'
plans:
- name: Fingerprint Plans Pricing
  plan_count: 3
  slug: fingerprint-plans-pricing
random_paper: 32
rate_limits:
- limit_count: 2
  name: Fingerprint Rate Limits
  slug: fingerprint-rate-limits
rules:
- authorship: generated
  effective_rule_count: 108
  extends:
  - spectral:oas
  name: Fingerprint API Rules
  rule_count: 67
  severity_counts:
    error: 65
    hint: 0
    info: 1
    warn: 1
  slug: fingerprint-rules
score:
  band: thin
  composite: 32.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.24
      facet: regulatory
      mean: 15.1
      score: 13.5
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 33.71
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 32.77
  coverage:
    artifact_dirs: 17
    catalog_earned: 46.5
    catalog_earned_first_party: 0.0
    catalog_gap: 68.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 12.8
    contract_governance: 13.6
    contract_quality: 53.7
    developer_ergonomics: 37.7
    discoverability: 73.2
    operational_transparency: 9.5
  previous_composite: 32.8
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 4
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 13.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/fingerprint/fingerprint-2026-07-25T214519.png
security:
- kind: authentication
  name: Fingerprint Authentication
  slug: fingerprint-authentication
  summary_line: apiKey · 2 schemes
- kind: domain-security
  name: Fingerprint Domain Security
  slug: fingerprint-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Fingerprint Trust Center
  slug: fingerprint-trust-center
  summary_line: SOC 2, ISO 27001, GDPR, CSA STAR
slug: fingerprint
tags:
- Device Identification
- Fraud Prevention
- Bot Detection
- Smart Signals
- Identity
website: https://fingerprint.com
---
