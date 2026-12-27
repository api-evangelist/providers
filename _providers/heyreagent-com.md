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
- description: LinkedIn actions API provided by HeyReagent.
  name: HeyReagent API
  slug: heyreagent-api
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/heyreagent-com/plans/heyreagent-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/heyreagent-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/heyreagent-com/conformance/heyreagent-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/heyreagent-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/heyreagent-com/llms/heyreagent-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/heyreagent-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/heyreagent-com/well-known/heyreagent-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/heyreagent-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/heyreagent-com/hosts/heyreagent-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/heyreagent-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/heyreagent-com/vendors/heyreagent-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/heyreagent-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://heyreagent.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://heyreagent.com/privacy
- group: start
  title: ''
  type: Login
  url: https://heyreagent.com/signin
- group: start
  title: ''
  type: DeveloperPortal
  url: https://api.heyreagent.com<!--
- group: auth
  href: https://artifacts.apis.io/heyreagent-com/security/heyreagent-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/heyreagent-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://heyreagent.com/
- group: docs
  title: ''
  type: Documentation
  url: https://heyreagent.com/docs
- group: commercial
  title: ''
  type: Pricing
  url: https://heyreagent.com/pricing
- group: start
  title: ''
  type: GettingStarted
  url: https://heyreagent.com/how-it-works
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: null
    url: https://heyreagent.com/openapi.json
  - status: 401
    url: https://api.heyreagent.com/mcp
  - status: 401
    url: https://api.heyreagent.com/api/graphql
  - status: 200
    url: https://heyreagent.com/
  reason: partner-login
  state: gated
created: '2026-11-11'
description: HeyReagent provides an AI agent that runs your LinkedIn, answering inbox messages in your voice, following up, and finding contacts. It offers a free LinkedIn MCP server and API for Claude, ChatGPT, or n8n, with pricing plans and a free tier.
image: https://heyreagent.com/opengraph-image?36a84ab80f2caddb
layout: provider
modified: '2026-11-11'
name: HeyReagent
nav: Providers
network: true
overview: 'HeyReagent is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, LinkedIn, Automation, and Agents.


  HeyReagent''s developer surface includes documentation, pricing, getting-started guide, and 12 more developer resources.'
plans:
- name: HeyReagent Plans Pricing
  plan_count: 3
  slug: heyreagent-com-plans-pricing
random_paper: 32
score:
  band: emerging
  composite: 25.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.49
      facet: regulatory
      mean: 15.1
      score: 18.4
      weight: 0.15
    base: 25.32
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 25.82
  coverage:
    artifact_dirs: 11
    catalog_earned: 49.0
    catalog_earned_first_party: 12.0
    catalog_gap: 66.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 4.5
    contract_quality: 0.0
    developer_ergonomics: 25.6
    discoverability: 73.2
    operational_transparency: 0.0
  previous_composite: 25.8
  provenance:
    conformance: derived
  regulatory:
    applies: true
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
screenshot: https://apis.io/screenshots/heyreagent-com/heyreagent-com-2026-12-08T214531.png
security:
- kind: domain-security
  name: HeyReagent Domain Security
  slug: heyreagent-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: heyreagent-com
tags:
- Company
- Artificial Intelligence
- LinkedIn
- Automation
- Agents
website: https://heyreagent.com/
---
