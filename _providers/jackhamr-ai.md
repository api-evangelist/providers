---
access_model:
  confidence: low
  label: Free
  onboarding: unknown
  pricing: free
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
api_count: 0
artifact_total: 2
common:
- group: commercial
  href: https://artifacts.apis.io/jackhamr-ai/plans/jackhamr-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/jackhamr-ai-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/jackhamr-ai/well-known/jackhamr-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/jackhamr-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/jackhamr-ai/hosts/jackhamr-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/jackhamr-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/jackhamr-ai/vendors/jackhamr-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/jackhamr-ai-vendors.yml
- group: other
  title: ''
  type: Leadership
  url: https://www.jackhamr.ai/team
- group: auth
  href: https://artifacts.apis.io/jackhamr-ai/security/jackhamr-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/jackhamr-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://jackhamr.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://www.jackhamr.ai/docs/mcp
- group: docs
  title: ''
  type: APIReference
  url: https://www.jackhamr.ai/docs/mcp
- group: start
  title: ''
  type: GettingStarted
  url: https://www.jackhamr.ai/pricing
- group: company
  title: ''
  type: Blog
  url: https://www.jackhamr.ai/blogs
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.jackhamr.ai/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.jackhamr.ai/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://www.jackhamr.ai/pricing
coverage:
  checked: '2026-11-12'
  detail: The provider's documentation site https://www.jackhamr.ai/docs/mcp is public but no machine‑readable OpenAPI, AsyncAPI, GraphQL or other contract was found.
  evidence:
  - status: 200
    url: https://www.jackhamr.ai/docs/mcp
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-12'
description: JackHamr provides an AI Dev Team platform that builds, tests, reviews and ships software using specialist AI agents. Users can start for free with $30 credit, no card needed, and scale up to 16 cores and 64 GB RAM per agent. The service offers cloud‑hosted agents for roles like spec writing, development, QA, and product review, with one‑click deployment to custom domains. It includes pricing, use cases, principles, and extensive documentation.
image: https://www.jackhamr.ai/og-image.png
layout: provider
modified: '2026-11-12'
name: JackHamr
nav: Providers
network: true
overview: 'JackHamr is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, DevOps, Platform, Automation, and Software-as-a-Service.


  JackHamr''s developer surface includes documentation, API reference, getting-started guide, engineering blog, pricing, and 9 more developer resources.'
plans:
- name: JackHamr Plans Pricing
  plan_count: 1
  slug: jackhamr-ai-plans-pricing
random_paper: 0
score:
  band: emerging
  composite: 19.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.01
      facet: regulatory
      mean: 15.1
      score: 15.2
      weight: 0.15
    base: 19.56
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 19.58
  coverage:
    artifact_dirs: 10
    catalog_earned: 35.0
    catalog_earned_first_party: 8.0
    catalog_gap: 80.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 30.2
    discoverability: 50.0
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 19.6
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 15.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/jackhamr-ai/jackhamr-ai-2026-12-08T221525.png
security:
- kind: domain-security
  name: JackHamr Domain Security
  slug: jackhamr-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: jackhamr-ai
tags:
- Artificial Intelligence
- DevOps
- Platform
- Automation
- Software-as-a-Service
website: https://jackhamr.ai/
---
