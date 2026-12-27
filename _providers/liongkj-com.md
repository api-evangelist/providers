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
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: verified
    agentic_access: derived
    agentic_commerce: false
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
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 35.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 1
  human_in_the_loop: 0
  name: Khai Jiet Liong Agentic Access
  operation_count: 1
  slug: liongkj-com-agentic-access
  summary_line: 1 operation · 1 acting
api_count: 1
apis:
- baseURL: https://aeo.liongkj.com
  baseurl_source: declared
  description: The Scan API from Khai Jiet Liong — 1 operation(s) for scan.
  name: Khai Jiet Liong Scan API
  slug: liongkj-com-scan-api
artifact_total: 4
common:
- group: agent
  href: https://artifacts.apis.io/liongkj-com/agentic-access/liongkj-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/liongkj-com-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/liongkj-com/rules/liongkj-com-rules.yml
  title: ''
  type: Spectral
  url: rules/liongkj-com-rules.yml
- group: design
  href: https://artifacts.apis.io/liongkj-com/errors/liongkj-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/liongkj-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/liongkj-com/conformance/liongkj-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/liongkj-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/liongkj-com/well-known/liongkj-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/liongkj-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/liongkj-com/hosts/liongkj-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/liongkj-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/liongkj-com/vendors/liongkj-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/liongkj-com-vendors.yml
- group: auth
  href: https://artifacts.apis.io/liongkj-com/security/liongkj-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/liongkj-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://liongkj.com/
- group: company
  title: ''
  type: Blog
  url: https://liongkj.com/blog/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/liongkj
- group: company
  title: ''
  type: Twitter
  url: https://twitter.com/fantasticbabii
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/liongkj/skills
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/liongkj/bb-plugins
created: '2026-11-17'
description: Khai Jiet Liong is an AI Engineer and founder of a personal portfolio site at liongkj.com. The site showcases his work in AI, serverless architectures, LLM integration, and various projects such as Wawa, Residays, PromptShelf, and SolarWarden. It includes a blog, technical writings, travel logs, and thoughts, reflecting a blend of professional engineering and personal interests. The site also offers services to help businesses integrate their systems with AI models like ChatGPT and Claude, providing custom MCP servers on Cloudflare infrastructure.
image: https://liongkj.com/_astro/photo.Bbjb9PDP_Z1YB06N.jpg
layout: provider
modified: '2026-11-17'
name: Khai Jiet Liong
nav: Providers
network: true
overview: 'Khai Jiet Liong publishes 1 API contract indexed on the [APIs.io](https://apis.io/) network: Scan API. Tagged areas include Company, Artificial Intelligence, Engineer, Portfolio, and Serverless.


  The Khai Jiet Liong catalog on APIs.io includes 1 Spectral governance ruleset.


  Khai Jiet Liong''s developer surface includes engineering blog and 13 more developer resources.'
random_paper: 34
rules:
- authorship: generated
  effective_rule_count: 67
  extends:
  - spectral:oas
  name: Khai Jiet Liong API Rules
  rule_count: 26
  severity_counts:
    error: 24
    hint: 0
    info: 1
    warn: 1
  slug: liongkj-com-rules
score:
  band: emerging
  composite: 22.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.69
      facet: regulatory
      mean: 15.1
      score: 10.5
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 23.88
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 22.49
  coverage:
    artifact_dirs: 15
    catalog_earned: 41.5
    catalog_earned_first_party: 0.0
    catalog_gap: 73.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 18.2
    contract_quality: 46.7
    developer_ergonomics: 8.6
    discoverability: 76.8
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 22.5
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 1
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/liongkj-com/liongkj-com-2026-12-08T224924.png
security:
- kind: domain-security
  name: Khai Jiet Liong Domain Security
  slug: liongkj-com-domain-security
  summary_line: TLSv1.3
slug: liongkj-com
tags:
- Company
- Artificial Intelligence
- Engineer
- Portfolio
- Serverless
- LLM
website: https://liongkj.com/
---
