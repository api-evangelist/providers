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
  - sandbox
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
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
    openapi_examples: verified
    operation_distinctiveness: false
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 27.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 2
  human_in_the_loop: 1
  name: ogenalabs-com Agentic Access
  operation_count: 4
  slug: ogenalabs-com-agentic-access
  summary_line: 4 operations · 2 acting · 1 human-in-the-loop
api_count: 1
apis:
- description: Token risk x402
  name: token-risk
  slug: token-risk
- description: gate402
  name: gate402
  slug: gate402
- description: signals.edge
  name: signals.edge
  slug: signals-edge
- baseURL: https://api.ogenalabs.com/api/token-risk
  baseurl_source: declared
  description: Live paid endpoints.
  name: ogenalabs-com Token Risk API
  slug: ogenalabs-com-token-risk-api
artifact_total: 14
common:
- group: design
  href: https://artifacts.apis.io/ogenalabs-com/conformance/ogenalabs-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/ogenalabs-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/ogenalabs-com/llms/ogenalabs-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/ogenalabs-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/ogenalabs-com/well-known/ogenalabs-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/ogenalabs-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/ogenalabs-com/hosts/ogenalabs-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/ogenalabs-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/ogenalabs-com/vendors/ogenalabs-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/ogenalabs-com-vendors.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://ogenalabs.com/status
- group: start
  title: ''
  type: Sandbox
  url: https://api.ogenalabs.com/api/gate402/v1/sandbox/simulate
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://ogenalabs.com/blog/privacy-preserving-blockchain
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/OgenaLabs
- group: start
  title: ''
  type: GettingStarted
  url: https://ogenalabs.com/docs/quickstart
- group: docs
  title: ''
  type: APIReference
  url: https://ogenalabs.com/llms.txt
- group: auth
  href: https://artifacts.apis.io/ogenalabs-com/security/ogenalabs-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ogenalabs-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://ogenalabs.com/
- group: docs
  title: ''
  type: Documentation
  url: https://ogenalabs.com/docs
- group: company
  title: ''
  type: Blog
  url: https://ogenalabs.com/blog
- group: operate
  title: ''
  type: Support
  url: https://ogenalabs.com/contact
created: '2026-10-29'
description: Ogenalabs provides automation solutions for AI agents, focusing on blockchain and AI security research. Their platform offers tools to streamline AI agent workflows, integrate secure blockchain technologies, and enhance AI-driven automation. The company emphasizes a mission-driven approach, combining cutting‑edge research with practical product offerings to empower developers and enterprises in building trustworthy AI systems.
image: https://ogenalabs.com/og.png
jsonld:
- class_count: 2
  name: Ogenalabs Com Context
  property_count: 5
  slug: ogenalabs-com-context
layout: provider
modified: '2026-10-29'
name: ogenalabs-com
nav: Providers
network: true
overview: 'ogenalabs-com publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 4 APIs, including Token Risk API, and 3 more. Tagged areas include Artificial Intelligence, Automation, Blockchain, Security, and Platform.


  The ogenalabs-com catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  ogenalabs-com''s developer surface includes sandbox, getting-started guide, API reference, documentation, engineering blog, support, and 10 more developer resources.'
plans:
- name: ogenalabs-com Plans Pricing
  plan_count: 0
  slug: ogenalabs-com-plans-pricing
random_paper: 24
rate_limits:
- limit_count: 0
  name: ogenalabs-com Rate Limits
  slug: ogenalabs-com-rate-limits
rules:
- authorship: generated
  effective_rule_count: 52
  extends:
  - spectral:oas
  name: ogenalabs-com API Rules
  rule_count: 11
  severity_counts:
    error: 9
    hint: 0
    info: 1
    warn: 1
  slug: ogenalabs-com-rules
score:
  band: thin
  composite: 29.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.37
      facet: regulatory
      mean: 15.1
      score: 6.0
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 31.34
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 29.27
  coverage:
    artifact_dirs: 26
    catalog_earned: 46.5
    catalog_earned_first_party: 0.0
    catalog_gap: 68.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 4.3
    contract_governance: 18.2
    contract_quality: 61.0
    developer_ergonomics: 20.9
    discoverability: 73.2
    operational_transparency: 11.9
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 29.3
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 1
    mcp: derived
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 6.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/ogenalabs-com/ogenalabs-com-2026-11-03T140506.png
security:
- kind: authentication
  name: ogenalabs-com Authentication
  slug: ogenalabs-com-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: ogenalabs-com Domain Security
  slug: ogenalabs-com-domain-security
  summary_line: TLSv1.3 · DMARC
skill_count: 3
skills:
- name: gate402
  slug: ogenalabs-com-gate402
  url: https://artifacts.apis.io/ogenalabs-com/skills/ogenalabs-com-gate402.md
- name: signals-edge
  slug: ogenalabs-com-signals-edge
  url: https://artifacts.apis.io/ogenalabs-com/skills/ogenalabs-com-signals-edge.md
- name: token-risk
  slug: ogenalabs-com-token-risk
  url: https://artifacts.apis.io/ogenalabs-com/skills/ogenalabs-com-token-risk.md
slug: ogenalabs-com
tags:
- Artificial Intelligence
- Automation
- Blockchain
- Security
- Platform
website: https://ogenalabs.com/
---
