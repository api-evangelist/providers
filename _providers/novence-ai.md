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
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: mostly
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 33.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 48
  human_in_the_loop: 3
  name: Novence Agentic Access
  operation_count: 76
  slug: novence-ai-agentic-access
  summary_line: 76 operations · 48 acting · 3 human-in-the-loop
api_count: 1
apis:
- baseURL: https://api.novence.ai
  baseurl_source: declared
  description: The Account API from Novence — 6 operation(s) for account.
  name: Novence Account API
  slug: novence-ai-account-api
- baseURL: https://api.novence.ai
  baseurl_source: declared
  description: The Api Keys API from Novence — 2 operation(s) for api keys.
  name: Novence Api Keys API
  slug: novence-ai-api-keys-api
- baseURL: https://api.novence.ai
  baseurl_source: declared
  description: The Auth API from Novence — 5 operation(s) for auth.
  name: Novence Auth API
  slug: novence-ai-auth-api
- baseURL: https://api.novence.ai
  baseurl_source: declared
  description: The Billing API from Novence — 5 operation(s) for billing.
  name: Novence Billing API
  slug: novence-ai-billing-api
- baseURL: https://api.novence.ai
  baseurl_source: declared
  description: The Bootstrap API from Novence — 1 operation(s) for bootstrap.
  name: Novence Bootstrap API
  slug: novence-ai-bootstrap-api
- baseURL: https://api.novence.ai
  baseurl_source: declared
  description: The Demo API from Novence — 1 operation(s) for demo.
  name: Novence Demo API
  slug: novence-ai-demo-api
- baseURL: https://api.novence.ai
  baseurl_source: declared
  description: The Health API from Novence — 2 operation(s) for health.
  name: Novence Health API
  slug: novence-ai-health-api
- baseURL: https://api.novence.ai
  baseurl_source: declared
  description: The Invites API from Novence — 1 operation(s) for invites.
  name: Novence Invites API
  slug: novence-ai-invites-api
- baseURL: https://api.novence.ai
  baseurl_source: declared
  description: The Llms.txt API from Novence — 1 operation(s) for llms.txt.
  name: Novence Llms.txt API
  slug: novence-ai-llms-txt-api
- baseURL: https://api.novence.ai
  baseurl_source: declared
  description: The Openapi.yaml API from Novence — 1 operation(s) for openapi.yaml.
  name: Novence Openapi.yaml API
  slug: novence-ai-openapi-yaml-api
- baseURL: https://api.novence.ai
  baseurl_source: declared
  description: The Projects API from Novence — 29 operation(s) for projects.
  name: Novence Projects API
  slug: novence-ai-projects-api
- baseURL: https://api.novence.ai
  baseurl_source: declared
  description: The Public API from Novence — 3 operation(s) for public.
  name: Novence Public API
  slug: novence-ai-public-api
- baseURL: https://api.novence.ai
  baseurl_source: declared
  description: The Publish Html API from Novence — 1 operation(s) for publish html.
  name: Novence Publish Html API
  slug: novence-ai-publish-html-api
artifact_total: 26
common:
- group: other
  href: https://artifacts.apis.io/novence-ai/capabilities/novence-ai-capability-edges.yml
  title: Novence Business Capability Map
  type: CapabilityMap
  url: capabilities/novence-ai-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/novence-ai/agentic-access/novence-ai-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/novence-ai-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/novence-ai/plans/novence-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/novence-ai-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/novence-ai/rules/novence-ai-rules.yml
  title: ''
  type: Spectral
  url: rules/novence-ai-rules.yml
- group: design
  href: https://artifacts.apis.io/novence-ai/json-ld/novence-ai-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/novence-ai-context.jsonld
- group: design
  href: https://artifacts.apis.io/novence-ai/vocabulary/novence-ai-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/novence-ai-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/novence-ai/data-model/novence-ai-data-model.yml
  title: ''
  type: DataModel
  url: data-model/novence-ai-data-model.yml
- group: auth
  title: ''
  type: Compliance
  url: https://novence.ai/security
- group: design
  href: https://artifacts.apis.io/novence-ai/errors/novence-ai-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/novence-ai-problem-types.yml
- group: design
  href: https://artifacts.apis.io/novence-ai/conformance/novence-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/novence-ai-conformance.yml
- group: agent
  href: https://artifacts.apis.io/novence-ai/llms/novence-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/novence-ai-llms.txt
