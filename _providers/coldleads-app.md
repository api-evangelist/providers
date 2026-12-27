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
  - sandbox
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
    error_semantics: derived
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: true
    well_known_catalog: true
  schema_version: '0.2'
  score: 43.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 5
  human_in_the_loop: 0
  name: Cold Leads Agentic Access
  operation_count: 15
  slug: coldleads-app-agentic-access
  summary_line: 15 operations · 5 acting
api_count: 1
apis:
- baseURL: https://coldleads.app/api/v1
  baseurl_source: declared
  description: The Activity API from Cold Leads — 1 operation(s) for activity.
  name: Cold Leads Activity API
  slug: coldleads-app-activity-api
- baseURL: https://coldleads.app/api/v1
  baseurl_source: declared
  description: The Credits API from Cold Leads — 1 operation(s) for credits.
  name: Cold Leads Credits API
  slug: coldleads-app-credits-api
- baseURL: https://coldleads.app/api/v1
  baseurl_source: declared
  description: The Find API from Cold Leads — 1 operation(s) for find.
  name: Cold Leads Find API
  slug: coldleads-app-find-api
- baseURL: https://coldleads.app/api/v1
  baseurl_source: declared
  description: The Follow Ups API from Cold Leads — 1 operation(s) for follow ups.
  name: Cold Leads Follow Ups API
  slug: coldleads-app-follow-ups-api
- baseURL: https://coldleads.app/api/v1
  baseurl_source: declared
  description: The Leads API from Cold Leads — 2 operation(s) for leads.
  name: Cold Leads Leads API
  slug: coldleads-app-leads-api
- baseURL: https://coldleads.app/api/v1
  baseurl_source: declared
  description: The Next Actions API from Cold Leads — 1 operation(s) for next actions.
  name: Cold Leads Next Actions API
  slug: coldleads-app-next-actions-api
- baseURL: https://coldleads.app/api/v1
  baseurl_source: declared
  description: The Social API from Cold Leads — 5 operation(s) for social.
  name: Cold Leads Social API
  slug: coldleads-app-social-api
- baseURL: https://coldleads.app/api/v1
  baseurl_source: declared
  description: The Verify API from Cold Leads — 3 operation(s) for verify.
  name: Cold Leads Verify API
  slug: coldleads-app-verify-api
artifact_total: 25
common:
- group: other
  href: https://artifacts.apis.io/coldleads-app/capabilities/coldleads-app-capability-edges.yml
  title: Cold Leads Business Capability Map
  type: CapabilityMap
  url: capabilities/coldleads-app-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/coldleads-app/agentic-access/coldleads-app-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/coldleads-app-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/coldleads-app/rules/coldleads-app-rules.yml
  title: ''
  type: Spectral
  url: rules/coldleads-app-rules.yml
- group: design
  href: https://artifacts.apis.io/coldleads-app/json-ld/coldleads-app-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/coldleads-app-context.jsonld
- group: design
  href: https://artifacts.apis.io/coldleads-app/vocabulary/coldleads-app-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/coldleads-app-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/coldleads-app/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/coldleads-app/data-model/coldleads-app-data-model.yml
  title: ''
  type: DataModel
  url: data-model/coldleads-app-data-model.yml
- group: auth
  title: ''
  type: Compliance
  url: https://coldleads.app/security
- group: design
  href: https://artifacts.apis.io/coldleads-app/errors/coldleads-app-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/coldleads-app-problem-types.yml
- group: design
  href: https://artifacts.apis.io/coldleads-app/conformance/coldleads-app-conformance.yml
  title: ''
  type: Conformance
  url: conformance/coldleads-app-conformance.yml
- group: agent
  href: https://artifacts.apis.io/coldleads-app/llms/coldleads-app-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/coldleads-app-llms.txt
- group: agent
  href: https://artifacts.apis.io/coldleads-app/mcp/coldleads-app-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/coldleads-app-mcp.yml
- group: auth
  href: https://artifacts.apis.io/coldleads-app/well-known/coldleads-app-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/coldleads-app-security.txt
- group: agent
  href: https://artifacts.apis.io/coldleads-app/well-known/coldleads-app-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/coldleads-app-well-known.yml
- group: other
  href: https://artifacts.apis.io/coldleads-app/hosts/coldleads-app-hosts.yml
  title: ''
  type: Hosts
  url: hosts/coldleads-app-hosts.yml
- group: other
  href: https://artifacts.apis.io/coldleads-app/vendors/coldleads-app-vendors.yml
  title: ''
  type: Vendors
  url: vendors/coldleads-app-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://coldleads.app/terms
- group: operate
  title: ''
  type: Support
  url: https://coldleads.app/help
- group: auth
  title: ''
  type: Security
  url: https://coldleads.app/security
- group: build
  title: ''
  type: SDKs
  url: https://www.npmjs.com/package/@coldleads/sdk
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://coldleads.app/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://coldleads.app/help/plans-and-billing
- group: start
  title: ''
  type: Login
  url: https://coldleads.app/login
- group: start
  title: ''
  type: GettingStarted
  url: https://coldleads.app/help/getting-started
