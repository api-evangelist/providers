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
- description: API documentation for mttrly platform, providing incident response and server management features.
  name: mttrly API
  slug: mttrly-api
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/mttrly-com/plans/mttrly-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/mttrly-com-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/mttrly-com/changelog/mttrly-com-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/mttrly-com-changelog.yml
- group: design
  href: https://artifacts.apis.io/mttrly-com/conformance/mttrly-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/mttrly-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/mttrly-com/llms/mttrly-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/mttrly-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/mttrly-com/well-known/mttrly-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/mttrly-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/mttrly-com/hosts/mttrly-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/mttrly-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/mttrly-com/vendors/mttrly-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/mttrly-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://mttrly.com/terms
- group: operate
  title: ''
  type: Support
  url: https://mttrly.com/support
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://mttrly.com/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://mttrly.com/pricing
- group: start
  title: ''
  type: Login
  url: https://app.mttrly.com/login
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/mttrly
- group: docs
  title: ''
  type: Documentation
  url: https://mttrly.com/docs
- group: operate
  title: ''
  type: ChangeLog
  url: https://mttrly.com/changelog
- group: company
  title: ''
  type: Blog
  url: https://mttrly.com/blog
- group: auth
  href: https://artifacts.apis.io/mttrly-com/security/mttrly-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/mttrly-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://mttrly.com/
coverage:
  checked: '2026-11-18'
  detail: Provider documentation is HTML without any OpenAPI, AsyncAPI, GraphQL, gRPC, or WSDL specifications.
  evidence:
  - status: 200
    url: https://mttrly.com/docs
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-18'
description: mttrly provides AI‑powered incident response and server management for solo founders and small teams. Their platform watches VPS servers, gathers evidence of failures, and proposes fixes, requiring user approval for risky actions. It aims to replace manual 3 am SSH debugging with automated diagnostics, leveraging multi‑step AI reasoning, audit logs, and integrations like Telegram and MCP‑enabled IDEs. The service offers a free watchdog tier and paid plans with advanced AI features, targeting developers who need reliable, low‑maintenance production monitoring.
image: https://mttrly.com/opengraph-image?a251baa01c9023f4
layout: provider
modified: '2026-11-18'
name: mttrly
nav: Providers
network: true
overview: 'mttrly is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Incident Response, Artificial Intelligence, Server Management, DevOps, and Small Business.


  mttrly''s developer surface includes changelog, support, pricing, documentation, engineering blog, and 13 more developer resources.'
plans:
- name: mttrly Plans Pricing
  plan_count: 3
  slug: mttrly-com-plans-pricing
random_paper: 8
score:
  band: thin
  composite: 27.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.49
      facet: regulatory
      mean: 15.1
      score: 18.4
      weight: 0.15
    base: 26.68
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 27.18
  coverage:
    artifact_dirs: 13
    catalog_earned: 44.0
    catalog_earned_first_party: 12.0
    catalog_gap: 71.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 16.3
    discoverability: 64.3
    operational_transparency: 19.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 27.2
  provenance:
    conformance: first-party
    mcp: unknown
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 18.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: mttrly Domain Security
  slug: mttrly-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: mttrly-com
tags:
- Incident Response
- Artificial Intelligence
- Server Management
- DevOps
- Small Business
website: https://mttrly.com/
---
