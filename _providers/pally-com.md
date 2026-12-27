---
access_model:
  confidence: low
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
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
    well_known_catalog: false
  schema_version: '0.2'
  score: 18.3
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Pally provides an AI‑powered personal assistant API documented at the Guides section.
  name: Pally API
  slug: pally-api
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/pally-com/plans/pally-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/pally-com-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/pally-com/changelog/pally-com-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/pally-com-changelog.yml
- group: design
  href: https://artifacts.apis.io/pally-com/conformance/pally-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/pally-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/pally-com/llms/pally-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/pally-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/pally-com/well-known/pally-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/pally-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/pally-com/hosts/pally-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/pally-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/pally-com/vendors/pally-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/pally-com-vendors.yml
- group: build
  href: https://artifacts.apis.io/pally-com/packages/pally-com-packages.yml
  title: ''
  type: SDKs
  url: packages/pally-com-packages.yml
- group: build
  href: https://artifacts.apis.io/pally-com/packages/pally-com-packages.yml
  title: ''
  type: Packages
  url: packages/pally-com-packages.yml
- group: commercial
  title: ''
  type: Pricing
  url: https://pally.com/pricing
- group: operate
  title: ''
  type: ChangeLog
  url: https://pally.com/whats-new
- group: auth
  href: https://artifacts.apis.io/pally-com/security/pally-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/pally-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://pally.com/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://pally.com/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://pally.com/terms
- group: docs
  title: ''
  type: Documentation
  url: https://pally.com/brand
coverage:
  checked: '2026-11-20'
  detail: No OpenAPI, AsyncAPI, GraphQL, gRPC, or WSDL contract was found on the provider's hosts.
  evidence:
  - status: 530
    url: https://api.pally.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-20'
description: Pally is an AI‑powered personal assistant that you interact with via text messaging. It helps you remember tasks, schedule meetings, book travel, manage finances, and automate everyday workflows across apps like email, iMessage, WhatsApp, and Slack. Users can customize the assistant, integrate their own tools, and benefit from a free tier with optional paid plans for advanced features.
image: https://pally.com/opengraph-image.jpg?opengraph-image.2lirk9u_fbfk9.jpg
layout: provider
modified: '2026-11-20'
name: Pally
nav: Providers
network: true
overview: 'Pally is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include AI Assistant and Task Automation.


  Pally''s developer surface includes changelog, pricing, documentation, and 13 more developer resources.'
plans:
- name: Pally Plans Pricing
  plan_count: 3
  slug: pally-com-plans-pricing
random_paper: 30
score:
  band: emerging
  composite: 23.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.78
      facet: regulatory
      mean: 17.9
      score: 23.1
      weight: 0.15
    base: 23.06
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 23.84
  coverage:
    artifact_dirs: 12
    catalog_earned: 39.0
    catalog_earned_first_party: 12.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 16.3
    discoverability: 55.4
    operational_transparency: 14.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 23.8
  provenance:
    conformance: first-party
    mcp: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 23.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Pally Domain Security
  slug: pally-com-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: pally-com
tags:
- AI Assistant
- Task Automation
website: https://pally.com/
---