- group: company
  title: ''
  type: Blog
  url: https://blog.coldleads.app/
- group: docs
  title: ''
  type: APIReference
  url: https://coldleads.app/developers
- group: auth
  href: https://artifacts.apis.io/coldleads-app/authentication/coldleads-app-authentication.yml
  title: ''
  type: Authentication
  url: authentication/coldleads-app-authentication.yml
- group: auth
  href: https://artifacts.apis.io/coldleads-app/security/coldleads-app-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/coldleads-app-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/coldleads-app/security/coldleads-app-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/coldleads-app-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/coldleads-app/security/coldleads-app-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/coldleads-app-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://coldleads.app/
- group: commercial
  href: https://artifacts.apis.io/coldleads-app/terms/coldleads-app-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/coldleads-app-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/coldleads-app/privacy/coldleads-app-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/coldleads-app-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/coldleads-app/compliance/coldleads-app-compliance.yml
  title: ''
  type: Attestations
  url: compliance/coldleads-app-compliance.yml
- group: other
  href: https://artifacts.apis.io/coldleads-app/eligibility/coldleads-app-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/coldleads-app-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/coldleads-app/ai-preferences/coldleads-app-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/coldleads-app-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/coldleads-app/data-license/coldleads-app-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/coldleads-app-data-license.yml
created: '2026-11-04'
description: Cold Leads provides a simple CRM platform for small businesses, turning website visitors and cold contacts into paying clients. It aggregates enquiries from websites into a single place, offers verified B2B lists, enables personal email campaigns from the user’s own mailbox, and supports multilingual communication in Czech, Ukrainian, German, Spanish, and English. Pricing starts at $19 per month with a cancel‑anytime policy, making it accessible for startups and growing teams.
finops:
- has_sources: true
  method: derived
  name: Cold Leads Finops
  primary_unit: subscription
  service_category: ''
  slug: coldleads-app-finops
  template: false
image: https://coldleads.app/og?p=%2F&l=en&v=2
json_schemas:
- name: LeadContext
  property_count: 5
  slug: coldleads-app-lead-context
- name: NextAction
  property_count: 15
  slug: coldleads-app-next-action
- name: VerifyResult
  property_count: 10
  slug: coldleads-app-verify-result
jsonld:
- class_count: 3
  name: Coldleads App Context
  property_count: 29
  slug: coldleads-app-context
layout: provider
mcp_servers:
- description: Remote MCP server at coldleads.app requiring OAuth.
  name: Cold Leads MCP Server
  slug: coldleads-app-mcp-yml
modified: '2026-11-04'
name: Cold Leads
nav: Providers
network: true
overview: 'Cold Leads publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 8 APIs, including Activity API, Credits API, Find API, and 5 more. Tagged areas include CRM, Software-as-a-Service, Small Business, Lead Management, and Cold Leads.


  The Cold Leads catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Cold Leads'' developer surface includes support, pricing, getting-started guide, engineering blog, API reference, authentication, and 31 more developer resources.'
plans:
- name: Cold Leads Plans Pricing
  plan_count: 4
  slug: coldleads-app-plans-pricing
random_paper: 25
rate_limits:
- limit_count: 3
  name: Cold Leads Rate Limits
  slug: coldleads-app-rate-limits
rules:
- authorship: generated
  effective_rule_count: 85
  extends:
  - spectral:oas
  name: Cold Leads API Rules
  rule_count: 44
  severity_counts:
    error: 42
    hint: 0
    info: 1
    warn: 1
  slug: coldleads-app-rules
score:
  band: strong
  composite: 64.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.24
      facet: regulatory
      mean: 15.1
      score: 36.7
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 61.88
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 64.41
  coverage:
    artifact_dirs: 41
    catalog_earned: 83.2
    catalog_earned_first_party: 24.0
    catalog_gap: 31.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 100.0
    contract_governance: 35.6
    contract_quality: 59.9
    developer_ergonomics: 45.9
    discoverability: 85.0
    operational_transparency: 38.1
  previous_composite: 64.4
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 8
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 36.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Cold Leads Authentication
  slug: coldleads-app-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Cold Leads Domain Security
  slug: coldleads-app-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Cold Leads Vulnerability Disclosure
  slug: coldleads-app-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: Cold Leads Trust Center
  slug: coldleads-app-trust-center
  summary_line: GDPR
skill_count: 3
skills:
- name: rescue-and-follow-up-leads
  slug: coldleads-app-rescue-and-follow-up-leads
  url: https://artifacts.apis.io/coldleads-app/skills/coldleads-app-rescue-and-follow-up-leads.md
- name: schedule-and-answer-social
  slug: coldleads-app-schedule-and-answer-social
  url: https://artifacts.apis.io/coldleads-app/skills/coldleads-app-schedule-and-answer-social.md
- name: coldleads-app-verify-email-list
  slug: coldleads-app-verify-email-list
  url: https://artifacts.apis.io/coldleads-app/skills/coldleads-app-verify-email-list.md
slug: coldleads-app
tags:
- CRM
- Software-as-a-Service
- Small Business
- Lead Management
- Cold Leads
website: https://coldleads.app/
---
