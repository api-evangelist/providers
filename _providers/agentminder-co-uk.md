---
access_model:
  confidence: low
  label: Free trial
  onboarding: unknown
  pricing: free-trial
  public: false
  source:
  - plans
  - security
  trial: true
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
  href: https://artifacts.apis.io/agentminder-co-uk/plans/agentminder-co-uk-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/agentminder-co-uk-plans-pricing.yml
- group: auth
  href: https://artifacts.apis.io/agentminder-co-uk/security/agentminder-co-uk-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/agentminder-co-uk-vulnerability-disclosure.yml
- group: agent
  href: https://artifacts.apis.io/agentminder-co-uk/llms/agentminder-co-uk-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/agentminder-co-uk-llms.txt
- group: auth
  href: https://artifacts.apis.io/agentminder-co-uk/well-known/agentminder-co-uk-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/agentminder-co-uk-security.txt
- group: agent
  href: https://artifacts.apis.io/agentminder-co-uk/well-known/agentminder-co-uk-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/agentminder-co-uk-well-known.yml
- group: other
  href: https://artifacts.apis.io/agentminder-co-uk/hosts/agentminder-co-uk-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/agentminder-co-uk-hosts.yml
- group: other
  href: https://artifacts.apis.io/agentminder-co-uk/vendors/agentminder-co-uk-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/agentminder-co-uk-vendors.yml
- group: auth
  href: https://artifacts.apis.io/agentminder-co-uk/security/agentminder-co-uk-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/agentminder-co-uk-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/agentminder-co-uk/security/agentminder-co-uk-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/agentminder-co-uk-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://agentminder.co.uk/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://agentminder.co.uk/privacy.html
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://agentminder.co.uk/privacy.html
- group: commercial
  title: ''
  type: Pricing
  url: https://agentminder.co.uk/
- group: docs
  title: ''
  type: Documentation
  url: https://agentminder.co.uk/how-it-works.html
- group: operate
  title: ''
  type: Support
  url: https://agentminder.co.uk/faq.html
- group: commercial
  title: ''
  type: TermsOfService
  url: https://agentminder.co.uk/founding-terms.html
coverage:
  checked: '2026-12-23'
  detail: 'Agent Minder is a pre-launch consumer phone app whose agent connector is not public (llms.txt: "Not available yet"); agentminder.co.uk serves no OpenAPI, MCP or agent card, and the A2A-registry GAIP card it was harvested from is the sibling GAIP platform, already profiled as gaipagents-com.'
  evidence:
  - status: 200
    url: https://agentminder.co.uk/llms.txt
  - status: 404
    url: https://agentminder.co.uk/openapi.json
  - status: 404
    url: https://agentminder.co.uk/.well-known/agent-card.json
  - status: 404
    url: https://agentminder.co.uk/.well-known/mcp.json
  - status: 200
    url: https://join.agentminder.co.uk/.well-known/agent-card.json
  reason: no-developer-program
  state: none
created: '2026-12-23'
description: 'Agent Minder is a UK phone app, not yet launched, for people whose AI agents spend, book and send on their behalf: you set rules such as a spending limit, and AI agents that check with Agent Minder are asked to follow them, to ask you on your phone first when a rule says so, and to wait when you pause them, with a plain signed record of what the agents report. It is run by the same UK sole trader that trades as GAIP (the Governed Agentic Intelligence Platform, profiled separately as gaipagents-com), whose public record Agent Minder''s signed receipts are checked against. Agent Minder itself publishes no developer API; an A2A registry entry named GAIP points at join.agentminder.co.uk, which serves the GAIP runtime.'
image: https://agentminder.co.uk/screens/home.png
layout: provider
modified: '2026-12-23'
name: Agent Minder
nav: Providers
network: true
overview: 'Agent Minder is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, AI Agents, Consumer App, Agent Governance, and Approvals.


  Agent Minder''s developer surface includes pricing, documentation, support, and 13 more developer resources.'
plans:
- name: Agent Minder Plans Pricing
  plan_count: 1
  slug: agentminder-co-uk-plans-pricing
random_paper: 10
score:
  band: emerging
  composite: 20.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.58
      facet: regulatory
      mean: 15.1
      score: 25.6
      weight: 0.15
    base: 19.17
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 20.74
  coverage:
    artifact_dirs: 8
    catalog_earned: 35.0
    catalog_earned_first_party: 8.0
    catalog_gap: 80.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 42.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 14.0
    discoverability: 66.1
    operational_transparency: 9.5
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 25.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Agent Minder Domain Security
  slug: agentminder-co-uk-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Agent Minder Vulnerability Disclosure
  slug: agentminder-co-uk-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: agentminder-co-uk
tags:
- Company
- AI Agents
- Consumer App
- Agent Governance
- Approvals
- Mobile
website: https://agentminder.co.uk/
---
