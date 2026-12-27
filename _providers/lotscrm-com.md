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
  - rate-limits
  - security
  trial: false
  try_now: false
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
    event_surface_described: false
    idempotency: verified
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: verified
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 64.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 31
  human_in_the_loop: 1
  name: LotsCRM Agentic Access
  operation_count: 51
  slug: lotscrm-com-agentic-access
  summary_line: 51 operations · 31 acting · 1 human-in-the-loop
api_count: 1
apis:
- baseURL: https://api.lotscrm.com
  baseurl_source: declared
  description: 'REST API for LotsCRM, published by LotsTech, for managing sales workspaces, contacts, companies, deals, pipelines, activity timelines, follow-ups, members, invitations and billing, authenticated with '
  name: LotsCRM API
  slug: lotscrm-api
- description: Remote MCP server (Streamable HTTP) that lets AI agents read and update a LotsCRM sales workspace, secured with OAuth 2.1 (PKCE, dynamic client registration) or a Lots API key, and listed in the offic
  name: LotsCRM MCP Server
  slug: lotscrm-mcp
artifact_total: 16
common:
- group: agent
  href: https://artifacts.apis.io/lotscrm-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: build
  href: https://artifacts.apis.io/lotscrm-com/mcp/lotscrm-com-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/lotscrm-com-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/lotscrm-com/agentic-access/lotscrm-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/lotscrm-com-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/lotscrm-com/rate-limits/lotscrm-com-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/lotscrm-com-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/lotscrm-com/conventions/lotscrm-com-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/lotscrm-com-conventions.yml
- group: design
  href: https://artifacts.apis.io/lotscrm-com/conventions/lotscrm-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/lotscrm-com-conventions.yml
- group: design
  href: https://artifacts.apis.io/lotscrm-com/errors/lotscrm-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/lotscrm-com-problem-types.yml
- group: build
  href: https://artifacts.apis.io/lotscrm-com/integrations/lotscrm-com-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/lotscrm-com-integration-edges.yml
- group: auth
  href: https://artifacts.apis.io/lotscrm-com/scopes/lotscrm-com-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/lotscrm-com-scopes.yml
- group: auth
  href: https://artifacts.apis.io/lotscrm-com/authentication/lotscrm-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/lotscrm-com-authentication.yml
- group: other
  href: https://artifacts.apis.io/lotscrm-com/capabilities/lotscrm-com-capability-edges.yml
  title: LotsCRM Business Capability Map
  type: CapabilityMap
  url: capabilities/lotscrm-com-capability-edges.yml
- group: commercial
  href: https://artifacts.apis.io/lotscrm-com/plans/lotscrm-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/lotscrm-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/lotscrm-com/rules/lotscrm-com-rules.yml
  title: ''
  type: Spectral
  url: rules/lotscrm-com-rules.yml
- group: design
  href: https://artifacts.apis.io/lotscrm-com/json-ld/lotscrm-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/lotscrm-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/lotscrm-com/vocabulary/lotscrm-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/lotscrm-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/lotscrm-com/data-model/lotscrm-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/lotscrm-com-data-model.yml
- group: operate
  href: https://artifacts.apis.io/lotscrm-com/changelog/lotscrm-com-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/lotscrm-com-changelog.yml
- group: auth
  title: ''
  type: Security
  url: https://www.lotstech.com/security
- group: design
  href: https://artifacts.apis.io/lotscrm-com/conformance/lotscrm-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/lotscrm-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/lotscrm-com/llms/lotscrm-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/lotscrm-com-llms.txt
- group: auth
  href: https://artifacts.apis.io/lotscrm-com/well-known/lotscrm-com-www-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/lotscrm-com-www-security.txt
- group: auth
  href: https://artifacts.apis.io/lotscrm-com/well-known/lotscrm-com-support-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/lotscrm-com-support-security.txt
- group: auth
  href: https://artifacts.apis.io/lotscrm-com/well-known/lotscrm-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/lotscrm-com-security.txt
- group: agent
  href: https://artifacts.apis.io/lotscrm-com/well-known/lotscrm-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/lotscrm-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/lotscrm-com/hosts/lotscrm-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/lotscrm-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/lotscrm-com/vendors/lotscrm-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/lotscrm-com-vendors.yml
- group: start
  title: ''
  type: Login
  url: https://api.lotscrm.com/login
- group: operate
  title: ''
  type: ChangeLog
  url: https://support.lotscrm.com/changelog
