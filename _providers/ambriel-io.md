---
access_model:
  confidence: high
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - scopes
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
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
    idempotency: documented
    markdown_negotiation: na
    mcp_registry_listing: hosted
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: mostly
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 57.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 11
  human_in_the_loop: 0
  name: Ambriel Agentic Access
  operation_count: 21
  slug: ambriel-io-agentic-access
  summary_line: 21 operations · 11 acting
api_count: 1
apis:
- description: 'Remote streamable-HTTP MCP server, protected by OAuth, that gives AI agents governed access to Ambriel fraud scoring, AML screening, KYB evaluation and email, phone, IP and BIN lookup tools under the '
  name: Ambriel Compliance MCP Server
  slug: ambriel-compliance-mcp
- baseURL: https://api.ambriel.io
  baseurl_source: declared
  description: AML Compliance
  name: Ambriel Aml API
  slug: ambriel-io-aml-api
- baseURL: https://api.ambriel.io
  baseurl_source: declared
  description: Transaction (Scoring Engine) Endpoints with rolling-window velocity rules
  name: Ambriel Fraud API
  slug: ambriel-io-fraud-api
- baseURL: https://api.ambriel.io
  baseurl_source: declared
  description: The Kyb API from Ambriel, for kyb.
  name: Ambriel Kyb API
  slug: ambriel-io-kyb-api
- baseURL: https://api.ambriel.io
  baseurl_source: declared
  description: Hosted KYC verification sessions
  name: Ambriel Kyc API
  slug: ambriel-io-kyc-api
- baseURL: https://api.ambriel.io
  baseurl_source: declared
  description: Lookup Endpoints
  name: Ambriel Lookup API
  slug: ambriel-io-lookup-api-api
artifact_total: 21
asyncapis:
- description: ''
  name: Ambriel Io Kyc Webhooks
  slug: ambriel-io-kyc-webhooks
common:
- group: agent
  href: https://artifacts.apis.io/ambriel-io/agentic-access/ambriel-io-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/ambriel-io-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/ambriel-io/plans/ambriel-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/ambriel-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/ambriel-io/rules/ambriel-io-rules.yml
  title: ''
  type: Spectral
  url: rules/ambriel-io-rules.yml
- group: design
  href: https://artifacts.apis.io/ambriel-io/json-ld/ambriel-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/ambriel-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/ambriel-io/vocabulary/ambriel-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/ambriel-io-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/ambriel-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/ambriel-io/asyncapi/ambriel-io-kyc-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/ambriel-io-kyc-webhooks.yml
- group: design
  href: https://artifacts.apis.io/ambriel-io/data-model/ambriel-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/ambriel-io-data-model.yml
- group: design
  href: https://artifacts.apis.io/ambriel-io/components/ambriel-io-components.yml
  title: ''
  type: Components
  url: components/ambriel-io-components.yml
- group: design
  href: https://artifacts.apis.io/ambriel-io/conventions/ambriel-io-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/ambriel-io-conventions.yml
- group: design
  href: https://artifacts.apis.io/ambriel-io/conventions/ambriel-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/ambriel-io-conventions.yml
- group: auth
  href: https://artifacts.apis.io/ambriel-io/authentication/ambriel-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/ambriel-io-authentication.yml
- group: auth
  href: https://artifacts.apis.io/ambriel-io/scopes/ambriel-io-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/ambriel-io-scopes.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.ambriel.io/
- group: design
  href: https://artifacts.apis.io/ambriel-io/lifecycle/ambriel-io-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/ambriel-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/ambriel-io/errors/ambriel-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/ambriel-io-problem-types.yml
- group: design
  href: https://artifacts.apis.io/ambriel-io/conformance/ambriel-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/ambriel-io-conformance.yml
- group: other
  href: https://artifacts.apis.io/ambriel-io/overlays/ambriel-io-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/ambriel-io-openapi-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/ambriel-io/llms/ambriel-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/ambriel-io-llms.txt
- group: build
  href: https://artifacts.apis.io/ambriel-io/mcp/ambriel-io-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/ambriel-io-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/ambriel-io/mcp/ambriel-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/ambriel-io-mcp.yml
- group: auth
  href: https://artifacts.apis.io/ambriel-io/well-known/ambriel-io-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/ambriel-io-security.txt
- group: auth
  href: https://artifacts.apis.io/ambriel-io/well-known/ambriel-io-mcp-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/ambriel-io-mcp-security.txt
- group: auth
  href: https://artifacts.apis.io/ambriel-io/well-known/ambriel-io-admin-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/ambriel-io-admin-security.txt
- group: agent
  href: https://artifacts.apis.io/ambriel-io/well-known/ambriel-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/ambriel-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/ambriel-io/hosts/ambriel-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/ambriel-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/ambriel-io/integrations/ambriel-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/ambriel-io-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/ambriel-io/vendors/ambriel-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/ambriel-io-vendors.yml
- group: build
  href: https://artifacts.apis.io/ambriel-io/packages/ambriel-io-packages.yml
  title: ''
  type: SDKs
  url: packages/ambriel-io-packages.yml
- group: build
  href: https://artifacts.apis.io/ambriel-io/packages/ambriel-io-packages.yml
  title: ''
  type: Packages
  url: packages/ambriel-io-packages.yml
- group: auth
  title: ''
  type: Security
  url: https://ambriel.io/blog/tag/security/
