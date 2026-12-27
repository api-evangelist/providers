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
api_count: 0
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/party/plans/party-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/party-plans-pricing.yml
- group: other
  href: https://artifacts.apis.io/party/hosts/party-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/party-hosts.yml
- group: build
  href: https://artifacts.apis.io/party/integrations/party-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/party-integration-edges.yml
- group: auth
  href: https://artifacts.apis.io/party/security/party-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/party-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/party/security/party-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/party-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://party.build
- group: company
  title: ''
  type: Blog
  url: https://party.build/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://party.build
- group: start
  title: ''
  type: Login
  url: https://app.party.build
- group: commercial
  title: ''
  type: TermsOfService
  url: https://party.build/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://party.build/privacy
- group: auth
  title: ''
  type: Security
  url: https://party.build/security
coverage:
  checked: '2026-12-23'
  detail: party.build is a single-page marketing site for Party's agent build workspace whose nav and footer link only Pricing, Security, Blog, Legal and the app login, the homepage and FAQ name no API, SDK, CLI or MCP server, and no docs host or contract answered on party.build, app.party.build or api.party.build.
  evidence:
  - status: 200
    url: https://party.build
  - status: 200
    url: https://party.build/security
  - status: 404
    url: https://party.build/llms.txt
  - status: 200
    url: https://app.party.build
  reason: no-developer-program
  state: none
created: '2026-12-23'
description: Party offers a collaborative platform where product teams use AI coding agents to plan, build, review, and ship software features. The service provides shared threads with live previews, granular permissions, sandboxed environments, and integrations with tools such as Slack, Teams, Linear, Figma, and GitHub. Teams can run parallel sessions, set project budgets, and choose between Party‑managed credits or their own model keys.
image: https://party.build/og.png
layout: provider
modified: '2026-12-23'
name: Party
nav: Providers
network: true
overview: 'Party is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include AI Agents, Sandbox Environments, Coding Agents, Developer Tools, and Collaboration.


  Party''s developer surface includes engineering blog, pricing, and 10 more developer resources.'
plans:
- name: Party Plans Pricing
  plan_count: 4
  slug: party-plans-pricing
random_paper: 0
score:
  band: emerging
  composite: 19.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.02
      facet: regulatory
      mean: 15.1
      score: 21.9
      weight: 0.15
    base: 18.86
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 19.88
  coverage:
    artifact_dirs: 7
    catalog_earned: 39.0
    catalog_earned_first_party: 12.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 48.2
    operational_transparency: 9.5
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 21.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Party Domain Security
  slug: party-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Party Vulnerability Disclosure
  slug: party-vulnerability-disclosure
  summary_line: contact published
slug: party
tags:
- AI Agents
- Sandbox Environments
- Coding Agents
- Developer Tools
- Collaboration
- Product Development
website: https://party.build
---
