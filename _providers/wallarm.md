---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Self-serve signup
  onboarding: self-serve
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: partial
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: verified
    mcp_tool_quality: half
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: full
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 34.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 6
  human_in_the_loop: 0
  name: Wallarm Agentic Access
  operation_count: 17
  slug: wallarm-agentic-access
  summary_line: 17 operations · 6 acting
api_count: 1
apis:
- baseURL: https://us1.api.wallarm.com
  baseurl_source: declared
  description: Application and scope management
  name: Wallarm Applications API
  slug: wallarm-applications-api
- baseURL: https://us1.api.wallarm.com
  baseurl_source: declared
  description: Attack and incident data management
  name: Wallarm Attacks API
  slug: wallarm-attacks-api
- baseURL: https://us1.api.wallarm.com
  baseurl_source: declared
  description: Third-party integrations (SIEM, notifications, etc.)
  name: Wallarm Integrations API
  slug: wallarm-integrations-api
- baseURL: https://us1.api.wallarm.com
  baseurl_source: declared
  description: IP allowlist, denylist, and graylist management
  name: Wallarm IP Lists API
  slug: wallarm-ip-lists-api
- baseURL: https://us1.api.wallarm.com
  baseurl_source: declared
  description: Wallarm filter node management
  name: Wallarm Nodes API
  slug: wallarm-nodes-api
- baseURL: https://us1.api.wallarm.com
  baseurl_source: declared
  description: Security rules and virtual patch management
  name: Wallarm Rules API
  slug: wallarm-rules-api
- baseURL: https://us1.api.wallarm.com
  baseurl_source: declared
  description: Automated trigger and alert management
  name: Wallarm Triggers API
  slug: wallarm-triggers-api
- baseURL: https://us1.api.wallarm.com
  baseurl_source: declared
  description: User account and authentication management
  name: Wallarm User API
  slug: wallarm-user-api
- baseURL: https://us1.api.wallarm.com
  baseurl_source: declared
  description: Vulnerability detection and management
  name: Wallarm Vulnerabilities API
  slug: wallarm-vulnerabilities-api
artifact_total: 35
collections:
- collection_type: open
  name: Wallarm Applications API
  slug: open-wallarm-applications-api
- collection_type: open
  name: Wallarm Applications Attacks API
  slug: open-wallarm-attacks-api
- collection_type: open
  name: Wallarm Applications Integrations API
  slug: open-wallarm-integrations-api
- collection_type: open
  name: Wallarm Applications IP Lists API
  slug: open-wallarm-ip-lists-api
- collection_type: open
  name: Wallarm Applications Nodes API
  slug: open-wallarm-nodes-api
- collection_type: open
  name: Wallarm Applications Rules API
  slug: open-wallarm-rules-api
- collection_type: open
  name: Wallarm Applications Triggers API
  slug: open-wallarm-triggers-api
- collection_type: open
  name: Wallarm Applications User API
  slug: open-wallarm-user-api
- collection_type: open
  name: Wallarm Applications Vulnerabilities API
  slug: open-wallarm-vulnerabilities-api
- collection_type: open
  name: Wallarm API
  slug: open-wallarm
common:
- group: commercial
  href: https://artifacts.apis.io/wallarm/plans/wallarm-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/wallarm-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/wallarm/rate-limits/wallarm-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/wallarm-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/wallarm/finops/wallarm-finops.yml
  title: ''
  type: FinOps
  url: finops/wallarm-finops.yml
- group: other
  href: https://artifacts.apis.io/wallarm/capabilities/wallarm-capability-edges.yml
  title: Wallarm Business Capability Map
  type: CapabilityMap
  url: capabilities/wallarm-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/wallarm/agentic-access/wallarm-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/wallarm-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/wallarm/security/wallarm-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/wallarm-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/wallarm/authentication/wallarm-authentication.yml
  title: ''
  type: Authentication
  url: authentication/wallarm-authentication.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/wallarm
- group: company
  title: Wallarm - Advanced API Security
  type: Website
  url: https://www.wallarm.com/
- group: docs
  title: Wallarm Documentation
  type: Documentation
  url: https://docs.wallarm.com/
- group: docs
  title: Wallarm API Reference
  type: Reference
  url: https://docs.wallarm.com/api/overview/
- group: build
  title: Wallarm API Request Examples
  type: Examples
  url: https://docs.wallarm.com/api/request-examples/
- group: start
  title: Wallarm API Console (US)
  type: Console
  url: https://apiconsole.us1.wallarm.com/
- group: start
  title: Wallarm API Console (EU)
  type: Console
  url: https://apiconsole.eu1.wallarm.com/
