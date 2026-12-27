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
    error_semantics: derived
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 25.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 18
  human_in_the_loop: 1
  name: SafeLine Agentic Access
  operation_count: 30
  slug: safeline-agentic-access
  summary_line: 30 operations · 18 acting · 1 human-in-the-loop
api_count: 1
apis:
- description: 'SafeLine provides two MCP (Model Context Protocol) Server implementations for AI-assisted WAF management: a Python MCP Server for tool-based API management and a Go MCP Server for high-performance man'
  name: SafeLine MCP Server
  slug: mcp-server
- baseURL_template: https://{host}:9443
  baseurl_source: spec_template
  description: Access control list rules for blocking and allowing traffic
  name: SafeLine ACL Rules API
  slug: safeline-acl-rules-api
- baseURL: https://waf.chaitin.com:9443
  baseurl_source: declared
  description: Login and session management
  name: SafeLine Authentication API
  slug: safeline-authentication-api
- baseURL_template: https://{host}:9443
  baseurl_source: spec_template
  description: Security report generation and retrieval
  name: SafeLine Reports API
  slug: safeline-reports-api
- baseURL_template: https://{host}:9443
  baseurl_source: spec_template
  description: Security policy and rule group management
  name: SafeLine Security Policies API
  slug: safeline-security-policies-api
- baseURL_template: https://{host}:9443
  baseurl_source: spec_template
  description: SSL/TLS certificate management
  name: SafeLine SSL Certificates API
  slug: safeline-ssl-certificates-api
- baseURL_template: https://{host}:9443
  baseurl_source: spec_template
  description: System configuration and administration
  name: SafeLine System API
  slug: safeline-system-api
- baseURL_template: https://{host}:9443
  baseurl_source: spec_template
  description: User account and permission management
  name: SafeLine Users API
  slug: safeline-users-api
- baseURL_template: https://{host}:9443
  baseurl_source: spec_template
  description: Protected website (application) management
  name: SafeLine Websites API
  slug: safeline-websites-api
artifact_total: 68
collections:
- collection_type: open
  name: SafeLine Management ACL Rules API
  slug: open-safeline-acl-rules-api
- collection_type: open
  name: SafeLine Management ACL Rules Authentication API
  slug: open-safeline-authentication-api
- collection_type: open
  name: SafeLine Management API
  slug: open-safeline-management
- collection_type: open
  name: SafeLine Management ACL Rules Reports API
  slug: open-safeline-reports-api
- collection_type: open
  name: SafeLine Management ACL Rules Security Policies API
  slug: open-safeline-security-policies-api
- collection_type: open
  name: SafeLine Management ACL Rules SSL Certificates API
  slug: open-safeline-ssl-certificates-api
- collection_type: open
  name: SafeLine Management ACL Rules System API
  slug: open-safeline-system-api
- collection_type: open
  name: SafeLine Management ACL Rules Users API
  slug: open-safeline-users-api
- collection_type: open
  name: SafeLine Management ACL Rules Websites API
  slug: open-safeline-websites-api
common:
- group: design
  href: https://artifacts.apis.io/safeline/rules/safeline-rules.yml
  title: ''
  type: Spectral
  url: rules/safeline-rules.yml
- group: design
  href: https://artifacts.apis.io/safeline/rules/safeline-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/safeline-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/safeline/json-ld/safeline-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/safeline-context.jsonld
- group: agent
  href: https://artifacts.apis.io/safeline/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/safeline/data-model/safeline-data-model.yml
  title: ''
  type: DataModel
  url: data-model/safeline-data-model.yml
- group: design
  href: https://artifacts.apis.io/safeline/errors/safeline-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/safeline-problem-types.yml
- group: design
  href: https://artifacts.apis.io/safeline/conformance/safeline-conformance.yml
  title: ''
  type: Conformance
  url: conformance/safeline-conformance.yml
- group: agent
  href: https://artifacts.apis.io/safeline/llms/safeline-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/safeline-llms.txt
- group: other
  href: https://artifacts.apis.io/safeline/hosts/safeline-hosts.yml
  title: ''
  type: Hosts
  url: hosts/safeline-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://cyberserval.tech/terms-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://cyberserval.tech/privacy-policy
- group: start
  title: ''
  type: Login
  url: https://cyberserval.tech/sign-in
- group: company
  title: ''
  type: Blog
  url: https://cyberserval.tech/blog
- group: commercial
  href: https://artifacts.apis.io/safeline/plans/safeline-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/safeline-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/safeline/rate-limits/safeline-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/safeline-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/safeline/finops/safeline-finops.yml
  title: ''
  type: FinOps
  url: finops/safeline-finops.yml
- group: other
  href: https://artifacts.apis.io/safeline/capabilities/safeline-capability-edges.yml
  title: SafeLine Business Capability Map
  type: CapabilityMap
  url: capabilities/safeline-capability-edges.yml
