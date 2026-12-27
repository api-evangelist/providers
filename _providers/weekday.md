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
  band: agent-ready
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
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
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
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 37.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 1
  human_in_the_loop: 0
  name: Weekday Agentic Access
  operation_count: 3
  slug: weekday-agentic-access
  summary_line: 3 operations · 1 acting
api_count: 2
apis:
- baseURL: https://prod4.weekday.technology
  baseurl_source: declared
  description: Check the API credit balance.
  name: Weekday Account API
  slug: weekday-account-api
- baseURL: https://prod4.weekday.technology
  baseurl_source: declared
  description: Look up contact details for a person from a LinkedIn profile URL.
  name: Weekday Contact APIs API
  slug: weekday-contact-apis-api
- baseURL: https://prod4.weekday.technology
  baseurl_source: declared
  description: The FetchPersonalEmail API from Weekday, for fetchpersonalemail.
  name: Weekday Fetch Personal Email API
  slug: weekday-fetchpersonalemail-api
- baseURL: https://prod4.weekday.technology
  baseurl_source: declared
  description: The FetchPhoneNumber API from Weekday, for fetchphonenumber.
  name: Weekday Fetch Phone Number API
  slug: weekday-fetchphonenumber-api
- baseURL: https://prod4.weekday.technology
  baseurl_source: declared
  description: The Check Balance API from Weekday, for check balance.
  name: Weekday Check Balance API
  slug: weekday-check-balance-api
artifact_total: 15
common:
- group: build
  href: https://artifacts.apis.io/weekday/mcp/weekday-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/weekday-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/weekday/mcp/weekday-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/weekday-mcp.yml
- group: agent
  href: https://artifacts.apis.io/weekday/agentic-access/weekday-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/weekday-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/weekday/rate-limits/weekday-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/weekday-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/weekday/plans/weekday-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/weekday-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/weekday/rules/weekday-rules.yml
  title: ''
  type: Spectral
  url: rules/weekday-rules.yml
- group: design
  href: https://artifacts.apis.io/weekday/json-ld/weekday-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/weekday-context.jsonld
- group: design
  href: https://artifacts.apis.io/weekday/vocabulary/weekday-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/weekday-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/weekday/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/weekday/data-model/weekday-data-model.yml
  title: ''
  type: DataModel
  url: data-model/weekday-data-model.yml
- group: design
  href: https://artifacts.apis.io/weekday/conventions/weekday-conventions.yml
  title: ''
  type: Conventions
  url: conventions/weekday-conventions.yml
- group: auth
  href: https://artifacts.apis.io/weekday/security/weekday-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/weekday-vulnerability-disclosure.yml
- group: design
  href: https://artifacts.apis.io/weekday/errors/weekday-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/weekday-problem-types.yml
- group: design
  href: https://artifacts.apis.io/weekday/conformance/weekday-conformance.yml
  title: ''
  type: Conformance
  url: conformance/weekday-conformance.yml
- group: other
  href: https://artifacts.apis.io/weekday/overlays/weekday-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/weekday-openapi-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/weekday/llms/weekday-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/weekday-llms.txt
- group: other
  href: https://artifacts.apis.io/weekday/a2a/weekday-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/weekday-a2a.yml
- group: auth
  href: https://artifacts.apis.io/weekday/well-known/weekday-weekday-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/weekday-weekday-security.txt
- group: auth
  href: https://artifacts.apis.io/weekday/well-known/weekday-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/weekday-security.txt
- group: auth
  href: https://artifacts.apis.io/weekday/well-known/weekday-platform-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/weekday-platform-security.txt
- group: auth
  href: https://artifacts.apis.io/weekday/well-known/weekday-jobs-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/weekday-jobs-security.txt
- group: agent
  href: https://artifacts.apis.io/weekday/well-known/weekday-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/weekday-well-known.yml
- group: other
  href: https://artifacts.apis.io/weekday/hosts/weekday-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/weekday-hosts.yml
- group: other
  href: https://artifacts.apis.io/weekday/vendors/weekday-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/weekday-vendors.yml
