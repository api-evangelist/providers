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
    mcp_registry_listing: hosted
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 29.0
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: Verified local-business leads API providing search by niche and city.
  name: LeadMarina API
  slug: leadmarina-api
artifact_total: 12
common:
- group: design
  href: https://artifacts.apis.io/leadmarina/rules/leadmarina-rules.yml
  title: ''
  type: Spectral
  url: rules/leadmarina-rules.yml
- group: design
  href: https://artifacts.apis.io/leadmarina/json-ld/leadmarina-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/leadmarina-context.jsonld
- group: design
  href: https://artifacts.apis.io/leadmarina/vocabulary/leadmarina-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/leadmarina-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/leadmarina/conformance/leadmarina-conformance.yml
  title: ''
  type: Conformance
  url: conformance/leadmarina-conformance.yml
- group: operate
  href: https://artifacts.apis.io/leadmarina/rate-limits/leadmarina-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/leadmarina-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/leadmarina/plans/leadmarina-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/leadmarina-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/leadmarina/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/leadmarina/data-model/leadmarina-data-model.yml
  title: ''
  type: DataModel
  url: data-model/leadmarina-data-model.yml
- group: design
  href: https://artifacts.apis.io/leadmarina/conventions/leadmarina-conventions.yml
  title: ''
  type: Conventions
  url: conventions/leadmarina-conventions.yml
- group: auth
  title: ''
  type: Security
  url: https://leadmarina.com/.well-known/security.txt
- group: auth
  href: https://artifacts.apis.io/leadmarina/authentication/leadmarina-authentication.yml
  title: ''
  type: Authentication
  url: authentication/leadmarina-authentication.yml
- group: design
  href: https://artifacts.apis.io/leadmarina/errors/leadmarina-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/leadmarina-problem-types.yml
- group: agent
  href: https://artifacts.apis.io/leadmarina/llms/leadmarina-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/leadmarina-llms.txt
- group: agent
  href: https://artifacts.apis.io/leadmarina/mcp/leadmarina-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/leadmarina-mcp.yml
- group: auth
  href: https://artifacts.apis.io/leadmarina/well-known/leadmarina-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/leadmarina-security.txt
- group: agent
  href: https://artifacts.apis.io/leadmarina/well-known/leadmarina-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/leadmarina-well-known.yml
- group: other
  href: https://artifacts.apis.io/leadmarina/hosts/leadmarina-hosts.yml
  title: ''
  type: Hosts
  url: hosts/leadmarina-hosts.yml
- group: other
  href: https://artifacts.apis.io/leadmarina/vendors/leadmarina-vendors.yml
  title: ''
  type: Vendors
  url: vendors/leadmarina-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://leadmarina.com/terms
- group: operate
  title: ''
  type: Support
  url: https://leadmarina.com/support
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://leadmarina.com/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://leadmarina.com/pricing
- group: start
  title: ''
  type: Login
  url: https://leadmarina.com/login
- group: company
  title: ''
  type: Blog
  url: https://leadmarina.com/blog
- group: docs
  title: ''
  type: APIReference
  url: https://leadmarina.com/docs
- group: auth
  href: https://artifacts.apis.io/leadmarina/security/leadmarina-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/leadmarina-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/leadmarina/security/leadmarina-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/leadmarina-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://leadmarina.com
- group: docs
  title: ''
  type: Documentation
  url: https://leadmarina.com/docs/quick-start
created: '2026-11-08'
description: LeadMarina is a Raft Systems product that provides a local business lead finder for any US city. It offers free verified leads, with email SMTP checks and phone line-type verification. Users can search by niche and receive contact details, owner names, and more, supporting multiple pricing tiers for higher volume access.
image: https://leadmarina.com/opengraph-image?3513e122680bdfd0
jsonld:
- class_count: 19
  name: Leadmarina Context
  property_count: 127
  slug: leadmarina-context
layout: provider
mcp_servers:
- description: Remote MCP server at leadmarina.com requiring an API key.
  name: LeadMarina MCP Server
  slug: leadmarina-mcp-yml
modified: '2026-11-08'
name: LeadMarina
nav: Providers
network: true
overview: 'LeadMarina publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 1 API. Tagged areas include Email Verification, Phone Verification, and Outbound Outreach.


  The LeadMarina catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  LeadMarina''s developer surface includes authentication, support, pricing, engineering blog, API reference, documentation, and 23 more developer resources.'
plans:
- name: LeadMarina Plans Pricing
  plan_count: 5
  slug: leadmarina-plans-pricing
random_paper: 38
rate_limits:
- limit_count: 1
  name: LeadMarina Rate Limits
  slug: leadmarina-rate-limits
rules:
- authorship: generated
  effective_rule_count: 108
  extends:
  - spectral:oas
  name: LeadMarina API Rules
  rule_count: 67
  severity_counts:
    error: 60
    hint: 0
    info: 1
    warn: 6
  slug: leadmarina-rules
score:
  band: developing
  composite: 39.7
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
    base: 38.06
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 39.73
  coverage:
    artifact_dirs: 23
    catalog_earned: 68.8
    catalog_earned_first_party: 20.0
    catalog_gap: 46.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 17.5
    developer_ergonomics: 36.6
    discoverability: 76.7
    operational_transparency: 28.6
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 39.7
  provenance:
    conformance: derived
    mcp: first-party
    skills: derived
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
screenshot: https://apis.io/screenshots/leadmarina/leadmarina-2026-12-08T224208.png
security:
- kind: authentication
  name: LeadMarina Authentication
  slug: leadmarina-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: LeadMarina Domain Security
  slug: leadmarina-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: LeadMarina Vulnerability Disclosure
  slug: leadmarina-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 3
skills:
- name: leadmarina-automation-create-and-manage
  slug: leadmarina-automation-create-and-manage
  url: https://artifacts.apis.io/leadmarina/skills/leadmarina-automation-create-and-manage.md
- name: leadmarina-search-businesses
  slug: leadmarina-search-businesses
  url: https://artifacts.apis.io/leadmarina/skills/leadmarina-search-businesses.md
- name: leadmarina-start-campaign-with-leads
  slug: leadmarina-start-campaign-with-leads
  url: https://artifacts.apis.io/leadmarina/skills/leadmarina-start-campaign-with-leads.md
slug: leadmarina
tags:
- Email Verification
- Phone Verification
- Outbound Outreach
website: https://leadmarina.com
---
