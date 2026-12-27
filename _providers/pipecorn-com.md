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
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: half
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: verified
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: false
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
    rate_limit_signal: verified
    ratelimit_headers_declared: partial
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: true
    well_known_catalog: true
  schema_version: '0.2'
  score: 45.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 22
  human_in_the_loop: 0
  name: Pipecorn Agentic Access
  operation_count: 50
  slug: pipecorn-com-agentic-access
  summary_line: 50 operations · 22 acting
api_count: 1
apis:
- baseURL: https://app.pipecorn.com/api/v2
  baseurl_source: declared
  description: Pipecorn Accounts API
  name: Pipecorn Accounts API
  slug: pipecorn-com-accounts-api
- baseURL: https://app.pipecorn.com/api/v2
  baseurl_source: declared
  description: Pipecorn List API
  name: Pipecorn Enrichments API
  slug: pipecorn-com-enrichments-api
- baseURL: https://app.pipecorn.com/api/v2
  baseurl_source: declared
  description: Pipecorn Accounts API
  name: Pipecorn Leads API
  slug: pipecorn-com-leads-api
- baseURL: https://app.pipecorn.com/api/v2
  baseurl_source: declared
  description: Pipecorn List API
  name: Pipecorn Lists API
  slug: pipecorn-com-lists-api
- baseURL: https://app.pipecorn.com/api/v2
  baseurl_source: declared
  description: Pipecorn Miscellaneous API
  name: Pipecorn Miscellaneous API
  slug: pipecorn-com-miscellaneous-api
- baseURL: https://app.pipecorn.com/api/v2
  baseurl_source: declared
  description: Pipecorn Personas API
  name: Pipecorn Personas API
  slug: pipecorn-com-personas-api
- baseURL: https://app.pipecorn.com/api/v2
  baseurl_source: declared
  description: Pipecorn List API
  name: Pipecorn Searches API
  slug: pipecorn-com-searches-api
- baseURL: https://app.pipecorn.com/api/v2
  baseurl_source: declared
  description: Pipecorn Accounts API
  name: Pipecorn Signals API
  slug: pipecorn-com-signals-api
- baseURL: https://app.pipecorn.com/api/v2
  baseurl_source: declared
  description: Private endpoint to check whether a phone number is reachable on WhatsApp.
  name: Pipecorn Whats App API
  slug: pipecorn-com-whats-app-api
artifact_total: 24
common:
- group: other
  href: https://artifacts.apis.io/pipecorn-com/capabilities/pipecorn-com-capability-edges.yml
  title: Pipecorn Business Capability Map
  type: CapabilityMap
  url: capabilities/pipecorn-com-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/pipecorn-com/agentic-access/pipecorn-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/pipecorn-com-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/pipecorn-com/rate-limits/pipecorn-com-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/pipecorn-com-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/pipecorn-com/plans/pipecorn-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/pipecorn-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/pipecorn-com/rules/pipecorn-com-rules.yml
  title: ''
  type: Spectral
  url: rules/pipecorn-com-rules.yml
- group: design
  href: https://artifacts.apis.io/pipecorn-com/json-ld/pipecorn-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/pipecorn-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/pipecorn-com/vocabulary/pipecorn-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/pipecorn-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/pipecorn-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/pipecorn-com/data-model/pipecorn-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/pipecorn-com-data-model.yml
- group: build
  href: https://artifacts.apis.io/pipecorn-com/cli/pipecorn-com-cli.yml
  title: ''
  type: CLI
  url: cli/pipecorn-com-cli.yml
- group: operate
  href: https://artifacts.apis.io/pipecorn-com/changelog/pipecorn-com-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/pipecorn-com-changelog.yml
- group: design
  href: https://artifacts.apis.io/pipecorn-com/conventions/pipecorn-com-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/pipecorn-com-conventions.yml
- group: design
  href: https://artifacts.apis.io/pipecorn-com/conventions/pipecorn-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/pipecorn-com-conventions.yml
- group: auth
  title: ''
  type: Security
  url: https://compliance.pipecorn.com
- group: auth
  href: https://artifacts.apis.io/pipecorn-com/authentication/pipecorn-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/pipecorn-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/pipecorn-com/errors/pipecorn-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/pipecorn-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/pipecorn-com/conformance/pipecorn-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/pipecorn-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/pipecorn-com/llms/pipecorn-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/pipecorn-com-llms.txt
- group: other
  href: https://artifacts.apis.io/pipecorn-com/a2a/pipecorn-com-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/pipecorn-com-a2a.yml
- group: auth
  href: https://artifacts.apis.io/pipecorn-com/well-known/pipecorn-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/pipecorn-com-security.txt
