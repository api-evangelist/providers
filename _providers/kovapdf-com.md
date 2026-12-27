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
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: verified
    idempotency: verified
    markdown_negotiation: na
    mcp_registry_listing: hosted
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: verified
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 64.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 7
  human_in_the_loop: 0
  name: KovaPDF Agentic Access
  operation_count: 16
  slug: kovapdf-com-agentic-access
  summary_line: 16 operations · 7 acting
api_count: 1
apis:
- baseURL: https://api.kovapdf.com/api/v1
  baseurl_source: declared
  description: The key and the account it acts for.
  name: KovaPDF Account API
  slug: kovapdf-com-account-api
- baseURL: https://api.kovapdf.com/api/v1
  baseurl_source: declared
  description: 'Upload files and run tools on them: compress, merge, split, organize, convert, read text, redact, verify, and Bangla or Hindi text.'
  name: KovaPDF Files and jobs API
  slug: kovapdf-com-files-and-jobs-api
- baseURL: https://api.kovapdf.com/api/v1
  baseurl_source: declared
  description: Send documents to people to sign, follow them and download the result.
  name: KovaPDF Signature requests API
  slug: kovapdf-com-signature-requests-api
- baseURL: https://api.kovapdf.com/api/v1
  baseurl_source: declared
  description: Certificate signatures and their verification.
  name: KovaPDF Signatures API
  slug: kovapdf-com-signatures-api
artifact_total: 17
asyncapis:
- description: ''
  name: Kovapdf Com Webhooks
  slug: kovapdf-com-webhooks
common:
- group: other
  href: https://artifacts.apis.io/kovapdf-com/capabilities/kovapdf-com-capability-edges.yml
  title: KovaPDF Business Capability Map
  type: CapabilityMap
  url: capabilities/kovapdf-com-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/kovapdf-com/agentic-access/kovapdf-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/kovapdf-com-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/kovapdf-com/plans/kovapdf-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/kovapdf-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/kovapdf-com/rules/kovapdf-com-rules.yml
  title: ''
  type: Spectral
  url: rules/kovapdf-com-rules.yml
- group: design
  href: https://artifacts.apis.io/kovapdf-com/json-ld/kovapdf-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/kovapdf-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/kovapdf-com/vocabulary/kovapdf-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/kovapdf-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/kovapdf-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/kovapdf-com/asyncapi/kovapdf-com-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/kovapdf-com-webhooks.yml
- group: design
  href: https://artifacts.apis.io/kovapdf-com/data-model/kovapdf-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/kovapdf-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/kovapdf-com/conventions/kovapdf-com-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/kovapdf-com-conventions.yml
- group: design
  href: https://artifacts.apis.io/kovapdf-com/conventions/kovapdf-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/kovapdf-com-conventions.yml
- group: design
  href: https://artifacts.apis.io/kovapdf-com/errors/kovapdf-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/kovapdf-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/kovapdf-com/conformance/kovapdf-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/kovapdf-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/kovapdf-com/llms/kovapdf-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/kovapdf-com-llms.txt
- group: auth
  href: https://artifacts.apis.io/kovapdf-com/well-known/kovapdf-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/kovapdf-com-security.txt
- group: agent
  href: https://artifacts.apis.io/kovapdf-com/well-known/kovapdf-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/kovapdf-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/kovapdf-com/hosts/kovapdf-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/kovapdf-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/kovapdf-com/vendors/kovapdf-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/kovapdf-com-vendors.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://www.kovapdf.com/status
- group: auth
  title: ''
  type: Security
  url: https://www.kovapdf.com/legal/security
- group: company
  title: ''
  type: Newsroom
  url: https://www.kovapdf.com/press
- group: start
  title: ''
  type: Login
  url: https://www.kovapdf.com/login
- group: operate
  title: ''
  type: ChangeLog
  url: https://www.kovapdf.com/whats-new
- group: company
  title: ''
  type: Blog
  url: https://www.kovapdf.com/blog
- group: agent
  href: https://artifacts.apis.io/kovapdf-com/mcp/kovapdf-com-mcp.yml
  title: KovaPDF Remote MCP Server
  type: MCPServer
  url: mcp/kovapdf-com-mcp.yml
