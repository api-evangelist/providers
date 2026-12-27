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
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: full
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: verified
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 62.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 54
  human_in_the_loop: 0
  name: Lookupscout Agentic Access
  operation_count: 64
  slug: lookupscout-com-agentic-access
  summary_line: 64 operations · 54 acting
api_count: 1
apis:
- baseURL: https://lookupscout.com/api/v1
  baseurl_source: declared
  description: Your team, balance and the product list.
  name: Lookupscout Account API
  slug: lookupscout-com-account-api
- baseURL: https://lookupscout.com/api/v1
  baseurl_source: declared
  description: Lists of inputs, run in the background.
  name: Lookupscout Bulk jobs API
  slug: lookupscout-com-bulk-jobs-api
- baseURL: https://lookupscout.com/api/v1
  baseurl_source: declared
  description: One lookup per request.
  name: Lookupscout Lookups API
  slug: lookupscout-com-lookups-api
- baseURL: https://lookupscout.com/api/v1
  baseurl_source: declared
  description: Endpoints that get events, signed with their secret.
  name: Lookupscout Webhooks API
  slug: lookupscout-com-webhooks-api
artifact_total: 15
asyncapis:
- description: ''
  name: Lookupscout Com Webhooks
  slug: lookupscout-com-webhooks
common:
- group: agent
  href: https://artifacts.apis.io/lookupscout-com/agentic-access/lookupscout-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/lookupscout-com-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/lookupscout-com/rate-limits/lookupscout-com-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/lookupscout-com-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/lookupscout-com/plans/lookupscout-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/lookupscout-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/lookupscout-com/rules/lookupscout-com-rules.yml
  title: ''
  type: Spectral
  url: rules/lookupscout-com-rules.yml
- group: design
  href: https://artifacts.apis.io/lookupscout-com/json-ld/lookupscout-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/lookupscout-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/lookupscout-com/vocabulary/lookupscout-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/lookupscout-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/lookupscout-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/lookupscout-com/asyncapi/lookupscout-com-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/lookupscout-com-webhooks.yml
- group: design
  href: https://artifacts.apis.io/lookupscout-com/data-model/lookupscout-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/lookupscout-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/lookupscout-com/conventions/lookupscout-com-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/lookupscout-com-conventions.yml
- group: design
  href: https://artifacts.apis.io/lookupscout-com/conventions/lookupscout-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/lookupscout-com-conventions.yml
- group: design
  href: https://artifacts.apis.io/lookupscout-com/errors/lookupscout-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/lookupscout-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/lookupscout-com/conformance/lookupscout-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/lookupscout-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/lookupscout-com/llms/lookupscout-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/lookupscout-com-llms.txt
- group: auth
  href: https://artifacts.apis.io/lookupscout-com/well-known/lookupscout-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/lookupscout-com-security.txt
- group: agent
  href: https://artifacts.apis.io/lookupscout-com/well-known/lookupscout-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/lookupscout-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/lookupscout-com/hosts/lookupscout-com-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/lookupscout-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/lookupscout-com/vendors/lookupscout-com-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/lookupscout-com-vendors.yml
- group: design
  title: ''
  type: Webhooks
  url: https://lookupscout.com/platform/webhooks
- group: commercial
  title: ''
  type: TermsOfService
  url: https://lookupscout.com/legal/terms
- group: auth
  title: ''
  type: Security
  url: https://lookupscout.com/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://lookupscout.com/legal/privacy
- group: start
  title: ''
  type: Login
  url: https://lookupscout.com/sign-in
- group: operate
  title: ''
  type: ChangeLog
  url: https://lookupscout.com/changelog
- group: company
  title: ''
  type: Blog
  url: https://lookupscout.com/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://lookupscout.com/pricing
- group: start
  title: ''
  type: GettingStarted
  url: https://lookupscout.com/docs/mcp/quickstart
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/LookupScout
- group: auth
  href: https://artifacts.apis.io/lookupscout-com/authentication/lookupscout-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/lookupscout-com-authentication.yml
- group: auth
  href: https://artifacts.apis.io/lookupscout-com/security/lookupscout-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/lookupscout-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/lookupscout-com/security/lookupscout-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/lookupscout-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://lookupscout.com
- group: docs
  title: ''
  type: Documentation
  url: https://lookupscout.com/docs/api
created: '2026-12-21'
description: LookupScout offers a phone, email and IP lookup API and MCP server that lets developers validate contact data, detect fake sign‑ups and clean call lists. The service provides 54 products—including phone validation, email authentication, IP lookup and firmographic data—accessible via a single credit balance, a dashboard or bulk CSV jobs. It targets call teams, lead‑generation teams, SaaS founders and other businesses that need to filter bad data before outreach.
image: https://lookupscout.com/opengraph-image
jsonld:
- class_count: 1
  name: Lookupscout Com Context
  property_count: 2
  slug: lookupscout-com-context
layout: provider
modified: '2026-12-21'
name: Lookupscout
nav: Providers
network: true
overview: 'Lookupscout publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 4 APIs, including Account API, Bulk jobs API, Lookups API, and 1 more. Tagged areas include Phone Validation, Email Verification, IP Lookup, Lead Generation, and Call teams.


  The Lookupscout catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Lookupscout''s developer surface includes changelog, engineering blog, pricing, getting-started guide, authentication, documentation, and 27 more developer resources.'
plans:
- name: Lookupscout Plans Pricing
  plan_count: 5
  slug: lookupscout-com-plans-pricing
random_paper: 28
rate_limits:
- limit_count: 6
  name: Lookupscout Rate Limits
  slug: lookupscout-com-rate-limits
rules:
- authorship: generated
  effective_rule_count: 98
  extends:
  - spectral:oas
  name: Lookupscout API Rules
  rule_count: 57
  severity_counts:
    error: 44
    hint: 0
    info: 4
    warn: 9
  slug: lookupscout-com-rules
score:
  band: strong
  composite: 56.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.21
      facet: regulatory
      mean: 15.1
      score: 29.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 54.75
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 56.25
  coverage:
    artifact_dirs: 24
    catalog_earned: 71.8
    catalog_earned_first_party: 24.0
    catalog_gap: 43.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 62.8
    developer_ergonomics: 36.6
    discoverability: 83.9
    operational_transparency: 64.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 4
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 29.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Lookupscout Authentication
  slug: lookupscout-com-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Lookupscout Domain Security
  slug: lookupscout-com-domain-security
  summary_line: TLSv1.3
- kind: vulnerability-disclosure
  name: Lookupscout Vulnerability Disclosure
  slug: lookupscout-com-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 2
skills:
- name: lookupscout-com-bulk-job-workflow
  slug: lookupscout-com-bulk-job-workflow
  url: https://artifacts.apis.io/lookupscout-com/skills/lookupscout-com-bulk-job-workflow.md
- name: lookupscout-com-phone-enrichment
  slug: lookupscout-com-phone-enrichment
  url: https://artifacts.apis.io/lookupscout-com/skills/lookupscout-com-phone-enrichment.md
slug: lookupscout-com
tags:
- Phone Validation
- Email Verification
- IP Lookup
- Lead Generation
- Call teams
- SaaS founders
website: https://lookupscout.com
---
