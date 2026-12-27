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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 2.5
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 3
common:
- group: other
  href: https://artifacts.apis.io/waddle-labs/hosts/waddle-labs-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/waddle-labs-hosts.yml
- group: other
  href: https://artifacts.apis.io/waddle-labs/vendors/waddle-labs-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/waddle-labs-vendors.yml
- group: auth
  href: https://artifacts.apis.io/waddle-labs/security/waddle-labs-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/waddle-labs-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.waddlelabs.ai/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://waddlelabs.ai/developers/waddle-stack
- group: start
  title: ''
  type: SignUp
  url: https://waddlelabs.ai/api-access
- group: start
  title: ''
  type: Login
  url: https://app.waddlelabs.ai/
- group: company
  title: ''
  type: Blog
  url: https://www.waddlelabs.ai/writings
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/waddlelabs
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.waddlelabs.ai/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.waddlelabs.ai/terms
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://www.waddlelabs.ai/privacy
coverage:
  checked: '2026-12-24'
  detail: The Waddle-1 robot-use agent API is reachable only through the "Build with Waddle-1" early-access request form at waddlelabs.ai/api-access; no API reference, base URL, OpenAPI or pricing is published and the only developer page is an architecture write-up of the waddle-sdk/waddle-metal/waddle stack.
  evidence:
  - status: 200
    url: https://waddlelabs.ai/api-access
  - status: 200
    url: https://waddlelabs.ai/developers/waddle-stack
  - status: 401
    url: https://api.waddlelabs.ai/
  reason: sales-gate
  state: gated
created: '2026-12-24'
description: Waddle Labs (Waddle Laboratories Inc., a Delaware corporation, backed by Y Combinator) is an applied AI lab building LLM agents that control robots. Its Waddle agent harness routes models, runs a closed-loop environment for agentic reasoning and orchestrates sub-agents and MCP tools across robot arms and cameras through a hardware-agnostic stack (waddle-sdk, waddle-metal, waddle). Developer access to the Waddle-1 robot-use agent API is by early-access request only, and a Python waddle-sdk is published on PyPI.
layout: provider
modified: '2026-12-24'
name: Waddle Labs
nav: Providers
network: true
overview: 'Waddle Labs is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Robotics, Artificial Intelligence, AI Agents, and LLM.


  Waddle Labs'' developer surface includes signup flow, engineering blog, and 10 more developer resources.'
plans:
- name: Waddle Labs Plans Pricing
  plan_count: 0
  slug: waddle-labs-plans-pricing
random_paper: 8
rate_limits:
- limit_count: 0
  name: Waddle Labs Rate Limits
  slug: waddle-labs-rate-limits
score:
  band: emerging
  composite: 12.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.4
      facet: regulatory
      mean: 15.1
      score: 12.4
      weight: 0.15
    base: 12.94
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.54
  coverage:
    artifact_dirs: 9
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 11.6
    discoverability: 44.6
    operational_transparency: 4.8
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 12.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Waddle Labs Domain Security
  slug: waddle-labs-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: waddle-labs
tags:
- Company
- Robotics
- Artificial Intelligence
- AI Agents
- LLM
- Robot Control
- SDK
website: https://www.waddlelabs.ai/
---