- group: auth
  href: https://artifacts.apis.io/kovapdf-com/scopes/kovapdf-com-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/kovapdf-com-scopes.yml
- group: auth
  href: https://artifacts.apis.io/kovapdf-com/authentication/kovapdf-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/kovapdf-com-authentication.yml
- group: auth
  href: https://artifacts.apis.io/kovapdf-com/security/kovapdf-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/kovapdf-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/kovapdf-com/security/kovapdf-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/kovapdf-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.kovapdf.com/developers
- group: docs
  title: ''
  type: Documentation
  url: https://www.kovapdf.com/developers/docs
- group: start
  title: ''
  type: DeveloperPortal
  url: https://www.kovapdf.com/developers
- group: commercial
  title: ''
  type: Pricing
  url: https://www.kovapdf.com/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.kovapdf.com/legal/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.kovapdf.com/legal/privacy
- group: operate
  title: ''
  type: Support
  url: https://www.kovapdf.com/contact
created: '2026-11-22'
description: KovaPDF provides a suite of free and paid PDF tools, including merging, compressing, converting, and digital signing. Their API enables developers to integrate PDF signature requests, verification, and a range of PDF manipulation capabilities into applications, with JSON over HTTPS. The service offers a free tier with limited tasks and paid plans for higher volume, and includes webhooks for signature status updates.
image: https://www.kovapdf.com/og.png?v=2
jsonld:
- class_count: 18
  name: Kovapdf Com Context
  property_count: 54
  slug: kovapdf-com-context
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.kovapdf.com requiring OAuth; 16 tools listed.
  name: KovaPDF Remote MCP Server
  slug: kovapdf-remote-mcp-server
modified: '2026-12-06'
name: KovaPDF
nav: Providers
network: true
overview: 'KovaPDF publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 4 APIs, including Account API, Files and jobs API, Signature requests API, and 1 more. Tagged areas include Company, PDF, Tools, Signature, and Documents.


  The KovaPDF catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  KovaPDF''s developer surface includes changelog, engineering blog, authentication, documentation, pricing, support, and 30 more developer resources.'
plans:
- name: KovaPDF Plans Pricing
  plan_count: 4
  slug: kovapdf-com-plans-pricing
random_paper: 31
rules:
- authorship: generated
  effective_rule_count: 112
  extends:
  - spectral:oas
  name: KovaPDF API Rules
  rule_count: 71
  severity_counts:
    error: 59
    hint: 0
    info: 8
    warn: 4
  slug: kovapdf-com-rules
scopes:
- name: KovaPDF Scopes
  scope_count: 4
  slug: kovapdf-com-scopes
  summary_line: 4 scopes · authorizationCode
score:
  band: strong
  composite: 56.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.93
      facet: regulatory
      mean: 15.1
      score: 41.3
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 53.46
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 56.68
  coverage:
    artifact_dirs: 25
    catalog_earned: 60.8
    catalog_earned_first_party: 12.0
    catalog_gap: 54.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 67.9
    developer_ergonomics: 39.0
    discoverability: 78.3
    operational_transparency: 45.2
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 56.7
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 4
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 41.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/kovapdf-com/kovapdf-com-2026-12-08T223415.png
security:
- kind: authentication
  name: KovaPDF Authentication
  slug: kovapdf-com-authentication
  summary_line: http/oauth2 · 2 schemes
- kind: domain-security
  name: KovaPDF Domain Security
  slug: kovapdf-com-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: KovaPDF Vulnerability Disclosure
  slug: kovapdf-com-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 3
skills:
- name: kovapdf-com-process-file
  slug: kovapdf-com-process-file
  url: https://artifacts.apis.io/kovapdf-com/skills/kovapdf-com-process-file.md
- name: kovapdf-com-signature-requests-workflow
  slug: kovapdf-com-signature-requests-workflow
  url: https://artifacts.apis.io/kovapdf-com/skills/kovapdf-com-signature-requests-workflow.md
- name: kovapdf-com-signatures-workflow
  slug: kovapdf-com-signatures-workflow
  url: https://artifacts.apis.io/kovapdf-com/skills/kovapdf-com-signatures-workflow.md
slug: kovapdf-com
tags:
- Company
- PDF
- Tools
- Signature
- Documents
website: https://www.kovapdf.com/developers
---