- group: auth
  href: https://artifacts.apis.io/lotscrm-com/security/lotscrm-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/lotscrm-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/lotscrm-com/security/lotscrm-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/lotscrm-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://lotscrm.com/
- group: docs
  title: ''
  type: Documentation
  url: https://api.lotscrm.com/docs.md
- group: start
  title: ''
  type: DeveloperPortal
  url: https://lotscrm.com/mcp
- group: commercial
  title: ''
  type: Pricing
  url: https://lotscrm.com/pricing
- group: company
  title: ''
  type: Blog
  url: https://lotscrm.com/blog
- group: operate
  title: ''
  type: Support
  url: https://support.lotscrm.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.lotstech.com/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.lotstech.com/privacy-policy
created: '2026-11-17'
description: LotsCRM is a simple CRM platform designed for founders and small teams, offering unlimited contacts, deals, pipelines, and AI‑assisted agent features. Users can log calls, automate follow‑ups, and manage sales workspaces with flexible pricing per workspace. The service includes robust data security, nightly backups, and integration with LotsTech’s ecosystem of products such as LotsSocial, LotsNotes, and LotsLink.
image: https://lotscrm.com/opengraph-image
json_schemas:
- name: GetApiV1LotscrmEndpointResponse
  property_count: 3
  slug: lotscrm-com-get-api-v1-lotscrm-endpoint-response
- name: PostApiV1LotscrmCheckoutRequest
  property_count: 3
  slug: lotscrm-com-post-api-v1-lotscrm-checkout-request
jsonld:
- class_count: 2
  name: Lotscrm Com Context
  property_count: 6
  slug: lotscrm-com-context
layout: provider
mcp_servers:
- description: Official remote MCP server for LotsCRM, published by LotsTech.
  name: LotsCRM MCP Server
  slug: lotscrm-mcp-server
modified: '2026-12-18'
name: LotsCRM
nav: Providers
network: true
overview: 'LotsCRM publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs. Tagged areas include CRM, Software-as-a-Service, Artificial Intelligence, Sales, and Small Teams.


  The LotsCRM catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  LotsCRM''s developer surface includes authentication, changelog, documentation, pricing, engineering blog, support, and 32 more developer resources.'
plans:
- name: LotsCRM Plans Pricing
  plan_count: 4
  slug: lotscrm-com-plans-pricing
random_paper: 16
rate_limits:
- limit_count: 52
  name: LotsCRM Rate Limits
  slug: lotscrm-com-rate-limits
rules:
- authorship: generated
  effective_rule_count: 110
  extends:
  - spectral:oas
  name: LotsCRM API Rules
  rule_count: 69
  severity_counts:
    error: 66
    hint: 0
    info: 1
    warn: 2
  slug: lotscrm-com-rules
scopes:
- name: LotsCRM Scopes
  scope_count: 6
  slug: lotscrm-com-scopes
  summary_line: 6 scopes · authorizationCode
score:
  band: strong
  composite: 55.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.62
      facet: regulatory
      mean: 15.1
      score: 39.2
      weight: 0.15
    - against: peer mean
      contribution: 1.51
      facet: upsert
      mean: 7.06
      score: 22.2
      weight: 0.1
    base: 50.68
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 55.81
  coverage:
    artifact_dirs: 30
    catalog_earned: 71.8
    catalog_earned_first_party: 24.0
    catalog_gap: 43.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 46.2
    developer_ergonomics: 44.2
    discoverability: 85.0
    operational_transparency: 52.4
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 55.8
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 50.0
      derived: 1
      marker_coverage: 100.0
      total: 2
    mcp: first-party
    skills: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 39.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 22.2
screenshot: https://apis.io/screenshots/lotscrm-com/lotscrm-com-2026-12-08T225351.png
security:
- kind: authentication
  name: LotsCRM Authentication
  slug: lotscrm-com-authentication
  summary_line: apiKey/http/oauth2 · 3 schemes
- kind: domain-security
  name: LotsCRM Domain Security
  slug: lotscrm-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: LotsCRM Vulnerability Disclosure
  slug: lotscrm-com-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 2
skills:
- name: lots-crm
  slug: lotscrm-com-agent-skill
  url: https://artifacts.apis.io/lotscrm-com/skills/lotscrm-com-agent-skill.md
- name: lots-crm
  slug: lotscrm-com-lots-crm
  url: https://artifacts.apis.io/lotscrm-com/skills/lotscrm-com-lots-crm.md
slug: lotscrm-com
tags:
- CRM
- Software-as-a-Service
- Artificial Intelligence
- Sales
- Small Teams
website: https://lotscrm.com/
---
