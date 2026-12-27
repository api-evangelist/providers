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
    auth_clarity: false
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: verified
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
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 16.9
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 3
asyncapis:
- description: ''
  name: Velrim Com Webhooks
  slug: velrim-com-webhooks
common:
- group: commercial
  href: https://artifacts.apis.io/velrim-com/plans/velrim-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/velrim-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/velrim-com/asyncapi/velrim-com-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/velrim-com-webhooks.yml
- group: operate
  href: https://artifacts.apis.io/velrim-com/changelog/velrim-com-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/velrim-com-changelog.yml
- group: operate
  href: https://artifacts.apis.io/velrim-com/lifecycle/velrim-com-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/velrim-com-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/velrim-com/lifecycle/velrim-com-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/velrim-com-lifecycle.yml
- group: agent
  href: https://artifacts.apis.io/velrim-com/llms/velrim-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/velrim-com-llms.txt
- group: other
  href: https://artifacts.apis.io/velrim-com/hosts/velrim-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/velrim-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/velrim-com/vendors/velrim-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/velrim-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://velrim.com/terms
- group: operate
  title: ''
  type: StatusPage
  url: https://velrim.com/status
- group: start
  title: ''
  type: SignUp
  url: https://velrim.com/signup
- group: auth
  title: ''
  type: Security
  url: https://velrim.com/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://velrim.com/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://velrim.com/pricing
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/velrimhq
- group: operate
  title: ''
  type: ChangeLog
  url: https://velrim.com/changelog
- group: company
  title: ''
  type: Blog
  url: https://velrim.com/blog
- group: start
  title: ''
  type: GettingStarted
  url: https://velrim.com/docs
- group: docs
  title: ''
  type: Documentation
  url: https://docs.velrim.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://api.velrim.com`
- group: auth
  href: https://artifacts.apis.io/velrim-com/security/velrim-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/velrim-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://velrim.com/
coverage:
  checked: '2026-11-28'
  detail: Documentation pages exist but no OpenAPI, AsyncAPI, GraphQL, or other machine‑readable contracts were found.
  evidence:
  - status: 404
    url: https://api.velrim.com/openapi.json
  - status: 404
    url: https://api.velrim.com/openapi.yaml
  - status: 301
    url: https://docs.velrim.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-27'
description: Velrim provides a document extraction API that transforms unstructured documents into typed, verified objects. Developers can define schemas using Zod or Pydantic, and the service returns data with per‑field confidence scores and bounding‑box grounding, enabling reliable downstream processing and integration.
image: https://velrim.com/og.png
layout: provider
modified: '2026-11-27'
name: Velrim
nav: Providers
network: true
overview: 'Velrim is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Document Extraction, Typed Objects, and SDK.


  The Velrim catalog on APIs.io includes 1 event-driven AsyncAPI specification.


  Velrim''s developer surface includes changelog, signup flow, pricing, engineering blog, getting-started guide, documentation, and 16 more developer resources.'
plans:
- name: Velrim Plans Pricing
  plan_count: 2
  slug: velrim-com-plans-pricing
random_paper: 19
score:
  band: thin
  composite: 36.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.15
      facet: regulatory
      mean: 15.1
      score: 14.1
      weight: 0.15
    base: 36.17
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 36.02
  coverage:
    artifact_dirs: 15
    catalog_earned: 30.0
    catalog_earned_first_party: 8.0
    catalog_gap: 85.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 53.2
    contract_governance: 0.0
    contract_quality: 39.0
    developer_ergonomics: 18.6
    discoverability: 46.4
    operational_transparency: 57.1
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 36.0
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 14.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Velrim Domain Security
  slug: velrim-com-domain-security
  summary_line: TLSv1.3
slug: velrim-com
tags:
- Document Extraction
- Typed Objects
- SDK
website: https://velrim.com/
---
