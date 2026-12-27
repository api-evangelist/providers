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
    agent_card: conformant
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
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 14.3
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Public Model Context Protocol server for the TRLC-DK1 documentation, hosted on the Mintlify docs platform. It offers documentation search, a read-only virtual filesystem query over the docs, and a fee
  name: TRLC-DK1 Docs MCP Server
  slug: trlc-dk1-docs-mcp
artifact_total: 5
common:
- group: agent
  href: https://artifacts.apis.io/the-robot-learning-company/llms/the-robot-learning-company-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/the-robot-learning-company-llms.txt
- group: other
  href: https://artifacts.apis.io/the-robot-learning-company/a2a/the-robot-learning-company-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/the-robot-learning-company-a2a.yml
- group: agent
  href: https://artifacts.apis.io/the-robot-learning-company/well-known/the-robot-learning-company-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/the-robot-learning-company-well-known.yml
- group: other
  href: https://artifacts.apis.io/the-robot-learning-company/hosts/the-robot-learning-company-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/the-robot-learning-company-hosts.yml
- group: build
  href: https://artifacts.apis.io/the-robot-learning-company/integrations/the-robot-learning-company-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/the-robot-learning-company-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/the-robot-learning-company/vendors/the-robot-learning-company-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/the-robot-learning-company-vendors.yml
- group: build
  href: https://artifacts.apis.io/the-robot-learning-company/packages/the-robot-learning-company-packages.yml
  title: ''
  type: SDKs
  url: packages/the-robot-learning-company-packages.yml
- group: build
  href: https://artifacts.apis.io/the-robot-learning-company/packages/the-robot-learning-company-packages.yml
  title: ''
  type: Packages
  url: packages/the-robot-learning-company-packages.yml
- group: company
  title: ''
  type: Website
  url: https://www.robot-learning.co/
- group: auth
  href: https://artifacts.apis.io/the-robot-learning-company/security/the-robot-learning-company-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/the-robot-learning-company-domain-security.yml
- group: docs
  title: ''
  type: Documentation
  url: https://docs.robot-learning.co/0_index
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.robot-learning.co/1_unboxing_and_setup
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/robot-learning-co
- group: build
  title: ''
  type: SourceCode
  url: https://github.com/robot-learning-co/trlc-dk1
- group: operate
  title: ''
  type: Support
  url: https://discord.gg/PTZ3CN5WkJ
created: '2026-12-24'
description: 'The Robot Learning Company (Robot Learning Co., robot-learning.co) is a Y Combinator-backed robotics company that builds TRLC-DK1, a low-cost robot arm development kit for robot learning: a follower arm with position and impedance control, an open-source passive leader arm for teleoperation, and open hardware files (STLs, a light box, a bimanual framing setup). Its software ships as a Python LeRobot plugin installed from GitHub, and its documentation site exposes llms.txt, a markdown twin of every page and a public, unauthenticated docs-search MCP server. The company publishes no web API.'
layout: provider
mcp_servers:
- description: Remote MCP server at docs.robot-learning.co over streamable HTTP; 3 tools listed.
  name: TRLC-DK1 Docs MCP server
  slug: trlc-dk1-docs
modified: '2026-12-24'
name: The Robot Learning Company
nav: Providers
network: true
overview: 'The Robot Learning Company is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Robotics, Robot Learning, Hardware, and Teleoperation.


  The Robot Learning Company''s developer surface includes documentation, getting-started guide, support, and 12 more developer resources.'
plans:
- name: The Robot Learning Company Plans Pricing
  plan_count: 0
  slug: the-robot-learning-company-plans-pricing
random_paper: 13
rate_limits:
- limit_count: 0
  name: The Robot Learning Company Rate Limits
  slug: the-robot-learning-company-rate-limits
score:
  band: emerging
  composite: 12.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.93
      facet: regulatory
      mean: 15.1
      score: 2.2
      weight: 0.15
    base: 14.31
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.38
  coverage:
    artifact_dirs: 12
    catalog_earned: 35.0
    catalog_earned_first_party: 0.0
    catalog_gap: 80.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 32.6
    discoverability: 71.7
    operational_transparency: 4.8
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 2.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: The Robot Learning Company Domain Security
  slug: the-robot-learning-company-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: the-robot-learning-company
tags:
- Company
- Robotics
- Robot Learning
- Hardware
- Teleoperation
- Open Source
- LE Robot
- MCP
website: https://www.robot-learning.co/
---