- group: company
  title: ''
  type: Newsroom
  url: https://www.weekday.works/blog-category/news
- group: auth
  href: https://artifacts.apis.io/weekday/authentication/weekday-authentication.yml
  title: ''
  type: Authentication
  url: authentication/weekday-authentication.yml
- group: auth
  href: https://artifacts.apis.io/weekday/security/weekday-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/weekday-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/weekday/security/weekday-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/weekday-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://weekday.works
- group: docs
  title: ''
  type: Documentation
  url: https://docs.weekday.works/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.weekday.works/api-reference/introduction
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.weekday.works/api-reference/introduction
- group: company
  title: ''
  type: Blog
  url: https://www.weekday.works/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://www.weekday.works/pricing
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.weekday.works/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.weekday.works/terms-of-service
- group: start
  title: ''
  type: Login
  url: https://platform.weekday.works
- group: operate
  title: ''
  type: Support
  url: https://www.weekday.works/contact
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://www.weekday.works/privacy
created: '2026-12-24'
description: Weekday is an AI-powered outbound recruiting company that helps hiring teams source passive candidates. It offers a marketplace subscription with AI smart filters over its talent pool, a contingency model in which a dedicated recruiter finds and schedules interested candidates, and multi-channel outreach by email, WhatsApp and phone. Its Weekday API, available by invitation on paid plans, returns a person's personal email or phone number from a LinkedIn profile URL and reports the account's credit balance.
image: https://firebasestorage.googleapis.com/v0/b/getsocialhire.appspot.com/o/Weekday%20banner.png?alt=media&token=34f4e0b2-295a-41a8-b2ac-80e0206e80af
jsonld:
- class_count: 1
  name: Weekday Context
  property_count: 2
  slug: weekday-context
layout: provider
mcp_servers:
- description: Remote MCP server at docs.weekday.works over HTTP; 3 tools listed.
  name: Weekday API Documentation Docs MCP
  slug: weekday-api-documentation-docs-mcp
modified: '2026-12-24'
name: Weekday
nav: Providers
network: true
overview: 'Weekday publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 5 APIs, including Account API, Contact APIs API, Fetch Personal Email API, and 2 more. Tagged areas include Recruiting, AI Recruiting, Talent Marketplace, Outbound sourcing, and Hiring tools.


  The Weekday catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Weekday''s developer surface includes authentication, documentation, API reference, getting-started guide, engineering blog, pricing, support, and 32 more developer resources.'
plans:
- name: Weekday Plans Pricing
  plan_count: 2
  slug: weekday-plans-pricing
random_paper: 26
rate_limits:
- limit_count: 1
  name: Weekday Rate Limits
  slug: weekday-rate-limits
rules:
- authorship: generated
  effective_rule_count: 83
  extends:
  - spectral:oas
  name: Weekday API Rules
  rule_count: 42
  severity_counts:
    error: 40
    hint: 0
    info: 1
    warn: 1
  slug: weekday-rules
score:
  band: strong
  composite: 54.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.27
      facet: regulatory
      mean: 15.1
      score: 36.9
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 52.15
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 54.72
  coverage:
    artifact_dirs: 24
    catalog_earned: 63.8
    catalog_earned_first_party: 16.0
    catalog_gap: 51.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 53.2
    contract_governance: 22.0
    contract_quality: 67.3
    developer_ergonomics: 48.3
    discoverability: 86.7
    operational_transparency: 28.6
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 5
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 36.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Weekday Authentication
  slug: weekday-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Weekday Domain Security
  slug: weekday-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Weekday Vulnerability Disclosure
  slug: weekday-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 1
skills:
- name: enrich-candidate-contact
  slug: weekday-enrich-candidate-contact
  url: https://artifacts.apis.io/weekday/skills/weekday-enrich-candidate-contact.md
slug: weekday
tags:
- Recruiting
- AI Recruiting
- Talent Marketplace
- Outbound sourcing
- Hiring tools
- Contact Enrichment
website: https://weekday.works
---
