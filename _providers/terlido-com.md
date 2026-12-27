---
access_model:
  confidence: medium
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
api_count: 0
artifact_total: 12
common:
- group: other
  href: https://artifacts.apis.io/terlido-com/capabilities/terlido-com-capability-edges.yml
  title: Terlido Business Capability Map
  type: CapabilityMap
  url: capabilities/terlido-com-capability-edges.yml
- group: commercial
  href: https://artifacts.apis.io/terlido-com/plans/terlido-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/terlido-com-plans-pricing.yml
- group: auth
  href: https://artifacts.apis.io/terlido-com/security/terlido-com-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/terlido-com-vulnerability-disclosure.yml
- group: agent
  href: https://artifacts.apis.io/terlido-com/llms/terlido-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/terlido-com-llms.txt
- group: auth
  href: https://artifacts.apis.io/terlido-com/well-known/terlido-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/terlido-com-security.txt
- group: agent
  href: https://artifacts.apis.io/terlido-com/well-known/terlido-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/terlido-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/terlido-com/hosts/terlido-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/terlido-com-hosts.yml
- group: start
  title: ''
  type: Login
  url: https://terlido.com/login
- group: operate
  title: ''
  type: ChangeLog
  url: https://terlido.com/changelog
- group: docs
  title: ''
  type: Documentation
  url: https://help.terlido.com/
- group: company
  title: ''
  type: Website
  url: https://terlido.com/
- group: company
  title: ''
  type: Blog
  url: https://terlido.com/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://terlido.com/pricing
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://terlido.com/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://terlido.com/terms
- group: operate
  title: ''
  type: Support
  url: https://help.terlido.com
- group: auth
  href: https://artifacts.apis.io/terlido-com/security/terlido-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/terlido-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/terlido-com/security/terlido-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/terlido-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://terlido.com/
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: 401
    url: https://terlido.com/api/graphql
  - status: 401
    url: https://terlido.com/api/mcp
  - status: 200
    url: https://terlido.com/
  reason: partner-login
  state: gated
created: '2026-11-26'
description: Terlido is a cold email and newsletter platform that enables users to run outreach campaigns and send newsletters directly from their own mailboxes such as Gmail, Microsoft 365, or any SMTP service. The service combines AI agents like Claude and ChatGPT to draft content, supports multiple channels including email, LinkedIn, WhatsApp, and calls, and provides daily sending budgets to protect domain reputation. It offers free warm‑up on all plans, flexible pricing, and tools for managing contacts and campaigns, positioning itself as a comprehensive solution for SaaS founders and marketers.
image: https://terlido.com/opengraph-image-12gd74?1339e3da9f3ac709
json_schemas:
- name: PatchBroadcastsIdRequest
  property_count: 10
  slug: terlido-com-patch-broadcasts-id-request
- name: PatchPublicationsIdRequest
  property_count: 25
  slug: terlido-com-patch-publications-id-request
- name: PostBroadcastsIdCancelResponse
  property_count: 2
  slug: terlido-com-post-broadcasts-id-cancel-response
- name: PostEnrollmentsRequest
  property_count: 3
  slug: terlido-com-post-enrollments-request
- name: PostEnrollmentsResponse
  property_count: 2
  slug: terlido-com-post-enrollments-response
- name: PostHooksRequest
  property_count: 2
  slug: terlido-com-post-hooks-request
jsonld:
- class_count: 37
  name: Terlido Com Context
  property_count: 67
  slug: terlido-com-context
layout: provider
modified: '2026-11-26'
name: Terlido
nav: Providers
network: true
overview: 'Terlido is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Cold Email, Newsletters, Outreach, Email Deliverability, and AI Agents.


  The Terlido catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Terlido''s developer surface includes changelog, documentation, engineering blog, pricing, support, and 14 more developer resources.'
plans:
- name: Terlido Plans Pricing
  plan_count: 4
  slug: terlido-com-plans-pricing
random_paper: 39
rules:
- authorship: generated
  effective_rule_count: 87
  extends:
  - spectral:oas
  name: Terlido API Rules
  rule_count: 46
  severity_counts:
    error: 43
    hint: 0
    info: 1
    warn: 2
  slug: terlido-com-rules
score:
  band: thin
  composite: 34.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.21
      facet: regulatory
      mean: 15.1
      score: 29.8
      weight: 0.15
    base: 32.34
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 34.54
  coverage:
    artifact_dirs: 24
    catalog_earned: 54.5
    catalog_earned_first_party: 12.0
    catalog_gap: 60.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 18.2
    contract_quality: 19.4
    developer_ergonomics: 16.3
    discoverability: 66.1
    operational_transparency: 23.8
  previous_composite: 34.5
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 29.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Terlido Authentication
  slug: terlido-com-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Terlido Domain Security
  slug: terlido-com-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: vulnerability-disclosure
  name: Terlido Vulnerability Disclosure
  slug: terlido-com-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: terlido-com
tags:
- Cold Email
- Newsletters
- Outreach
- Email Deliverability
- AI Agents
website: https://terlido.com/
---
