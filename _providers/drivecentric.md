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
- description: DriveCentric provides an AI‑powered automotive CRM platform; API documentation is not publicly available.
  name: DriveCentric API
  slug: drivecentric-api
artifact_total: 3
common:
- group: docs
  title: ''
  type: Documentation
  url: https://help.drivecentric.com/
- group: auth
  title: ''
  type: Compliance
  url: https://trust.drivecentric.com/
- group: agent
  href: https://artifacts.apis.io/drivecentric/llms/drivecentric-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/drivecentric-llms.txt
- group: auth
  href: https://artifacts.apis.io/drivecentric/well-known/drivecentric-help-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/drivecentric-help-security.txt
- group: agent
  href: https://artifacts.apis.io/drivecentric/well-known/drivecentric-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/drivecentric-well-known.yml
- group: other
  href: https://artifacts.apis.io/drivecentric/hosts/drivecentric-hosts.yml
  title: ''
  type: Hosts
  url: hosts/drivecentric-hosts.yml
- group: auth
  title: ''
  type: Security
  url: https://drivecentric.com/security
- group: start
  title: ''
  type: GettingStarted
  url: http://help.drivecentric.com/en/collections/19694523-onboarding-wizard-setup-guide
- group: auth
  href: https://artifacts.apis.io/drivecentric/security/drivecentric-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/drivecentric-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/drivecentric/security/drivecentric-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/drivecentric-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://drivecentric.com/
- group: operate
  title: ''
  type: Support
  url: https://drivecentric.com/support
- group: company
  title: ''
  type: Blog
  url: https://drivecentric.com/blog
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://drivecentric.com/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://drivecentric.com/terms-conditions
coverage:
  checked: '2026-11-16'
  detail: Documentation pages are behind JavaScript rendering and no machine‑readable spec was found.
  evidence:
  - status: 404
    url: https://drivecentric.com/docs
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-16'
description: DriveCentric provides an AI‑powered automotive CRM platform that helps car dealerships manage leads, automate follow‑up, and personalize customer engagement. Their cloud‑based solution combines real‑time visibility, AI agents, and mobile apps to streamline sales, service, and marketing operations. DriveCentric serves thousands of dealerships, offering tools such as Engagement Hub, AI Agents, and OEM certification integrations, all designed to replace clunky legacy systems with a unified, data‑driven experience.
image: https://framerusercontent.com/assets/P8CqFoNMENPKpngYsDpX83uo4.png
layout: provider
modified: '2026-11-16'
name: DriveCentric
nav: Providers
network: true
overview: 'DriveCentric is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Automotive CRM, Car Dealership Software, Sales Engagement, AI Agents, and DMS Integration.


  DriveCentric''s developer surface includes documentation, getting-started guide, support, engineering blog, and 11 more developer resources.'
random_paper: 2
score:
  band: emerging
  composite: 21.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.87
      facet: regulatory
      mean: 15.1
      score: 20.9
      weight: 0.15
    base: 20.28
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 21.15
  coverage:
    artifact_dirs: 9
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 29.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 27.9
    discoverability: 75.0
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 21.1
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 20.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: DriveCentric Domain Security
  slug: drivecentric-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: DriveCentric Trust Center
  slug: drivecentric-trust-center
  summary_line: SOC 2, ISO 27001
slug: drivecentric
tags:
- Automotive CRM
- Car Dealership Software
- Sales Engagement
- AI Agents
- DMS Integration
website: https://drivecentric.com/
---
