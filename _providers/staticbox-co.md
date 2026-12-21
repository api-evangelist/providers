---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: self
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: derived
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 41.0
  scored_at: '2026-12-20'
agentic_access:
- acting_count: 3
  human_in_the_loop: 0
  name: StaticBox Agentic Access
  operation_count: 5
  slug: staticbox-co-agentic-access
  summary_line: 5 operations · 3 acting
api_count: 1
apis:
- baseURL: https://staticbox.co
  baseurl_source: declared
  description: The Billing API from StaticBox, for billing.
  name: StaticBox Billing API
  slug: staticbox-co-billing-api
- baseURL: https://staticbox.co
  baseurl_source: declared
  description: The Browser API from StaticBox, for browser.
  name: StaticBox Browser API
  slug: staticbox-co-browser-api
- baseURL: https://staticbox.co
  baseurl_source: declared
  description: The Start API from StaticBox, for start.
  name: StaticBox Start API
  slug: staticbox-co-start-api
artifact_total: 7
common:
- group: agent
  href: https://artifacts.apis.io/staticbox-co/agentic-access/staticbox-co-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/staticbox-co-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/staticbox-co/rules/staticbox-co-rules.yml
  title: ''
  type: Spectral
  url: rules/staticbox-co-rules.yml
- group: design
  href: https://artifacts.apis.io/staticbox-co/errors/staticbox-co-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/staticbox-co-problem-types.yml
- group: design
  href: https://artifacts.apis.io/staticbox-co/conformance/staticbox-co-conformance.yml
  title: ''
  type: Conformance
  url: conformance/staticbox-co-conformance.yml
- group: agent
  href: https://artifacts.apis.io/staticbox-co/llms/staticbox-co-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/staticbox-co-llms.txt
- group: agent
  href: https://artifacts.apis.io/staticbox-co/well-known/staticbox-co-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/staticbox-co-well-known.yml
- group: other
  href: https://artifacts.apis.io/staticbox-co/hosts/staticbox-co-hosts.yml
  title: ''
  type: Hosts
  url: hosts/staticbox-co-hosts.yml
- group: start
  title: ''
  type: Login
  url: https://staticbox.co/signin
- group: auth
  href: https://artifacts.apis.io/staticbox-co/authentication/staticbox-co-authentication.yml
  title: ''
  type: Authentication
  url: authentication/staticbox-co-authentication.yml
- group: auth
  href: https://artifacts.apis.io/staticbox-co/security/staticbox-co-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/staticbox-co-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://staticbox.co
- group: docs
  title: ''
  type: Documentation
  url: https://staticbox.co/docs
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://staticbox.co/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://staticbox.co/terms
- group: auth
  title: ''
  type: Security
  url: https://staticbox.co/security
created: '2026-12-10'
description: StaticBox provides a persistent, cloud‑hosted Chrome browser that agents can use to access websites without being blocked as bots. It offers a real Chrome instance with a fixed home IP, enabling AI agents to retrieve pages, screenshots, and interact with sites that normally require a logged‑in user. The service includes a simple API key authentication, a free 7‑day trial, and a low‑cost monthly plan. StaticBox aims to simplify web automation for AI agents, supporting multiple MCP clients and integration with popular AI tools.
image: https://staticbox.co/static/img/og.png
layout: provider
modified: '2026-12-10'
name: StaticBox
nav: Providers
network: true
overview: 'StaticBox publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 3 APIs: Billing API, Browser API, and Start API. Tagged areas include Company, Browser, Automation, AI Agents, and Cloud.


  The StaticBox catalog on APIs.io includes 1 Spectral governance ruleset.


  StaticBox''s developer surface includes authentication, documentation, and 13 more developer resources.'
random_paper: 32
rules:
- authorship: generated
  effective_rule_count: 84
  extends:
  - spectral:oas
  name: StaticBox API Rules
  rule_count: 43
  severity_counts:
    error: 41
    hint: 0
    info: 1
    warn: 1
  slug: staticbox-co-rules
score:
  band: thin
  composite: 35.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.38
      facet: regulatory
      mean: 15.1
      score: 24.3
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 34.63
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 35.3
  coverage:
    artifact_dirs: 16
    catalog_earned: 41.5
    catalog_earned_first_party: 0.0
    catalog_gap: 73.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 18.2
    contract_quality: 52.4
    developer_ergonomics: 20.9
    discoverability: 83.9
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 35.3
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 3
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 24.3
  schema_version: 0.42.1
  scored_at: '2026-12-20'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: StaticBox Authentication
  slug: staticbox-co-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: StaticBox Domain Security
  slug: staticbox-co-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: staticbox-co
tags:
- Company
- Browser
- Automation
- AI Agents
- Cloud
website: https://staticbox.co
---
