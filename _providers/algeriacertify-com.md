---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: flavored
    agent_skills: documented
    agentic_access: derived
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
    mcp_registry_listing: listed
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 34.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 3
  human_in_the_loop: 1
  name: Algeria Certify Agentic Access
  operation_count: 9
  slug: algeriacertify-com-agentic-access
  summary_line: 9 operations · 3 acting · 1 human-in-the-loop
api_count: 2
apis:
- baseURL: https://algeriacertify.com/api/v1
  baseurl_source: declared
  description: Issue, list, and revoke certificates
  name: Algeria Certify Certificates API
  slug: algeriacertify-com-certificates-api
- baseURL: https://algeriacertify.com/api/v1
  baseurl_source: declared
  conformant_ops: 1
  description: Health check and system status
  name: Algeria Certify System API
  slug: algeriacertify-com-system-api
- baseURL: https://algeriacertify.com/api/v1
  baseurl_source: declared
  description: Public certificate verification
  name: Algeria Certify Verification API
  slug: algeriacertify-com-verification-api
- baseURL: https://algeriacertify.com/api/v1
  baseurl_source: declared
  description: Zapier-specific endpoints (auth test, triggers, actions)
  name: Algeria Certify Zapier API
  slug: algeriacertify-com-zapier-api
artifact_total: 18
common:
- group: other
  href: https://artifacts.apis.io/algeriacertify-com/capabilities/algeriacertify-com-capability-edges.yml
  title: Algeria Certify Business Capability Map
  type: CapabilityMap
  url: capabilities/algeriacertify-com-capability-edges.yml
- group: auth
  title: ''
  type: Security
  url: https://www.tkawen.com/security
- group: other
  href: https://artifacts.apis.io/algeriacertify-com/a2a/algeriacertify-com-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/algeriacertify-com-a2a.yml
- group: agent
  href: https://artifacts.apis.io/algeriacertify-com/agentic-access/algeriacertify-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/algeriacertify-com-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/algeriacertify-com/rate-limits/algeriacertify-com-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/algeriacertify-com-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/algeriacertify-com/rules/algeriacertify-com-rules.yml
  title: ''
  type: Spectral
  url: rules/algeriacertify-com-rules.yml
- group: design
  href: https://artifacts.apis.io/algeriacertify-com/json-ld/algeriacertify-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/algeriacertify-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/algeriacertify-com/vocabulary/algeriacertify-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/algeriacertify-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/algeriacertify-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/algeriacertify-com/data-model/algeriacertify-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/algeriacertify-com-data-model.yml
- group: auth
  href: https://artifacts.apis.io/algeriacertify-com/authentication/algeriacertify-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/algeriacertify-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/algeriacertify-com/errors/algeriacertify-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/algeriacertify-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/algeriacertify-com/conformance/algeriacertify-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/algeriacertify-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/algeriacertify-com/llms/algeriacertify-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/algeriacertify-com-llms.txt
- group: build
  href: https://artifacts.apis.io/algeriacertify-com/mcp/algeriacertify-com-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/algeriacertify-com-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/algeriacertify-com/mcp/algeriacertify-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/algeriacertify-com-mcp.yml
- group: auth
  href: https://artifacts.apis.io/algeriacertify-com/well-known/algeriacertify-com-www-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/algeriacertify-com-www-security.txt
- group: auth
  href: https://artifacts.apis.io/algeriacertify-com/well-known/algeriacertify-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/algeriacertify-com-security.txt
- group: agent
  href: https://artifacts.apis.io/algeriacertify-com/well-known/algeriacertify-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/algeriacertify-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/algeriacertify-com/hosts/algeriacertify-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/algeriacertify-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/algeriacertify-com/vendors/algeriacertify-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/algeriacertify-com-vendors.yml
- group: start
  title: ''
  type: Login
  url: https://algeriacertify.com/login
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/tkawen
- group: auth
  href: https://artifacts.apis.io/algeriacertify-com/security/algeriacertify-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/algeriacertify-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/algeriacertify-com/security/algeriacertify-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/algeriacertify-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://algeriacertify.com/
- group: docs
  title: ''
  type: Documentation
  url: https://algeriacertify.com/developers
- group: docs
  title: ''
  type: APIReference
  url: https://algeriacertify.com/openapi.json
