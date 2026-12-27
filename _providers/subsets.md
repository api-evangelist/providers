---
access_model:
  confidence: low
  gated: none
  gated_source:
  - onboarding
  label: Enterprise · Self-serve signup
  onboarding: self-serve
  pricing: enterprise
  public: false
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
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: documented
    event_surface_described: false
    idempotency: documented
    markdown_negotiation: na
    mcp_registry_listing: hosted
    mcp_server: documented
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 34.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Subsets Agentic Access
  operation_count: 2
  slug: subsets-agentic-access
  summary_line: 2 operations
api_count: 1
apis:
- description: Read-only remote MCP server (Streamable HTTP) that searches and reads the same public catalog of Subsets integration pages, customer stories and setup guides as the Public Catalog API.
  name: Subsets Public Documentation MCP
  slug: public-docs-mcp
- baseURL: https://platform.subsets.com
  baseurl_source: declared
  description: The Opendsr API from Subsets, for opendsr.
  name: Subsets Opendsr API
  slug: subsets-opendsr-api
- baseURL: https://www.subsets.com/subsets-admin/developers
  baseurl_source: declared
  description: The Resources API from Subsets, for resources.
  name: Subsets Resources API
  slug: subsets-resources-api
artifact_total: 15
common:
- group: commercial
  title: ''
  type: Pricing
  url: https://www.subsets.com/blog/pricing-experiment-matrix-for-subscriber-retention
- group: agent
  href: https://artifacts.apis.io/subsets/agentic-access/subsets-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/subsets-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/subsets/rules/subsets-rules.yml
  title: ''
  type: Spectral
  url: rules/subsets-rules.yml
- group: agent
  href: https://artifacts.apis.io/subsets/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/subsets/conventions/subsets-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/subsets-conventions.yml
- group: design
  href: https://artifacts.apis.io/subsets/conventions/subsets-conventions.yml
  title: ''
  type: Conventions
  url: conventions/subsets-conventions.yml
- group: auth
  title: ''
  type: Compliance
  url: https://trust.subsets.com/
- group: auth
  href: https://artifacts.apis.io/subsets/security/subsets-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/subsets-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/subsets/authentication/subsets-authentication.yml
  title: ''
  type: Authentication
  url: authentication/subsets-authentication.yml
- group: operate
  title: ''
  type: Deprecation
  url: https://www.subsets.com/subsets-admin/developers#api-versioning-policy
- group: design
  href: https://artifacts.apis.io/subsets/lifecycle/subsets-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/subsets-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/subsets/errors/subsets-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/subsets-problem-types.yml
- group: design
  href: https://artifacts.apis.io/subsets/conformance/subsets-conformance.yml
  title: ''
  type: Conformance
  url: conformance/subsets-conformance.yml
- group: other
  href: https://artifacts.apis.io/subsets/overlays/subsets-public-catalog-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/subsets-public-catalog-api-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/subsets/llms/subsets-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/subsets-llms.txt
- group: build
  href: https://artifacts.apis.io/subsets/mcp/subsets-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/subsets-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/subsets/mcp/subsets-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/subsets-mcp.yml
- group: agent
  href: https://artifacts.apis.io/subsets/well-known/subsets-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/subsets-well-known.yml
- group: other
  href: https://artifacts.apis.io/subsets/hosts/subsets-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/subsets-hosts.yml
- group: build
  href: https://artifacts.apis.io/subsets/integrations/subsets-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/subsets-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/subsets/vendors/subsets-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/subsets-vendors.yml
- group: auth
  href: https://artifacts.apis.io/subsets/security/subsets-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/subsets-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.subsets.com
- group: docs
  title: ''
  type: Documentation
  url: https://docs.subsets.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://www.subsets.com/subsets-admin/developers
- group: company
  title: ''
  type: Blog
  url: https://www.subsets.com/blog
