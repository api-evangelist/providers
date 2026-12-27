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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: documented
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 28.0
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 4
common:
- group: agent
  href: https://artifacts.apis.io/theora/llms/theora-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/theora-llms.txt
- group: other
  href: https://artifacts.apis.io/theora/a2a/theora-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/theora-a2a.yml
- group: agent
  href: https://artifacts.apis.io/theora/mcp/theora-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/theora-mcp.yml
- group: agent
  href: https://artifacts.apis.io/theora/well-known/theora-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/theora-well-known.yml
- group: other
  href: https://artifacts.apis.io/theora/hosts/theora-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/theora-hosts.yml
- group: other
  href: https://artifacts.apis.io/theora/vendors/theora-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/theora-vendors.yml
- group: start
  title: ''
  type: GettingStarted
  url: https://developer.vanta.com/docs/quickstart/manage-vanta
- group: docs
  title: ''
  type: Documentation
  url: https://developer.vanta.com/
- group: auth
  href: https://artifacts.apis.io/theora/security/theora-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/theora-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.theorahq.com
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.theorahq.com/english-privacy-policy
- group: auth
  title: ''
  type: TrustCenter
  url: https://app.vanta.com/theorahq.com/trust/clbbk8sw0yeha42yg8x1yx
- group: other
  title: ''
  type: Accessibility
  url: https://www.theorahq.com/accessibility-statement
created: '2026-12-24'
description: Theora (Louiza, Inc. dba Theora; San Francisco and Boston; backed by Y Combinator) builds training data and environments that teach AI agents how real-world medicine is done. It provides supervised fine-tuning data with expert reasoning traces across multi-step clinical tasks, reinforcement-learning rubrics grounded in real-world outcomes, and high-fidelity FHIR-native EHR and PACS simulation environments populated with de-identified real patient data. No public API or developer documentation was found on its website.
image: https://static.wixstatic.com/media/f94bb7_4414a9f28d4f44318e7a844110d31638%7Emv2.png/v1/fit/w_2500,h_1330,al_c/f94bb7_4414a9f28d4f44318e7a844110d31638%7Emv2.png
layout: provider
mcp_servers:
- description: Theora's website (www.theorahq.com) is hosted on Wix, and its own llms.txt advertises a "Site MCP Endpoint" at https://www.theorahq.com/_api/mcp. This is the generic Wix-generated site visitor-assista
  name: Theora Site MCP Server (Wix site visitor assistant)
  slug: theora-site-mcp-server-wix-site-visitor-assistant
modified: '2026-12-24'
name: Theora
nav: Providers
network: true
overview: 'Theora is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Healthcare, AI Agents, and Reinforcement Learning.


  Theora''s developer surface includes getting-started guide, documentation, and 11 more developer resources.'
plans:
- name: Theora Plans Pricing
  plan_count: 0
  slug: theora-plans-pricing
random_paper: 3
rate_limits:
- limit_count: 0
  name: Theora Rate Limits
  slug: theora-rate-limits
score:
  band: emerging
  composite: 14.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.15
      facet: regulatory
      mean: 12.1
      score: 13.1
      weight: 0.15
    base: 13.99
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.14
  coverage:
    artifact_dirs: 12
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 14.9
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 20.9
    discoverability: 68.3
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 13.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Theora Domain Security
  slug: theora-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC
slug: theora
tags:
- Company
- Artificial Intelligence
- Healthcare
- AI Agents
- Reinforcement Learning
- Training Data
- FHIR
- Biopharma
website: https://www.theorahq.com
---