- group: start
  title: ''
  type: GettingStarted
  url: https://algeriacertify.com/developers
- group: operate
  title: ''
  type: Support
  url: https://algeriacertify.com/contact
- group: commercial
  title: ''
  type: Pricing
  url: https://algeriacertify.com/pricing
- group: company
  title: ''
  type: Blog
  url: https://algeriacertify.com/blog
- group: commercial
  title: ''
  type: TermsOfService
  url: https://algeriacertify.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://algeriacertify.com/privacy
- group: commercial
  href: https://artifacts.apis.io/algeriacertify-com/terms/algeriacertify-com-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/algeriacertify-com-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/algeriacertify-com/privacy/algeriacertify-com-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/algeriacertify-com-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/algeriacertify-com/eligibility/algeriacertify-com-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/algeriacertify-com-eligibility.yml
created: '2026-11-01'
description: Algeria Certify is a platform that issues, manages, and instantly verifies academic and professional digital certificates using enterprise‑grade security standards. It offers QR‑based verification, API integration for institutions, and a developer portal for building certificate‑verification workflows.
image: https://algeriacertify.com/images/social-share.jpg
json_schemas:
- name: AuthUser
  property_count: 5
  slug: algeriacertify-com-auth-user
- name: Certificate
  property_count: 10
  slug: algeriacertify-com-certificate
- name: IssueCertificateRequest
  property_count: 5
  slug: algeriacertify-com-issue-certificate-request
jsonld:
- class_count: 4
  name: Algeriacertify Com Context
  property_count: 20
  slug: algeriacertify-com-context
layout: provider
mcp_servers:
- description: Remote MCP server at algeriacertify.com.
  name: Algeria Certify MCP Server
  slug: algeriacertify-com-mcp-yml
modified: '2026-11-01'
name: Algeria Certify
nav: Providers
network: true
overview: 'Algeria Certify publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 4 APIs, including Certificates API, System API, Verification API, and 1 more. Tagged areas include Certificate Management, Digital Verification, Education, Algeria, and Security.


  The Algeria Certify catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Algeria Certify''s developer surface includes authentication, documentation, API reference, getting-started guide, support, pricing, engineering blog, and 30 more developer resources.'
random_paper: 7
rate_limits:
- limit_count: 1
  name: Algeria Certify Rate Limits
  slug: algeriacertify-com-rate-limits
rules:
- authorship: generated
  effective_rule_count: 56
  extends:
  - spectral:oas
  name: Algeria Certify API Rules
  rule_count: 15
  severity_counts:
    error: 13
    hint: 0
    info: 1
    warn: 1
  slug: algeriacertify-com-rules
score:
  band: developing
  composite: 53.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.88
      facet: regulatory
      mean: 18.4
      score: 30.9
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 52.3
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 53.47
  coverage:
    artifact_dirs: 38
    catalog_earned: 67.8
    catalog_earned_first_party: 8.0
    catalog_gap: 47.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 46.8
    contract_governance: 22.0
    contract_quality: 72.6
    developer_ergonomics: 52.8
    discoverability: 85.0
    operational_transparency: 23.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - algeria
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - africa
    - mena
    - north-africa
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 53.5
  provenance:
    agentic_access: derived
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
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 30.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/algeriacertify-com/algeriacertify-com-2026-12-08T192115.png
security:
- kind: authentication
  name: Algeria Certify Authentication
  slug: algeriacertify-com-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Algeria Certify Domain Security
  slug: algeriacertify-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Algeria Certify Vulnerability Disclosure
  slug: algeriacertify-com-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 3
skills:
- name: issue-certificate
  slug: algeriacertify-com-issue-certificate-skill
  url: https://artifacts.apis.io/algeriacertify-com/skills/algeriacertify-com-issue-certificate-skill.md
- name: list-issued-certificates
  slug: algeriacertify-com-list-issued-certificates-skill
  url: https://artifacts.apis.io/algeriacertify-com/skills/algeriacertify-com-list-issued-certificates-skill.md
- name: verify-certificate
  slug: algeriacertify-com-verify-certificate-skill
  url: https://artifacts.apis.io/algeriacertify-com/skills/algeriacertify-com-verify-certificate-skill.md
slug: algeriacertify-com
tags:
- Certificate Management
- Digital Verification
- Education
- Algeria
- Security
website: https://algeriacertify.com/
---
