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
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: open
    cli: na
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: paginated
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
  score: 46.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 1
  human_in_the_loop: 0
  name: Cygnify Agentic Access
  operation_count: 4
  slug: cygnify-io-agentic-access
  summary_line: 4 operations · 1 acting
api_count: 1
apis:
- description: Public, read-only MCP server over Streamable HTTP with no authentication. Tools check a hiring plan against recruiter capacity, model the candidates and hours a hiring funnel needs, size interviewer l
  name: Cygnify Recruiting Capacity MCP Server
  slug: recruiting-capacity-mcp
- baseURL: https://www.cygnify.io
  baseurl_source: declared
  description: The Ploy Ai API from Cygnify, for ploy ai.
  name: Cygnify Ploy Ai API
  slug: cygnify-io-ploy-ai-api
- baseURL: https://www.cygnify.io
  baseurl_source: declared
  description: The .well Known API from Cygnify, for .well known.
  name: Cygnify .well Known API
  slug: cygnify-io-well-known-api
artifact_total: 15
common:
- group: agent
  href: https://artifacts.apis.io/cygnify-io/agentic-access/cygnify-io-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/cygnify-io-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/cygnify-io/rate-limits/cygnify-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/cygnify-io-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/cygnify-io/plans/cygnify-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/cygnify-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/cygnify-io/rules/cygnify-io-rules.yml
  title: ''
  type: Spectral
  url: rules/cygnify-io-rules.yml
- group: design
  href: https://artifacts.apis.io/cygnify-io/json-ld/cygnify-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/cygnify-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/cygnify-io/vocabulary/cygnify-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/cygnify-io-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/cygnify-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/cygnify-io/data-model/cygnify-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/cygnify-io-data-model.yml
- group: design
  href: https://artifacts.apis.io/cygnify-io/conventions/cygnify-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/cygnify-io-conventions.yml
- group: auth
  href: https://artifacts.apis.io/cygnify-io/security/cygnify-io-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/cygnify-io-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/cygnify-io/authentication/cygnify-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/cygnify-io-authentication.yml
- group: design
  href: https://artifacts.apis.io/cygnify-io/lifecycle/cygnify-io-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/cygnify-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/cygnify-io/errors/cygnify-io-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/cygnify-io-error-codes.yml
- group: design
  href: https://artifacts.apis.io/cygnify-io/errors/cygnify-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/cygnify-io-problem-types.yml
- group: design
  href: https://artifacts.apis.io/cygnify-io/conformance/cygnify-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/cygnify-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/cygnify-io/llms/cygnify-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/cygnify-io-llms.txt
- group: build
  href: https://artifacts.apis.io/cygnify-io/mcp/cygnify-io-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/cygnify-io-tool-crosswalk.yml
- group: auth
  href: https://artifacts.apis.io/cygnify-io/well-known/cygnify-io-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/cygnify-io-security.txt
- group: auth
  href: https://artifacts.apis.io/cygnify-io/well-known/cygnify-io-cygnify-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/cygnify-io-cygnify-security.txt
- group: agent
  href: https://artifacts.apis.io/cygnify-io/well-known/cygnify-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/cygnify-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/cygnify-io/hosts/cygnify-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/cygnify-io-hosts.yml
- group: other
  href: https://artifacts.apis.io/cygnify-io/vendors/cygnify-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/cygnify-io-vendors.yml
- group: auth
  href: https://artifacts.apis.io/cygnify-io/security/cygnify-io-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/cygnify-io-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/cygnify-io/security/cygnify-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/cygnify-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://cygnify.io/
- group: docs
  title: ''
  type: Documentation
  url: https://www.cygnify.io/docs
- group: operate
  title: ''
  type: HelpCenter
  url: https://docs.cygnify.io/
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.cygnify.io/getting-started/interviewer/
- group: company
  title: ''
  type: Blog
  url: https://www.cygnify.io/blog
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.cygnify.io/data-privacy-policy
- group: operate
  title: ''
  type: Support
  url: https://www.cygnify.io/contact-us