- group: start
  title: ''
  type: Login
  url: https://app.subsets.com/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.subsets.com/privacy-policy
- group: build
  title: ''
  type: Integrations
  url: https://www.subsets.com/integrations
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/subsets/
- group: other
  title: ''
  type: APICatalog
  url: https://www.subsets.com/.well-known/api-catalog
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://docs.subsets.com/Data%20Compliance/OpenDSR
created: '2026-12-23'
description: Subsets is a Copenhagen-based, Y Combinator-backed AI retention automation platform for consumer subscription businesses. It trains a model on a subscriber's first-party data to predict behavioural and churn-risk audiences, runs retention experiments and analyses their results, and turns winning treatments into automations delivered through CRM, CDP and subscription platforms. Developers integrate through data connections, daily data-export feeds to cloud storage, an OpenDSR v2 erasure API for privacy requests, and a public, unauthenticated catalog API and read-only MCP server for its integration pages, setup guides and customer stories.
image: https://cdn.prod.website-files.com/64b30317605b77f6259aa80f/64e5c82eac3786b770184d37_Open%20Graph%20Image%20URL.png
json_schemas:
- name: PostApiOpendsrRequestsRequest
  property_count: 5
  slug: subsets-post-api-opendsr-requests-request
- name: PostApiOpendsrRequestsResponse
  property_count: 6
  slug: subsets-post-api-opendsr-requests-response
layout: provider
mcp_servers:
- description: Remote MCP server at www.subsets.com over streamable HTTP; 2 tools listed.
  name: Subsets MCP Server
  slug: com-subsets-public-docs
modified: '2026-12-24'
name: Subsets
nav: Providers
network: true
overview: 'Subsets publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 3 APIs, including Opendsr API, Resources API, and 1 more. Tagged areas include Company, Subscription, Retention, Churn Prediction, and Experimentation.


  The Subsets catalog on APIs.io includes 1 Spectral governance ruleset.


  Subsets'' developer surface includes pricing, authentication, documentation, engineering blog, and 28 more developer resources.'
plans:
- name: Subsets Plans Pricing
  plan_count: 0
  slug: subsets-plans-pricing
random_paper: 17
rate_limits:
- limit_count: 0
  name: Subsets Rate Limits
  slug: subsets-rate-limits
rules:
- authorship: generated
  effective_rule_count: 76
  extends:
  - spectral:oas
  name: Subsets API Rules
  rule_count: 35
  severity_counts:
    error: 33
    hint: 0
    info: 1
    warn: 1
  slug: subsets-rules
score:
  band: thin
  composite: 37.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.58
      facet: regulatory
      mean: 15.1
      score: 25.6
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 36.28
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 37.15
  coverage:
    artifact_dirs: 22
    catalog_earned: 50.5
    catalog_earned_first_party: 0.0
    catalog_gap: 64.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 40.4
    contract_governance: 31.8
    contract_quality: 32.4
    developer_ergonomics: 34.3
    discoverability: 85.0
    operational_transparency: 7.1
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 2
      marker_coverage: 66.7
      total: 3
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    - jurisdiction: US
      standard: ccpa
    jurisdictions_satisfied: 2
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 25.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Subsets Authentication
  slug: subsets-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Subsets Domain Security
  slug: subsets-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Subsets Trust Center
  slug: subsets-trust-center
  summary_line: SOC 2 Type 2, ISO 27001
skill_count: 2
skills:
- name: subsets-find-customer-story
  slug: subsets-find-customer-story
  url: https://artifacts.apis.io/subsets/skills/subsets-find-customer-story.md
- name: subsets-find-integration-guide
  slug: subsets-find-integration-guide
  url: https://artifacts.apis.io/subsets/skills/subsets-find-integration-guide.md
slug: subsets
tags:
- Company
- Subscription
- Retention
- Churn Prediction
- Experimentation
- Marketing Automation
- Privacy
- MCP
website: https://www.subsets.com
---