- group: auth
  href: https://artifacts.apis.io/pipecorn-com/well-known/pipecorn-com-changelog-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/pipecorn-com-changelog-security.txt
- group: agent
  href: https://artifacts.apis.io/pipecorn-com/well-known/pipecorn-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/pipecorn-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/pipecorn-com/hosts/pipecorn-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/pipecorn-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/pipecorn-com/vendors/pipecorn-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/pipecorn-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://pipecorn.com/terms-of-service
- group: start
  title: ''
  type: Sandbox
  url: https://pipecorn.com/sandbox
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://pipecorn.com/privacy-policy
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Pipecorn
- group: operate
  title: ''
  type: ChangeLog
  url: https://docs.pipecorn.com/changelog
- group: company
  title: ''
  type: Blog
  url: https://pipecorn.com/blog
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.pipecorn.com/mcp/setup/claude
- group: auth
  href: https://artifacts.apis.io/pipecorn-com/security/pipecorn-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/pipecorn-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/pipecorn-com/security/pipecorn-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/pipecorn-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://pipecorn.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.pipecorn.com
- group: docs
  title: ''
  type: Documentation
  url: https://docs.pipecorn.com
- group: docs
  title: ''
  type: APIReference
  url: https://docs.pipecorn.com/api-reference/overview
- group: commercial
  title: ''
  type: Pricing
  url: https://pipecorn.com/pricing
- group: start
  title: ''
  type: SignUp
  url: https://app.pipecorn.com/register
- group: start
  title: ''
  type: Login
  url: https://app.pipecorn.com/login
created: '2026-11-21'
description: Pipecorn provides an unlimited leads platform that enriches contact data with verified emails, mobile numbers, and company signals. It offers a workspace to build lists, enrich them, and export to outreach tools, supporting outbound agencies, GTM, RevOps, sales, and marketing teams. The service includes features like job change tracking, lookalike company generation, and a robust API & MCP for accurate data workflows, aiming to improve pipeline efficiency and outreach success.
image: https://pipecorn.com/assets/brand/og-pipecorn.png
json_schemas:
- name: AccountEnrichment
  property_count: 24
  slug: pipecorn-com-account-enrichment
- name: EnrichmentRequest
  property_count: 4
  slug: pipecorn-com-enrichment-request
- name: LeadEnrichment
  property_count: 26
  slug: pipecorn-com-lead-enrichment
- name: Lead
  property_count: 2
  slug: pipecorn-com-lead
- name: Persona
  property_count: 13
  slug: pipecorn-com-persona
- name: PersonaUpdate
  property_count: 10
  slug: pipecorn-com-persona-update
jsonld:
- class_count: 24
  name: Pipecorn Com Context
  property_count: 107
  slug: pipecorn-com-context
layout: provider
modified: '2026-11-21'
name: Pipecorn
nav: Providers
network: true
overview: 'Pipecorn publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 9 APIs, including Accounts API, Enrichments API, Leads API, and 6 more. Tagged areas include Company, B2B, Lead Enrichment, Sales Automation, and Data API.


  The Pipecorn catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Pipecorn''s developer surface includes CLI, changelog, authentication, sandbox, engineering blog, getting-started guide, documentation, and 33 more developer resources.'
plans:
- name: Pipecorn Plans Pricing
  plan_count: 4
  slug: pipecorn-com-plans-pricing
random_paper: 28
rate_limits:
- limit_count: 14
  name: Pipecorn Rate Limits
  slug: pipecorn-com-rate-limits
rules:
- authorship: generated
  effective_rule_count: 108
  extends:
  - spectral:oas
  name: Pipecorn API Rules
  rule_count: 67
  severity_counts:
    error: 61
    hint: 0
    info: 1
    warn: 5
  slug: pipecorn-com-rules
score:
  band: strong
  composite: 65.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.37
      facet: regulatory
      mean: 15.1
      score: 30.9
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 63.81
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 65.47
  coverage:
    artifact_dirs: 30
    catalog_earned: 86.8
    catalog_earned_first_party: 24.0
    catalog_gap: 28.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 73.1
    developer_ergonomics: 73.7
    discoverability: 83.9
    operational_transparency: 57.1
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 65.5
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 9
    mcp: derived
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 30.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Pipecorn Authentication
  slug: pipecorn-com-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Pipecorn Domain Security
  slug: pipecorn-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Pipecorn Vulnerability Disclosure
  slug: pipecorn-com-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 1
skills:
- name: enrichment
  slug: pipecorn-com-enrichment-skill
  url: https://artifacts.apis.io/pipecorn-com/skills/pipecorn-com-enrichment-skill.md
slug: pipecorn-com
tags:
- Company
- B2B
- Lead Enrichment
- Sales Automation
- Data API
website: https://pipecorn.com/
---