- group: start
  title: ''
  type: Login
  url: https://app.cygnify.io/
- group: operate
  title: ''
  type: FAQ
  url: https://www.cygnify.io/faq
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://www.cygnify.io/data-privacy-policy
created: '2026-12-24'
description: 'Cygnify (Cygnify Pte Ltd) provides AI-native Elastic RPO: managed recruiting capacity for technology and go-to-market hiring that scales up or down monthly, sold as a flat monthly subscription with no placement fees. For software and AI agents it publishes a public, read-only MCP server (recruiting capacity gap, cost per hire, agency placement fees, hiring funnel and interviewer capacity models, recruiter interview kits, content search and a booking link) and an anonymous search-and-ask API over its published pages, both with no sign-in, plus llms.txt, an RFC 9727 API catalog, an MCP server card and an Agent Skill under /.well-known/.'
image: https://cdn.ploy.ai/031f2370-4d39-4864-97c8-4d6386c00e64/user/cbe0ced8-cygnify-site-default-og.webp
json_schemas:
- name: Answer
  property_count: 4
  slug: cygnify-io-answer
- name: SearchResults
  property_count: 3
  slug: cygnify-io-search-results
jsonld:
- class_count: 3
  name: Cygnify Io Context
  property_count: 8
  slug: cygnify-io-context
layout: provider
mcp_servers:
- description: Remote MCP server at www.cygnify.io over streamable HTTP; 8 tools listed.
  name: Cygnify recruiting capacity tools
  slug: io-cygnify-recruiting-capacity
modified: '2026-12-24'
name: Cygnify
nav: Providers
network: true
overview: 'Cygnify publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 3 APIs, including Ploy Ai API, .well Known API, and 1 more. Tagged areas include Company, Recruiting, Recruitment Process Outsourcing, Talent Acquisition, and Hiring.


  The Cygnify catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Cygnify''s developer surface includes authentication, documentation, getting-started guide, engineering blog, support, FAQ, and 28 more developer resources.'
plans:
- name: Cygnify Plans Pricing
  plan_count: 1
  slug: cygnify-io-plans-pricing
random_paper: 22
rate_limits:
- limit_count: 1
  name: Cygnify Rate Limits
  slug: cygnify-io-rate-limits
rules:
- authorship: generated
  effective_rule_count: 81
  extends:
  - spectral:oas
  name: Cygnify API Rules
  rule_count: 40
  severity_counts:
    error: 38
    hint: 0
    info: 1
    warn: 1
  slug: cygnify-io-rules
score:
  band: developing
  composite: 47.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.81
      facet: regulatory
      mean: 18.8
      score: 30.9
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 46.32
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 47.43
  coverage:
    artifact_dirs: 24
    catalog_earned: 72.8
    catalog_earned_first_party: 16.0
    catalog_gap: 42.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 36.2
    contract_governance: 22.0
    contract_quality: 59.7
    developer_ergonomics: 46.5
    discoverability: 85.0
    operational_transparency: 28.6
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 2
    mcp: first-party
    skills: first-party
  regulatory:
    applies: true
    matched_via: weak_tags
    regime: Employment & Payroll
    regime_id: employment_payroll
    score: 30.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Cygnify Authentication
  slug: cygnify-io-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Cygnify Domain Security
  slug: cygnify-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Cygnify Vulnerability Disclosure
  slug: cygnify-io-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 1
skills:
- name: cygnify-io-search-and-ask
  slug: cygnify-io-search-and-ask
  url: https://artifacts.apis.io/cygnify-io/skills/cygnify-io-search-and-ask.md
slug: cygnify-io
tags:
- Company
- Recruiting
- Recruitment Process Outsourcing
- Talent Acquisition
- Hiring
- Human Resources
- MCP
- AI Agents
website: https://cygnify.io/
---
