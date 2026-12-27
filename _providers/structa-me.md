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
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 21.1
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: API for Structa platform providing AI‑powered business planning features.
  name: Structa API
  slug: structa-api
artifact_total: 3
common:
- group: auth
  href: https://artifacts.apis.io/structa-me/security/structa-me-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/structa-me-vulnerability-disclosure.yml
- group: agent
  href: https://artifacts.apis.io/structa-me/llms/structa-me-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/structa-me-llms.txt
- group: agent
  href: https://artifacts.apis.io/structa-me/well-known/structa-me-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/structa-me-well-known.yml
- group: other
  href: https://artifacts.apis.io/structa-me/hosts/structa-me-hosts.yml
  title: ''
  type: Hosts
  url: hosts/structa-me-hosts.yml
- group: other
  href: https://artifacts.apis.io/structa-me/vendors/structa-me-vendors.yml
  title: ''
  type: Vendors
  url: vendors/structa-me-vendors.yml
- group: auth
  href: https://artifacts.apis.io/structa-me/security/structa-me-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/structa-me-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/structa-me/security/structa-me-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/structa-me-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://structa.me/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://structa.me/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://structa.me/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://structa.me/lp
coverage:
  checked: '2026-11-26'
  detail: API documentation redirects to login, blocking public access.
  evidence:
  - status: 307
    url: https://structa.me/api-docs
  reason: auth-required
  state: gated
created: '2026-11-25'
description: Structa provides an AI‑powered business planning platform that captures and organizes internal knowledge such as meeting notes, proposals, and market insights. By converting this information into a searchable format, Structa’s AI assistant helps teams generate new business ideas, refine strategies, and make decisions even when users are offline. The service offers free personal spaces and tiered paid plans for organizations, emphasizing continuous learning from company data without requiring additional content creation.
layout: provider
modified: '2026-11-25'
name: Structa
nav: Providers
network: true
overview: 'Structa is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Business Planning, Knowledge Management, Software-as-a-Service, and Collaboration.


  Structa''s developer surface includes pricing and 10 more developer resources.'
random_paper: 29
score:
  band: emerging
  composite: 13.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.41
      facet: regulatory
      mean: 15.1
      score: 24.5
      weight: 0.15
    base: 12.41
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.82
  coverage:
    artifact_dirs: 8
    catalog_earned: 30.0
    catalog_earned_first_party: 0.0
    catalog_gap: 85.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 25.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 60.7
    operational_transparency: 9.5
  previous_composite: 13.8
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 24.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Structa Domain Security
  slug: structa-me-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Structa Vulnerability Disclosure
  slug: structa-me-vulnerability-disclosure
  summary_line: no policy recorded
slug: structa-me
tags:
- Artificial Intelligence
- Business Planning
- Knowledge Management
- Software-as-a-Service
- Collaboration
website: https://structa.me/
---
