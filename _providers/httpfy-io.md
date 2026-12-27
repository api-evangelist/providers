---
access_model:
  confidence: high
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
  - rate-limits
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: documented
    event_surface_described: false
    idempotency: false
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
  score: 31.5
  scored_at: '2026-12-26'
api_count: 2
apis:
- baseURL: https://httpfy.io
  baseurl_source: declared
  description: Keyed JSON REST API, versioned under /v1, for IP-address and range intelligence (CDN, cloud product and region, hosting, ISP, network owner and place), cloud/CDN range lists and their daily changes, R
  name: HTTPfy API
  slug: httpfy-api
- description: Free remote MCP server (Streamable HTTP, no authentication) exposing DNS, email-authentication, TLS certificate, HTTP and security-header, WHOIS, IP/ASN/geolocation, reverse DNS, blocklist, ping, trac
  name: HTTPfy MCP Server
  slug: httpfy-mcp
artifact_total: 16
common:
- group: operate
  href: https://artifacts.apis.io/httpfy-io/rate-limits/httpfy-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/httpfy-io-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/httpfy-io/plans/httpfy-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/httpfy-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/httpfy-io/rules/httpfy-io-rules.yml
  title: ''
  type: Spectral
  url: rules/httpfy-io-rules.yml
- group: design
  href: https://artifacts.apis.io/httpfy-io/json-ld/httpfy-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/httpfy-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/httpfy-io/vocabulary/httpfy-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/httpfy-io-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/httpfy-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/httpfy-io/data-model/httpfy-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/httpfy-io-data-model.yml
- group: design
  href: https://artifacts.apis.io/httpfy-io/conventions/httpfy-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/httpfy-io-conventions.yml
- group: auth
  href: https://artifacts.apis.io/httpfy-io/authentication/httpfy-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/httpfy-io-authentication.yml
- group: design
  href: https://artifacts.apis.io/httpfy-io/lifecycle/httpfy-io-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/httpfy-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/httpfy-io/errors/httpfy-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/httpfy-io-problem-types.yml
- group: design
  href: https://artifacts.apis.io/httpfy-io/conformance/httpfy-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/httpfy-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/httpfy-io/llms/httpfy-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/httpfy-io-llms.txt
- group: build
  href: https://artifacts.apis.io/httpfy-io/mcp/httpfy-io-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/httpfy-io-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/httpfy-io/mcp/httpfy-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/httpfy-io-mcp.yml
- group: agent
  href: https://artifacts.apis.io/httpfy-io/well-known/httpfy-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/httpfy-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/httpfy-io/hosts/httpfy-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/httpfy-io-hosts.yml
- group: other
  href: https://artifacts.apis.io/httpfy-io/vendors/httpfy-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/httpfy-io-vendors.yml
- group: company
  title: ''
  type: Website
  url: https://httpfy.io/
- group: auth
  href: https://artifacts.apis.io/httpfy-io/security/httpfy-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/httpfy-io-domain-security.yml
- group: docs
  title: ''
  type: Documentation
  url: https://httpfy.io/api
- group: docs
  title: ''
  type: APIReference
  url: https://httpfy.io/api
- group: start
  title: ''
  type: GettingStarted
  url: https://httpfy.io/agents
- group: company
  title: ''
  type: Blog
  url: https://httpfy.io/blog/
- group: operate
  title: ''
  type: Support
  url: https://httpfy.io/contact
- group: company
  title: ''
  type: About
  url: https://httpfy.io/about
- group: build
  title: ''
  type: GitHubRepository
  url: https://github.com/cloudaidnet/httpfy.io
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/cloudaidnet
- group: start
  title: ''
  type: SignUp
  url: https://httpfy.io/account/signup
- group: commercial
  title: ''
  type: TermsOfService
  url: https://httpfy.io/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://httpfy.io/privacy-policy