- group: other
  href: https://artifacts.apis.io/novence-ai/hosts/novence-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/novence-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/novence-ai/vendors/novence-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/novence-ai-vendors.yml
- group: build
  href: https://artifacts.apis.io/novence-ai/packages/novence-ai-packages.yml
  title: ''
  type: Packages
  url: packages/novence-ai-packages.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://novence.ai/status
- group: auth
  title: ''
  type: Security
  url: https://novence.ai/security
- group: build
  title: ''
  type: SDKs
  url: https://novence.ai/sdk
- group: commercial
  title: ''
  type: Pricing
  url: https://novence.ai/pricing
- group: start
  title: ''
  type: DeveloperPortal
  url: https://api.novence.ai`
- group: auth
  href: https://artifacts.apis.io/novence-ai/authentication/novence-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/novence-ai-authentication.yml
- group: auth
  href: https://artifacts.apis.io/novence-ai/security/novence-ai-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/novence-ai-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/novence-ai/security/novence-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/novence-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://novence.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://novence.ai/docs
- group: docs
  title: ''
  type: APIReference
  url: https://novence.ai/openapi.yaml
- group: start
  title: ''
  type: GettingStarted
  url: https://novence.ai/docs#quickstart
- group: operate
  title: ''
  type: Support
  url: https://novence.ai/faq
- group: company
  title: ''
  type: Blog
  url: https://novence.ai/blog
- group: commercial
  title: ''
  type: TermsOfService
  url: https://novence.ai/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://novence.ai/privacy
created: '2026-11-19'
description: Novence provides AI‑powered website hosting for HTML/CSS/JS sites, enabling businesses, portfolios, and landing pages to be published directly from AI assistants via simple prompts. The platform offers custom domains, free SSL, and a suite of developer tools including CLI, SDKs, and integration guides for Claude, Cursor, Grok Build, and ChatGPT. Novence aims to simplify site deployment for creators and agencies, supporting various hosting plans from free custom domains to small‑business and portfolio solutions.
image: https://novence.ai/og.png
json_schemas:
- name: ApiKey
  property_count: 10
  slug: novence-ai-api-key
- name: ChecksResults
  property_count: 7
  slug: novence-ai-checks-results
- name: Deployment
  property_count: 12
  slug: novence-ai-deployment
- name: Project
  property_count: 14
  slug: novence-ai-project
- name: SignupAttribution
  property_count: 12
  slug: novence-ai-signup-attribution
- name: SpendLimitStatus
  property_count: 10
  slug: novence-ai-spend-limit-status
jsonld:
- class_count: 19
  name: Novence Ai Context
  property_count: 105
  slug: novence-ai-context
layout: provider
modified: '2026-11-19'
name: Novence
nav: Providers
network: true
overview: 'Novence publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 13 APIs, including Account API, Api Keys API, Auth API, and 10 more. Tagged areas include Company, Hosting, Artificial Intelligence, Websites, and Developer Tools.


  The Novence catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Novence''s developer surface includes pricing, authentication, documentation, API reference, getting-started guide, support, engineering blog, and 23 more developer resources.'
plans:
- name: Novence Plans Pricing
  plan_count: 3
  slug: novence-ai-plans-pricing
random_paper: 37
rules:
- authorship: generated
  effective_rule_count: 80
  extends:
  - spectral:oas
  name: Novence API Rules
  rule_count: 39
  severity_counts:
    error: 32
    hint: 0
    info: 1
    warn: 6
  slug: novence-ai-rules
score:
  band: strong
  composite: 59.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.92
      facet: regulatory
      mean: 15.1
      score: 27.9
      weight: 0.15
    - against: peer mean
      contribution: 3.18
      facet: upsert
      mean: 7.06
      score: 38.9
      weight: 0.1
    base: 54.06
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 59.16
  coverage:
    artifact_dirs: 24
    catalog_earned: 74.8
    catalog_earned_first_party: 12.0
    catalog_gap: 40.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 63.8
    contract_governance: 22.0
    contract_quality: 66.5
    developer_ergonomics: 58.1
    discoverability: 73.2
    operational_transparency: 23.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 59.2
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 13
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 27.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 38.9
security:
- kind: authentication
  name: Novence Authentication
  slug: novence-ai-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Novence Domain Security
  slug: novence-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Novence Trust Center
  slug: novence-ai-trust-center
  summary_line: SOC 2
slug: novence-ai
tags:
- Company
- Hosting
- Artificial Intelligence
- Websites
- Developer Tools
website: https://novence.ai/
---