- group: build
  title: Wallarm GitHub Organization
  type: GitHubOrganization
  url: https://github.com/wallarm
- group: other
  title: Wallarm API Firewall
  type: OpenSource
  url: https://github.com/wallarm/api-firewall
- group: company
  title: Wallarm Lab Blog
  type: Blog
  url: https://lab.wallarm.com/feed/
- group: build
  title: Wallarm Go SDK
  type: SDKs
  url: https://github.com/wallarm/wallarm-go
- group: other
  title: Wallarm Terraform Provider
  type: TerraformProvider
  url: https://github.com/wallarm/terraform-provider-wallarm
- group: other
  title: Wallarm Terraform AWS Module
  type: TerraformModule
  url: https://github.com/wallarm/terraform-aws-wallarm
- group: build
  title: Wallarm Kubernetes Ingress Controller
  type: SDKs
  url: https://github.com/wallarm/ingress
- group: other
  title: Wallarm Helm Charts
  type: HelmChart
  url: https://github.com/wallarm/helm-charts
- group: build
  title: GoTestWAF - WAF Security Testing Tool
  type: Tools
  url: https://github.com/wallarm/gotestwaf
- group: build
  title: Wallarm Integrations
  type: Integrations
  url: https://www.wallarm.com/product/integrations
- group: agent
  title: ''
  type: LlmsText
  url: https://docs.wallarm.com/llms.txt
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/wallarm/product-documentation
created: '2025-01-08'
description: Wallarm provides advanced API security and protection solutions for APIs, web applications, and microservices. The platform includes API discovery, real-time attack protection, vulnerability testing, and an open-source API Firewall that enforces OpenAPI specifications as a positive security model. Wallarm supports deployment on Kubernetes, cloud environments, and as an NGINX-based proxy.
examples:
- key_count: 2
  name: Wallarm Addiprule Example
  slug: wallarm-addIpRule-example
- key_count: 2
  name: Wallarm Listattacks Example
  slug: wallarm-listAttacks-example
- key_count: 2
  name: Wallarm Listvulnerabilities Example
  slug: wallarm-listVulnerabilities-example
finops:
- has_sources: false
  method: generated
  name: Wallarm Finops
  primary_unit: request
  service_category: API
  slug: wallarm-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/wallarm.png
json_schemas:
- name: Wallarm Attack
  property_count: 10
  slug: wallarm-attack
- name: Wallarm Vulnerability
  property_count: 11
  slug: wallarm-vulnerability
json_structures:
- name: Wallarm Attack Structure
  property_count: 0
  slug: wallarm-attack-structure
jsonld:
- class_count: 9
  name: Wallarm Context
  property_count: 14
  slug: wallarm-context
layout: provider
mcp_servers:
- description: Remote MCP server at mcp-docs.wallarm.com over HTTP.
  name: Wallarm MCP Server
  slug: wallarm
modified: '2026-05-19'
name: Wallarm
nav: Providers
network: true
overview: 'Wallarm publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 9 APIs, including Applications API, Attacks API, Integrations API, and 6 more. Tagged areas include API Security, Security Testing, WAF, and Cybersecurity.


  The Wallarm catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  Wallarm''s developer surface includes authentication, documentation, code examples, developer console, engineering blog, tooling, and 20 more developer resources.'
plans:
- name: Wallarm Plans Pricing
  plan_count: 3
  slug: wallarm-plans-pricing
random_paper: 32
rate_limits:
- limit_count: 5
  name: Wallarm Rate Limits
  slug: wallarm-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Wallarm — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 4
  slug: wallarm-jsonschema-spectral-rules
- authorship: unmarked
  effective_rule_count: 53
  extends:
  - spectral:oas
  name: Wallarm API Rules
  rule_count: 12
  severity_counts:
    error: 5
    hint: 0
    info: 0
    warn: 7
  slug: wallarm-rules
score:
  band: developing
  composite: 40.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.4
      facet: regulatory
      mean: 15.1
      score: 12.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 41.42
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 40.31
  coverage:
    artifact_dirs: 24
    catalog_earned: 67.0
    catalog_earned_first_party: 0.0
    catalog_gap: 48.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 27.3
    contract_quality: 74.2
    developer_ergonomics: 50.5
    discoverability: 66.7
    operational_transparency: 11.9
  previous_composite: 40.3
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 9
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 12.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/wallarm/wallarm-2026-06-20T201213.png
security:
- kind: authentication
  name: Wallarm Authentication
  slug: wallarm-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Wallarm Domain Security
  slug: wallarm-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: wallarm
tags:
- API Security
- Security Testing
- WAF
- Cybersecurity
website: https://www.wallarm.com/
---
