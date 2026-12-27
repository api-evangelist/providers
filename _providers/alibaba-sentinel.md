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
    agent_skills: partial
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: false
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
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
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 18.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 5
  human_in_the_loop: 0
  name: Alibaba Sentinel Agentic Access
  operation_count: 9
  slug: alibaba-sentinel-agentic-access
  summary_line: 9 operations · 5 acting
api_count: 1
apis:
- baseURL: https://localhost:8080
  baseurl_source: declared
  description: The Authority Rules API from Alibaba Sentinel — 1 operation(s) for authority rules.
  name: Alibaba Sentinel Authority Rules API
  slug: alibaba-sentinel-authority-rules-api
- baseURL: https://localhost:8080
  baseurl_source: declared
  description: The Degrade Rules API from Alibaba Sentinel — 2 operation(s) for degrade rules.
  name: Alibaba Sentinel Degrade Rules API
  slug: alibaba-sentinel-degrade-rules-api
- baseURL: https://localhost:8080
  baseurl_source: declared
  description: The Flow Rules API from Alibaba Sentinel — 2 operation(s) for flow rules.
  name: Alibaba Sentinel Flow Rules API
  slug: alibaba-sentinel-flow-rules-api
- baseURL: https://localhost:8080
  baseurl_source: declared
  description: The System Rules API from Alibaba Sentinel — 1 operation(s) for system rules.
  name: Alibaba Sentinel System Rules API
  slug: alibaba-sentinel-system-rules-api
artifact_total: 13
collections:
- collection_type: open
  name: Alibaba Sentinel Dashboard Authority Rules API
  slug: open-alibaba-sentinel-authority-rules-api
- collection_type: open
  name: Alibaba Sentinel Dashboard Authority Rules Degrade Rules API
  slug: open-alibaba-sentinel-degrade-rules-api
- collection_type: open
  name: Alibaba Sentinel Dashboard Authority Rules Flow Rules API
  slug: open-alibaba-sentinel-flow-rules-api
- collection_type: open
  name: Alibaba Sentinel Dashboard Authority Rules System Rules API
  slug: open-alibaba-sentinel-system-rules-api
common:
- group: agent
  href: https://artifacts.apis.io/alibaba-sentinel/mcp/alibaba-sentinel-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/alibaba-sentinel-mcp.yml
- group: other
  href: https://artifacts.apis.io/alibaba-sentinel/overlays/alibaba-sentinel-sentinel-dashboard-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/alibaba-sentinel-sentinel-dashboard-api-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/alibaba-sentinel/agentic-access/alibaba-sentinel-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/alibaba-sentinel-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/alibaba-sentinel/security/alibaba-sentinel-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/alibaba-sentinel-domain-security.yml
- group: build
  href: https://artifacts.apis.io/alibaba-sentinel/packages/alibaba-sentinel-packages.yml
  title: ''
  type: Packages
  url: packages/alibaba-sentinel-packages.yml
- group: agent
  href: https://artifacts.apis.io/alibaba-sentinel/well-known/alibaba-sentinel-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/alibaba-sentinel-well-known.yml
- group: agent
  href: https://artifacts.apis.io/alibaba-sentinel/llms/alibaba-sentinel-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/alibaba-sentinel-llms.txt
- group: company
  title: ''
  type: Website
  url: https://sentinelguard.io/
- group: docs
  title: ''
  type: Documentation
  url: https://sentinelguard.io/en-us/docs/introduction.html
- group: start
  title: ''
  type: GettingStarted
  url: https://github.com/alibaba/Sentinel/wiki/How-to-Use
- group: build
  title: ''
  type: GitHub
  url: https://github.com/alibaba/Sentinel
- group: build
  title: ''
  type: GitHub
  url: https://github.com/alibaba/sentinel-golang
- group: build
  title: ''
  type: GitHub
  url: https://github.com/alibaba
- group: other
  title: ''
  type: Wiki
  url: https://github.com/alibaba/Sentinel/wiki
- group: operate
  title: ''
  type: Issues
  url: https://github.com/alibaba/Sentinel/issues
- group: operate
  title: ''
  type: Releases
  url: https://github.com/alibaba/Sentinel/releases
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/alibaba/open-code-review
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/alibaba/nacos
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/alibaba/skill-up
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/alibaba/atrex-kernel-agent
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/alibaba/arthas
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/alibaba/page-agent
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/alibaba/spring-ai-alibaba
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/alibaba/UnifiedModel
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/alibaba/loongsuite-pilot
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/alibaba/qz-browser-agent
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/alibaba/neug
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/alibaba/open-guardrail
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/alibaba/webmcp-nexus
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/alibaba/obz-cli
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/alibaba/tron-one-agent
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/alibaba/MNN
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/alibaba/lumenx
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/alibaba/rtp-llm
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/alibaba/tair-kvcache
created: '2026-03-26'
description: Alibaba Sentinel is a powerful open source flow control component enabling reliability, resilience, and monitoring for microservices. Originally developed by Alibaba and used in production at Alibaba for over 10 years, Sentinel provides flow control, traffic shaping, concurrency limiting, circuit breaking, and system adaptive overload protection. The project is written primarily in Java with a Go implementation (sentinel-golang) also available. Sentinel integrates with major frameworks including Spring Cloud, Dubbo, gRPC, Apache RocketMQ, and Servlet. It provides a real-time monitoring dashboard for visualizing metrics and configuring rules dynamically. The project is hosted on GitHub under the Alibaba organization and is widely adopted in cloud-native microservice architectures.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/alibaba-sentinel.png
json_schemas:
- name: Alibaba Sentinel Degrade Rule
  property_count: 0
  slug: degrade-rule
- name: Alibaba Sentinel Flow Rule
  property_count: 0
  slug: flow-rule
layout: provider
modified: '2026-06-20'
name: Alibaba Sentinel
nav: Providers
network: true
overview: 'Alibaba Sentinel publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 4 APIs, including Authority Rules API, Degrade Rules API, Flow Rules API, and 1 more. Tagged areas include Alibaba, Circuit Breaker, Flow Control, Java, and Microservices.


  The Alibaba Sentinel catalog on APIs.io includes 1 Spectral governance ruleset.


  Alibaba Sentinel''s developer surface includes documentation, getting-started guide, GitHub presence, and 32 more developer resources.'
random_paper: 11
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Alibaba Sentinel — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: alibaba-sentinel-jsonschema-spectral-rules
score:
  band: emerging
  composite: 24.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.58
      facet: regulatory
      mean: 15.1
      score: 4.6
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 26.52
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 24.24
  coverage:
    artifact_dirs: 18
    catalog_earned: 44.3
    catalog_earned_first_party: 0.0
    catalog_gap: 70.8
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 14.4
    contract_quality: 44.7
    developer_ergonomics: 27.2
    discoverability: 57.1
    operational_transparency: 19.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - greater-china
  previous_composite: 24.2
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 4
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 4.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/alibaba-sentinel/alibaba-sentinel-2026-07-25T195610.png
security:
- kind: domain-security
  name: Alibaba Sentinel Domain Security
  slug: alibaba-sentinel-domain-security
  summary_line: TLSv1.2
slug: alibaba-sentinel
tags:
- Alibaba
- Circuit Breaker
- Flow Control
- Java
- Microservices
- Rate Limiting
- Resilience
- Traffic Shaping
- Open Source
- Cloud-Native
- Spring Cloud
website: https://sentinelguard.io/
---
