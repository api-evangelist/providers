---
access_model:
  confidence: low
  gated: none
  gated_source:
  - onboarding
  label: Open access
  onboarding: open
  pricing: unknown
  public: true
  source:
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: false
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 36.6
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: Void's public API provides code review, MCP server functions, and sports scores.
  name: Void API
  slug: void-api
- baseURL: https://a-to-mind.com
  baseurl_source: declared
  conformant_ops: 3
  description: What Void can do and what is on sale.
  name: A-to-Mind Discovery API
  slug: a-to-mind-com-discovery-api
- baseURL: https://a-to-mind.com
  baseurl_source: declared
  conformant_ops: 0
  description: Void as an MCP server (streamable HTTP, JSON replies).
  name: A-to-Mind MCP API
  slug: a-to-mind-com-mcp-api
- baseURL: https://a-to-mind.com
  baseurl_source: declared
  conformant_ops: 1
  description: 'Void''s code review: instant pattern checks free, a closer read by an AI reviewer with a key.'
  name: A-to-Mind Review API
  slug: a-to-mind-com-review-api
- baseURL: https://a-to-mind.com
  baseurl_source: declared
  conformant_ops: 0
  description: The Sports API from A-to-Mind, for sports.
  name: A-to-Mind Sports API
  slug: a-to-mind-com-sports-api
artifact_total: 13
common:
- group: other
  href: https://artifacts.apis.io/a-to-mind-com/capabilities/a-to-mind-com-capability-edges.yml
  title: A-to-Mind Business Capability Map
  type: CapabilityMap
  url: capabilities/a-to-mind-com-capability-edges.yml
- group: auth
  href: https://artifacts.apis.io/a-to-mind-com/security/a-to-mind-com-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/a-to-mind-com-vulnerability-disclosure.yml
- group: design
  href: https://artifacts.apis.io/a-to-mind-com/conformance/a-to-mind-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/a-to-mind-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/a-to-mind-com/llms/a-to-mind-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/a-to-mind-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/a-to-mind-com/mcp/a-to-mind-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/a-to-mind-com-mcp.yml
- group: auth
  href: https://artifacts.apis.io/a-to-mind-com/well-known/a-to-mind-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/a-to-mind-com-security.txt
- group: agent
  href: https://artifacts.apis.io/a-to-mind-com/well-known/a-to-mind-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/a-to-mind-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/a-to-mind-com/hosts/a-to-mind-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/a-to-mind-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/a-to-mind-com/vendors/a-to-mind-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/a-to-mind-com-vendors.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://a-to-mind.com/privacy/
- group: company
  title: ''
  type: Newsroom
  url: https://a-to-mind.com/news/
- group: other
  title: ''
  type: Leadership
  url: https://a-to-mind.com/team/
- group: auth
  href: https://artifacts.apis.io/a-to-mind-com/security/a-to-mind-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/a-to-mind-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/a-to-mind-com/security/a-to-mind-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/a-to-mind-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://a-to-mind.com/
- group: other
  href: https://artifacts.apis.io/a-to-mind-com/privacy/a-to-mind-com-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/a-to-mind-com-privacy-policy.yml
created: '2026-10-31'
description: Verse by A-to-Mind is an AI‑powered personal assistant platform that lets users ask for anything and get instant results – from clocks and notes to maps, weather, translations, calculations, or detailed pages on any topic. It operates without requiring an account, offering a seamless, on‑demand knowledge and productivity service.
image: https://a-to-mind.com/og.png
layout: provider
mcp_servers:
- description: Remote MCP server at a-to-mind.com.
  name: A-to-Mind MCP Server
  slug: a-to-mind-com-mcp-yml
modified: '2026-10-31'
name: A-to-Mind
nav: Providers
network: true
overview: A-to-Mind publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 5 APIs, including Discovery API, MCP API, Review API, and 2 more. Tagged areas include Artificial Intelligence, Productivity, Personal Assistant, Knowledge Base, and Automation.
plans:
- name: A-to-Mind Plans Pricing
  plan_count: 0
  slug: a-to-mind-com-plans-pricing
random_paper: 2
rate_limits:
- limit_count: 0
  name: A-to-Mind Rate Limits
  slug: a-to-mind-com-rate-limits
score:
  band: thin
  composite: 28.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.91
      facet: regulatory
      mean: 15.1
      score: 21.2
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 28.09
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 28.3
  coverage:
    artifact_dirs: 28
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 12.8
    contract_governance: 4.5
    contract_quality: 59.7
    developer_ergonomics: 0.0
    discoverability: 88.3
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 28.3
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 4
    mcp: first-party
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 21.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/a-to-mind-com/a-to-mind-com-2026-12-08T090736.png
security:
- kind: authentication
  name: A-to-Mind Authentication
  slug: a-to-mind-com-authentication
  summary_line: 0 schemes
- kind: domain-security
  name: A-to-Mind Domain Security
  slug: a-to-mind-com-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC
- kind: vulnerability-disclosure
  name: A-to-Mind Vulnerability Disclosure
  slug: a-to-mind-com-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 2
skills:
- name: get-scores
  slug: a-to-mind-com-get-scores
  url: https://artifacts.apis.io/a-to-mind-com/skills/a-to-mind-com-get-scores.md
- name: review-code
  slug: a-to-mind-com-review-code
  url: https://artifacts.apis.io/a-to-mind-com/skills/a-to-mind-com-review-code.md
slug: a-to-mind-com
tags:
- Artificial Intelligence
- Productivity
- Personal Assistant
- Knowledge Base
- Automation
website: https://a-to-mind.com/
---