- group: auth
  href: https://artifacts.apis.io/ambriel-io/security/ambriel-io-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/ambriel-io-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/ambriel-io/security/ambriel-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ambriel-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://ambriel.io/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.ambriel.io
- group: docs
  title: ''
  type: APIReference
  url: https://docs.ambriel.io/docs/api
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.ambriel.io/docs/ui/integration/quickstart
- group: company
  title: ''
  type: Blog
  url: https://ambriel.io/blog/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/ambriel-io
- group: start
  title: ''
  type: Login
  url: https://admin.ambriel.io/auth/login
- group: start
  title: ''
  type: SignUp
  url: https://admin.ambriel.io/auth/register
- group: commercial
  title: ''
  type: Pricing
  url: https://ambriel.io/pricing/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://ambriel.io/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://ambriel.io/terms-of-service
- group: operate
  title: ''
  type: Support
  url: https://ambriel.io/contact/
- group: design
  title: ''
  type: Webhooks
  url: https://docs.ambriel.io/docs/ui/kyc/webhooks
- group: other
  title: ''
  type: Subprocessors
  url: https://ambriel.io/data-processing-agreement/
- group: operate
  title: ''
  type: IncidentNotification
  url: https://ambriel.io/data-processing-agreement/
- group: other
  title: ''
  type: ExitAssistance
  url: https://ambriel.io/data-processing-agreement/
- group: other
  title: ''
  type: DataResidency
  url: https://ambriel.io/pricing/
created: '2026-12-24'
description: 'Ambriel (Ambriel, Inc.; listed in the MCP registry as Ambriel Compliance) builds unified risk and compliance infrastructure for fintechs, banks, marketplaces, iGaming and crypto platforms: real-time fraud scoring with rules and velocity engines, device intelligence, AML sanctions/PEP screening and monitoring, hosted KYC identity verification, KYB company verification across EU/EEA registries, and email, phone, IP and card BIN lookups. It exposes a REST API at api.ambriel.io authenticated with an organization x-api-key header, signed KYC webhooks, and a remote OAuth-protected MCP server at mcp.ambriel.io/compliance for AI agents.'
image: https://ambriel.io/favicon.svg
jsonld:
- class_count: 3
  name: Ambriel Io Context
  property_count: 7
  slug: ambriel-io-context
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.ambriel.io over streamable HTTP requiring OAuth; 7 tools listed.
  name: Ambriel Compliance MCP Server
  slug: io-ambriel-compliance
modified: '2026-12-24'
name: Ambriel
nav: Providers
network: true
overview: 'Ambriel publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 6 APIs, including Aml API, Fraud API, Kyb API, and 3 more. Tagged areas include Company, Fraud Prevention, AML, KYC, and KYB.


  The Ambriel catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Ambriel''s developer surface includes authentication, documentation, API reference, getting-started guide, engineering blog, signup flow, pricing, and 43 more developer resources.'
plans:
- name: Ambriel Plans Pricing
  plan_count: 2
  slug: ambriel-io-plans-pricing
random_paper: 33
rate_limits:
- limit_count: 0
  name: Ambriel Rate Limits
  slug: ambriel-io-rate-limits
rules:
- authorship: generated
  effective_rule_count: 84
  extends:
  - spectral:oas
  name: Ambriel API Rules
  rule_count: 43
  severity_counts:
    error: 37
    hint: 0
    info: 1
    warn: 5
  slug: ambriel-io-rules
scopes:
- name: Ambriel Scopes
  scope_count: 1
  slug: ambriel-io-scopes
  summary_line: 1 scope
score:
  band: strong
  composite: 58.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 5.99
      facet: regulatory
      mean: 15.1
      score: 55.0
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 53.16
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 58.44
  coverage:
    artifact_dirs: 28
    catalog_earned: 55.8
    catalog_earned_first_party: 8.0
    catalog_gap: 59.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 53.2
    contract_governance: 22.0
    contract_quality: 62.8
    developer_ergonomics: 55.2
    discoverability: 85.0
    operational_transparency: 35.7
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 5
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 55.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Ambriel Authentication
  slug: ambriel-io-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Ambriel Domain Security
  slug: ambriel-io-domain-security
  summary_line: TLSv1.3 · HSTS
- kind: vulnerability-disclosure
  name: Ambriel Vulnerability Disclosure
  slug: ambriel-io-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 4
skills:
- name: ambriel-io-evaluate-company-kyb
  slug: ambriel-io-evaluate-company-kyb
  url: https://artifacts.apis.io/ambriel-io/skills/ambriel-io-evaluate-company-kyb.md
- name: ambriel-io-score-transaction
  slug: ambriel-io-score-transaction
  url: https://artifacts.apis.io/ambriel-io/skills/ambriel-io-score-transaction.md
- name: ambriel-io-screen-aml-entity
  slug: ambriel-io-screen-aml-entity
  url: https://artifacts.apis.io/ambriel-io/skills/ambriel-io-screen-aml-entity.md
- name: ambriel-io-verify-applicant-kyc
  slug: ambriel-io-verify-applicant-kyc
  url: https://artifacts.apis.io/ambriel-io/skills/ambriel-io-verify-applicant-kyc.md
slug: ambriel-io
tags:
- Company
- Fraud Prevention
- AML
- KYC
- KYB
- Identity Verification
- Compliance
- Sanctions Screening
- MCP
website: https://ambriel.io/
---
