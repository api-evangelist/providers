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
api_count: 1
apis:
- description: API for Sayw Instagram automation platform
  name: Sayw API
  slug: sayw-api
artifact_total: 3
common:
- group: auth
  href: https://artifacts.apis.io/sayw-app/security/sayw-app-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/sayw-app-vulnerability-disclosure.yml
- group: agent
  href: https://artifacts.apis.io/sayw-app/llms/sayw-app-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/sayw-app-llms.txt
- group: auth
  href: https://artifacts.apis.io/sayw-app/well-known/sayw-app-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/sayw-app-security.txt
- group: agent
  href: https://artifacts.apis.io/sayw-app/well-known/sayw-app-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/sayw-app-well-known.yml
- group: other
  href: https://artifacts.apis.io/sayw-app/hosts/sayw-app-hosts.yml
  title: ''
  type: Hosts
  url: hosts/sayw-app-hosts.yml
- group: other
  href: https://artifacts.apis.io/sayw-app/vendors/sayw-app-vendors.yml
  title: ''
  type: Vendors
  url: vendors/sayw-app-vendors.yml
- group: auth
  href: https://artifacts.apis.io/sayw-app/security/sayw-app-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/sayw-app-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/sayw-app/security/sayw-app-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/sayw-app-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://sayw.app/
- group: company
  title: ''
  type: Blog
  url: https://sayw.app/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://sayw.app/?lang=en
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://sayw.app/privacy?lang=en
- group: commercial
  title: ''
  type: TermsOfService
  url: https://sayw.app/terms?lang=en
coverage:
  checked: '2026-11-23'
  detail: No OpenAPI, AsyncAPI, GraphQL, or other machine‑readable contract was found on any discovered host.
  evidence:
  - status: failed
    url: https://api.sayw.app/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-23'
description: Sayw provides Instagram automation tools powered by AI, enabling creators and businesses to automatically reply to comments and direct messages with personalized content. The platform integrates with the official Instagram API, offers a no‑code interface, free and paid plans, and features such as comment‑triggered guides, AI‑driven conversation handling, and CRM tracking for leads generated via Instagram.
image: https://sayw.app/opengraph-image
layout: provider
modified: '2026-11-23'
name: Sayw
nav: Providers
network: true
overview: 'Sayw is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Instagram, Automation, Artificial Intelligence, Marketing, and Software-as-a-Service.


  Sayw''s developer surface includes engineering blog, pricing, and 11 more developer resources.'
random_paper: 18
score:
  band: emerging
  composite: 15.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.78
      facet: regulatory
      mean: 15.1
      score: 20.3
      weight: 0.15
    base: 14.3
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 15.08
  coverage:
    artifact_dirs: 10
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 25.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 75.0
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 15.1
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 20.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Sayw Domain Security
  slug: sayw-app-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Sayw Vulnerability Disclosure
  slug: sayw-app-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: sayw-app
tags:
- Instagram
- Automation
- Artificial Intelligence
- Marketing
- Software-as-a-Service
website: https://sayw.app/
---
