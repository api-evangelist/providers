---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Freemium (free trial) · Open access
  onboarding: open
  pricing: freemium
  public: true
  source:
  - plans
  - authentication
  - security
  trial: true
  try_now: true
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: verified
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: false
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
    openapi_examples: verified
    operation_distinctiveness: na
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
    well_known_catalog: true
  schema_version: '0.2'
  score: 47.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 1
  human_in_the_loop: 0
  name: Fairing Agentic Access
  operation_count: 3
  slug: fairing-agentic-access
  summary_line: 3 operations · 1 acting
api_count: 1
apis:
- baseURL: https://app.fairing.co/api
  baseurl_source: declared
  description: The Questions API from Fairing — 1 operation(s) for questions.
  name: Fairing Questions API
  phrasing_intents:
  - id: retrieve-questions
    intent: List all questions
    question: What questions are available in the Fairing Questions API?
  phrasing_ops: 1
  slug: fairing-questions-api
- baseURL: https://app.fairing.co/api
  baseurl_source: declared
  description: The Responses API from Fairing — 1 operation(s) for responses.
  name: Fairing Responses API
  phrasing_intents:
  - id: retrieve-responses
    intent: List responses to questions
    question: How do I see all the answers people have given to a question?
  phrasing_ops: 1
  slug: fairing-responses-api
- baseURL: https://app.fairing.co/api
  baseurl_source: declared
  description: The Sources API from Fairing — 1 operation(s) for sources.
  name: Fairing Sources API
  phrasing_intents:
  - id: post_sources
    intent: Create a source
    question: How do I create a source for a customer?
  phrasing_ops: 1
  slug: fairing-sources-api
artifact_total: 14
common:
- group: other
  href: https://artifacts.apis.io/fairing/capabilities/fairing-capability-edges.yml
  title: Fairing Business Capability Map
  type: CapabilityMap
  url: capabilities/fairing-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/fairing/agentic-access/fairing-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/fairing-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/fairing/plans/fairing-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/fairing-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/fairing/rules/fairing-rules.yml
  title: ''
  type: Spectral
  url: rules/fairing-rules.yml
- group: agent
  href: https://artifacts.apis.io/fairing/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: operate
  href: https://artifacts.apis.io/fairing/changelog/fairing-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/fairing-changelog.yml
- group: design
  href: https://artifacts.apis.io/fairing/errors/fairing-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/fairing-problem-types.yml
- group: design
  href: https://artifacts.apis.io/fairing/conformance/fairing-conformance.yml
  title: ''
  type: Conformance
  url: conformance/fairing-conformance.yml
- group: agent
  href: https://artifacts.apis.io/fairing/llms/fairing-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/fairing-llms.txt
- group: agent
  href: https://artifacts.apis.io/fairing/mcp/fairing-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/fairing-mcp.yml
- group: agent
  href: https://artifacts.apis.io/fairing/well-known/fairing-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/fairing-well-known.yml
- group: other
  href: https://artifacts.apis.io/fairing/hosts/fairing-hosts.yml
  title: ''
  type: Hosts
  url: hosts/fairing-hosts.yml
- group: other
  href: https://artifacts.apis.io/fairing/vendors/fairing-vendors.yml
  title: ''
  type: Vendors
  url: vendors/fairing-vendors.yml
- group: operate
  title: ''
  type: Support
  url: https://support.fairing.co/
- group: start
  title: ''
  type: Login
  url: https://app.fairing.co/login
- group: operate
  title: ''
  type: ChangeLog
  url: https://docs.fairing.co/docs/release-notes
- group: docs
  title: ''
  type: APIReference
  url: https://docs.fairing.co/reference
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.fairing.co/docs/sdk
- group: docs
  title: ''
  type: Documentation
  url: https://docs.fairing.co/
- group: auth
  href: https://artifacts.apis.io/fairing/security/fairing-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/fairing-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://fairing.co
- group: company
  title: ''
  type: Blog
  url: https://fairing.co/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://fairing.co/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://fairing.co/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://fairing.co/privacy
- group: commercial
  href: https://artifacts.apis.io/fairing/terms/fairing-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/fairing-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/fairing/privacy/fairing-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/fairing-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/fairing/eligibility/fairing-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/fairing-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/fairing/ai-preferences/fairing-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/fairing-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/fairing/data-license/fairing-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/fairing-data-license.yml
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://fairing.co/.well-known/agent-skills/index.json
created: '2026-10-29'
description: Fairing is a post‑purchase attribution platform used by over 3,500 ecommerce brands to understand how customers discovered them, why they bought, and what almost stopped a purchase, by asking brief surveys immediately after checkout. The service provides actionable insights into marketing channels, including AI‑driven attribution, and integrates with Shopify, WooCommerce, Salesforce Commerce Cloud, Recharge and headless stores via a Web SDK. Trusted by thousands of brands, Fairing helps marketers allocate spend more effectively and improve ROI.
finops:
- has_sources: true
  method: derived
  name: Fairing Finops
  primary_unit: ''
  service_category: ''
  slug: fairing-finops
  template: true
image: https://framerusercontent.com/images/YUAqUYpgssxmlILYVvvvc8JaoIA.webp
layout: provider
mcp_servers:
- description: Remote MCP server at docs.fairing.co.
  name: Fairing MCP Server
  slug: fairing-mcp-yml
modified: '2026-10-29'
name: Fairing
nav: Providers
network: true
overview: 'Fairing publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 3 APIs: Questions API, Responses API, and Sources API. Tagged areas include Post-Purchase, Surveys, Marketing, Attribution, and E-Commerce.


  The Fairing catalog on APIs.io includes 1 Spectral governance ruleset.


  Fairing''s developer surface includes changelog, support, API reference, getting-started guide, documentation, engineering blog, pricing, and 24 more developer resources.'
plans:
- name: Fairing Plans Pricing
  plan_count: 9
  slug: fairing-plans-pricing
random_paper: 16
rate_limits:
- limit_count: 0
  name: Fairing Rate Limits
  slug: fairing-rate-limits
rules:
- authorship: generated
  effective_rule_count: 52
  extends:
  - spectral:oas
  name: Fairing API Rules
  rule_count: 11
  severity_counts:
    error: 9
    hint: 0
    info: 1
    warn: 1
  slug: fairing-rules
score:
  band: developing
  composite: 47.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.87
      facet: regulatory
      mean: 15.1
      score: 20.9
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 47.37
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 47.53
  coverage:
    artifact_dirs: 40
    catalog_earned: 53.5
    catalog_earned_first_party: 12.0
    catalog_gap: 61.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 76.6
    contract_governance: 18.2
    contract_quality: 60.0
    developer_ergonomics: 27.2
    discoverability: 85.0
    operational_transparency: 7.1
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 47.5
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 3
    mcp: first-party
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 20.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/fairing/fairing-2026-11-03T131810.png
security:
- kind: authentication
  name: Fairing Authentication
  slug: fairing-authentication
  summary_line: 0 schemes
- kind: domain-security
  name: Fairing Domain Security
  slug: fairing-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 3
skills:
- name: post-sources
  slug: post-sources
  url: https://artifacts.apis.io/fairing/skills/post-sources.md
- name: retrieve-questions
  slug: retrieve-questions
  url: https://artifacts.apis.io/fairing/skills/retrieve-questions.md
- name: retrieve-responses
  slug: retrieve-responses
  url: https://artifacts.apis.io/fairing/skills/retrieve-responses.md
slug: fairing
tags:
- Post-Purchase
- Surveys
- Marketing
- Attribution
- E-Commerce
website: https://fairing.co
---