- group: operate
  title: ''
  type: IssueTracker
  url: https://github.com/chaitin/SafeLine/issues
- group: operate
  title: ''
  type: Releases
  url: https://github.com/chaitin/SafeLine/releases
- group: commercial
  title: GPL-3.0
  type: License
  url: https://github.com/chaitin/SafeLine/blob/main/LICENSE
- group: agent
  href: https://artifacts.apis.io/safeline/agentic-access/safeline-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/safeline-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/safeline/security/safeline-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/safeline-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/safeline/authentication/safeline-authentication.yml
  title: ''
  type: Authentication
  url: authentication/safeline-authentication.yml
- group: docs
  title: ''
  type: Documentation
  url: https://docs.waf.chaitin.com/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/chaitin/SafeLine
- group: start
  title: ''
  type: Demo
  url: https://demo.waf.chaitin.com/
- group: docs
  href: https://artifacts.apis.io/safeline/openapi/_original/safeline-management-openapi.yml
  title: ''
  type: OpenAPI
  url: openapi/_original/safeline-management-openapi.yml
- group: design
  href: https://artifacts.apis.io/safeline/rules/safeline-rules.yml
  title: ''
  type: SpectralRules
  url: rules/safeline-rules.yml
- group: docs
  href: https://artifacts.apis.io/safeline/json-schema/safeline-website-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/safeline-website-schema.json
- group: docs
  href: https://artifacts.apis.io/safeline/json-schema/safeline-acl-rule-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/safeline-acl-rule-schema.json
- group: design
  href: https://artifacts.apis.io/safeline/json-structure/safeline-website-structure.json
  title: ''
  type: JSONStructure
  url: json-structure/safeline-website-structure.json
- group: design
  href: https://artifacts.apis.io/safeline/json-structure/safeline-acl-rule-structure.json
  title: ''
  type: JSONStructure
  url: json-structure/safeline-acl-rule-structure.json
- group: design
  href: https://artifacts.apis.io/safeline/json-ld/safeline-context.jsonld
  title: ''
  type: JSONLDContext
  url: json-ld/safeline-context.jsonld
- group: design
  href: https://artifacts.apis.io/safeline/vocabulary/safeline-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/safeline-vocabulary.yml
- group: company
  title: ''
  type: Website
  url: https://waf.chaitin.com/
created: '2026-03-27'
description: SafeLine is an open-source self-hosted Web Application Firewall (WAF) and reverse proxy developed by Chaitin Technology that protects web applications and APIs from attacks including SQL injection, XSS, code injection, OS command injection, SSRF, path traversal, and RCE. With over 180,000 installations protecting more than 1 million websites, SafeLine handles over 30 billion HTTP requests daily. It provides rate limiting, anti-bot defenses, dynamic code protection, and integrates with API gateways including Apache APISIX and Kong. SafeLine exposes a management API on port 9443 and supports MCP server implementations for AI-assisted management.
examples:
- key_count: 2
  name: SafeLine Create Acl Rule Example
  slug: safeline-create-acl-rule-example
- key_count: 2
  name: SafeLine Get Acl Execution Logs Example
  slug: safeline-get-acl-execution-logs-example
- key_count: 2
  name: SafeLine List Websites Example
  slug: safeline-list-websites-example
finops:
- has_sources: false
  method: generated
  name: SafeLine Finops
  primary_unit: request
  service_category: API
  slug: safeline-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/safeline.png
json_schemas:
- name: AclRuleListResponse
  property_count: 3
  slug: safeline-acl-rule-list-response
- name: SafeLine ACL Rule
  property_count: 6
  slug: safeline-acl-rule
- name: ApiTokenListResponse
  property_count: 3
  slug: safeline-api-token-list-response
- name: CertificateListResponse
  property_count: 3
  slug: safeline-certificate-list-response
- name: CertificateResponse
  property_count: 3
  slug: safeline-certificate-response
- name: CreateAclRuleRequest
  property_count: 4
  slug: safeline-create-acl-rule-request
- name: CreateApiTokenResponse
  property_count: 3
  slug: safeline-create-api-token-response
- name: CreatePolicyGroupRequest
  property_count: 2
  slug: safeline-create-policy-group-request
- name: CreateUserRequest
  property_count: 4
  slug: safeline-create-user-request
- name: CreateWebsiteRequest
  property_count: 6
  slug: safeline-create-website-request
- name: GenerateReportRequest
  property_count: 3
  slug: safeline-generate-report-request
- name: LicenseResponse
  property_count: 3
  slug: safeline-license-response
- name: LogListResponse
  property_count: 3
  slug: safeline-log-list-response
- name: LoginRequest
  property_count: 3
  slug: safeline-login-request
- name: LoginResponse
  property_count: 3
  slug: safeline-login-response