- group: commercial
  title: ''
  type: Pricing
  url: https://httpfy.io/api
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://httpfy.io/privacy-policy
coverage:
  detail: the company publishes developer documentation but serves no machine-readable contract from it
  evidence:
  - status: null
    url: https://httpfy.io/mcp
  - status: 200
    url: https://httpfy.io/
  - status: null
    url: httpfy.io
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-25'
description: HTTPfy (httpfy.io) is a free online toolbox for DevOps engineers and admins, operated by CloudAid Inc. of Ontario, Canada. It offers DNS, email-authentication (SPF, DKIM, DMARC, BIMI, MTA-STS), TLS certificate and post-quantum checks, HTTP and security-header grading, domain WHOIS and expiry, IP geolocation, IP/ASN intelligence, reverse DNS, blocklist, ping, traceroute and port checks. The tools are exposed to AI agents through a free, unauthenticated remote MCP server at https://httpfy.io/mcp, and as a keyed, credit-metered REST API under https://httpfy.io/v1 that adds IP and range intelligence (which CDN, cloud product, region, hosting company or ISP runs an address).
image: https://httpfy.io/static/logo_100.png?v=51e1dc5897
json_schemas:
- name: GetAgentsHttpfyNetworkChecksSkillMdResponse
  property_count: 1
  slug: httpfy-io-get-agents-httpfy-network-checks-skill-md-response
- name: GetV1IpResponse
  property_count: 8
  slug: httpfy-io-get-v1-ip-response
- name: PostV1FeedbackPlaceRequest
  property_count: 3
  slug: httpfy-io-post-v1-feedback-place-request
- name: PostV1IpBatchRequest
  property_count: 1
  slug: httpfy-io-post-v1-ip-batch-request
- name: PostV1IpBatchResponse
  property_count: 2
  slug: httpfy-io-post-v1-ip-batch-response
- name: PostV1RangeBatchRequest
  property_count: 1
  slug: httpfy-io-post-v1-range-batch-request
jsonld:
- class_count: 7
  name: Httpfy Io Context
  property_count: 14
  slug: httpfy-io-context
layout: provider
mcp_servers:
- description: Remote MCP server at httpfy.io; 30 tools listed.
  name: HTTPfy MCP Server
  slug: httpfy
modified: '2026-12-25'
name: HTTPfy
nav: Providers
network: true
overview: 'HTTPfy is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, DNS, Network Diagnostics, Email Authentication, and TLS.


  The HTTPfy catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  HTTPfy''s developer surface includes authentication, documentation, API reference, getting-started guide, engineering blog, support, signup flow, and 26 more developer resources.'
plans:
- name: HTTPfy Plans Pricing
  plan_count: 5
  slug: httpfy-io-plans-pricing
random_paper: 12
rate_limits:
- limit_count: 5
  name: HTTPfy Rate Limits
  slug: httpfy-io-rate-limits
rules:
- authorship: generated
  effective_rule_count: 85
  extends:
  - spectral:oas
  name: HTTPfy API Rules
  rule_count: 44
  severity_counts:
    error: 40
    hint: 0
    info: 1
    warn: 3
  slug: httpfy-io-rules
score:
  band: developing
  composite: 47.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.43
      facet: regulatory
      mean: 15.1
      score: 24.6
      weight: 0.15
    base: 45.73
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 47.16
  coverage:
    artifact_dirs: 24
    catalog_earned: 86.8
    catalog_earned_first_party: 24.0
    catalog_gap: 28.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 28.9
    developer_ergonomics: 53.5
    discoverability: 85.0
    operational_transparency: 33.3
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: first-party
    skills: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 24.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: HTTPfy Authentication
  slug: httpfy-io-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: HTTPfy Domain Security
  slug: httpfy-io-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
skill_count: 1
skills:
- name: httpfy-network-checks
  slug: httpfy-io-network-checks
  url: https://artifacts.apis.io/httpfy-io/skills/httpfy-io-network-checks.md
slug: httpfy-io
tags:
- Company
- DNS
- Network Diagnostics
- Email Authentication
- TLS
- IP Intelligence
- WHOIS
- MCP
- DevOps
- Security
website: https://httpfy.io/
---