- name: NodeInfoResponse
  property_count: 3
  slug: safeline-node-info-response
- name: PolicyGroupListResponse
  property_count: 3
  slug: safeline-policy-group-list-response
- name: PolicyGroupResponse
  property_count: 3
  slug: safeline-policy-group-response
- name: PolicyRuleListResponse
  property_count: 3
  slug: safeline-policy-rule-list-response
- name: ReportListResponse
  property_count: 3
  slug: safeline-report-list-response
- name: SuccessResponse
  property_count: 3
  slug: safeline-success-response
- name: UpdateAclRuleRequest
  property_count: 4
  slug: safeline-update-acl-rule-request
- name: UpdateUserRequest
  property_count: 4
  slug: safeline-update-user-request
- name: UpdateWebsiteRequest
  property_count: 7
  slug: safeline-update-website-request
- name: UserListResponse
  property_count: 3
  slug: safeline-user-list-response
- name: UserResponse
  property_count: 3
  slug: safeline-user-response
- name: WebsiteListResponse
  property_count: 3
  slug: safeline-website-list-response
- name: WebsiteResponse
  property_count: 3
  slug: safeline-website-response
- name: SafeLine Protected Website
  property_count: 9
  slug: safeline-website
- name: WhitelistRequest
  property_count: 2
  slug: safeline-whitelist-request
- name: WhitelistResponse
  property_count: 3
  slug: safeline-whitelist-response
json_structures:
- name: SafeLine Acl Rule Structure
  property_count: 0
  slug: safeline-acl-rule-structure
- name: SafeLine Website Structure
  property_count: 0
  slug: safeline-website-structure
jsonld:
- class_count: 26
  name: Safeline Context
  property_count: 0
  slug: safeline-context
layout: provider
modified: '2026-05-19'
name: SafeLine
nav: Providers
network: true
overview: 'SafeLine publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 9 APIs, including ACL Rules API, Authentication API, Reports API, and 6 more. Tagged areas include Proxy, WAF, Security, Open Source, and Reverse Proxy.


  The SafeLine catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  SafeLine''s developer surface includes engineering blog, authentication, documentation, and 32 more developer resources.'
plans:
- name: SafeLine Plans Pricing
  plan_count: 3
  slug: safeline-plans-pricing
random_paper: 39
rate_limits:
- limit_count: 5
  name: SafeLine Rate Limits
  slug: safeline-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: SafeLine — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 4
  slug: safeline-jsonschema-spectral-rules
- authorship: unmarked
  effective_rule_count: 49
  extends:
  - spectral:oas
  name: SafeLine API Rules
  rule_count: 8
  severity_counts:
    error: 2
    hint: 0
    info: 3
    warn: 3
  slug: safeline-rules
score:
  band: developing
  composite: 40.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.79
      facet: regulatory
      mean: 15.1
      score: 20.4
      weight: 0.15
    - against: base
      contribution: -1.72
      facet: open_source
      score: 25.0
      weight: 0.1
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 42.18
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 40.55
  coverage:
    artifact_dirs: 32
    catalog_earned: 64.0
    catalog_earned_first_party: 0.0
    catalog_gap: 51.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.1
  facets:
    access_clarity: 34.0
    contract_governance: 31.8
    contract_quality: 69.8
    developer_ergonomics: 25.0
    discoverability: 57.1
    operational_transparency: 26.2
  open_source:
    applies: true
    score: 25.0
  previous_composite: 40.5
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 8
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 20.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/safeline/safeline-2026-06-20T193323.png
security:
- kind: authentication
  name: SafeLine Authentication
  slug: safeline-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: SafeLine Domain Security
  slug: safeline-domain-security
  summary_line: TLSv1.3 · DMARC
skill_count: 5
skills:
- name: safeline-create-and-enable-website
  slug: safeline-create-and-enable-website
  url: https://artifacts.apis.io/safeline/skills/safeline-create-and-enable-website.md
- name: safeline-create-and-list-policy-groups
  slug: safeline-create-and-list-policy-groups
  url: https://artifacts.apis.io/safeline/skills/safeline-create-and-list-policy-groups.md
- name: safeline-generate-and-fetch-report
  slug: safeline-generate-and-fetch-report
  url: https://artifacts.apis.io/safeline/skills/safeline-generate-and-fetch-report.md
- name: safeline-manage-acl-rules
  slug: safeline-manage-acl-rules
  url: https://artifacts.apis.io/safeline/skills/safeline-manage-acl-rules.md
- name: safeline-manage-users
  slug: safeline-manage-users
  url: https://artifacts.apis.io/safeline/skills/safeline-manage-users.md
slug: safeline
tags:
- Proxy
- WAF
- Security
- Open Source
- Reverse Proxy
- API Gateway
website: https://waf.chaitin.com/
---
