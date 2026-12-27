---
access_model:
  confidence: high
  label: Freemium
  onboarding: unknown
  pricing: freemium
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
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 31.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 24
  human_in_the_loop: 2
  name: Templated Agentic Access
  operation_count: 40
  slug: templated-email-agentic-access
  summary_line: 40 operations · 24 acting · 2 human-in-the-loop
api_count: 1
apis:
- baseURL: https://app.templated.email/api
  baseurl_source: declared
  description: Account listing and details
  name: Templated Accounts API
  slug: templated-email-accounts-api
- baseURL: https://app.templated.email/api
  baseurl_source: declared
  description: AI-powered template generation
  name: Templated AI API
  slug: templated-email-ai-api
- baseURL: https://app.templated.email/api
  baseurl_source: declared
  description: Bearer credentials for server-to-server API access
  name: Templated API Keys API
  slug: templated-email-api-keys-api
- baseURL: https://app.templated.email/api
  baseurl_source: declared
  description: Brand identity management
  name: Templated Brand Kit API
  slug: templated-email-brand-kit-api
- baseURL: https://app.templated.email/api
  baseurl_source: declared
  description: Custom font upload and Google Fonts
  name: Templated Fonts API
  slug: templated-email-fonts-api
- baseURL: https://app.templated.email/api
  baseurl_source: declared
  description: Image upload and management
  name: Templated Images API
  slug: templated-email-images-api
- baseURL: https://app.templated.email/api
  baseurl_source: declared
  description: ESP integrations (Mailchimp, Klaviyo, Constant Contact, Campaign Monitor)
  name: Templated Integrations API
  slug: templated-email-integrations-api
- baseURL: https://app.templated.email/api
  baseurl_source: declared
  description: Account member listing
  name: Templated Members API
  slug: templated-email-members-api
- baseURL: https://app.templated.email/api
  baseurl_source: declared
  description: Email template CRUD operations
  name: Templated Templates API
  slug: templated-email-templates-api
- baseURL: https://app.templated.email/api
  baseurl_source: declared
  description: Test sends and email client compatibility
  name: Templated Testing API
  slug: templated-email-testing-api
- baseURL: https://app.templated.email/api
  baseurl_source: declared
  description: Unsplash photo integration
  name: Templated Unsplash API
  slug: templated-email-unsplash-api
- baseURL: https://app.templated.email/api
  baseurl_source: declared
  description: Child accounts under a parent account
  name: Templated Subaccounts API
  slug: templated-email-subaccounts-api
artifact_total: 31
common:
- group: other
  href: https://artifacts.apis.io/templated-email/capabilities/templated-email-capability-edges.yml
  title: Templated Business Capability Map
  type: CapabilityMap
  url: capabilities/templated-email-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/templated-email/agentic-access/templated-email-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/templated-email-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/templated-email/rate-limits/templated-email-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/templated-email-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/templated-email/plans/templated-email-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/templated-email-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/templated-email/rules/templated-email-rules.yml
  title: ''
  type: Spectral
  url: rules/templated-email-rules.yml
- group: design
  href: https://artifacts.apis.io/templated-email/json-ld/templated-email-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/templated-email-context.jsonld
- group: design
  href: https://artifacts.apis.io/templated-email/vocabulary/templated-email-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/templated-email-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/templated-email/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/templated-email/data-model/templated-email-data-model.yml
  title: ''
  type: DataModel
  url: data-model/templated-email-data-model.yml
- group: operate
  href: https://artifacts.apis.io/templated-email/changelog/templated-email-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/templated-email-changelog.yml
- group: auth
  href: https://artifacts.apis.io/templated-email/authentication/templated-email-authentication.yml
  title: ''
  type: Authentication
  url: authentication/templated-email-authentication.yml
- group: design
  href: https://artifacts.apis.io/templated-email/errors/templated-email-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/templated-email-problem-types.yml
- group: design
  href: https://artifacts.apis.io/templated-email/conformance/templated-email-conformance.yml
  title: ''
  type: Conformance
  url: conformance/templated-email-conformance.yml
- group: agent
  href: https://artifacts.apis.io/templated-email/llms/templated-email-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/templated-email-llms.txt
- group: other
  href: https://artifacts.apis.io/templated-email/hosts/templated-email-hosts.yml
  title: ''
  type: Hosts
  url: hosts/templated-email-hosts.yml
- group: other
  href: https://artifacts.apis.io/templated-email/vendors/templated-email-vendors.yml
  title: ''
  type: Vendors
  url: vendors/templated-email-vendors.yml
- group: commercial
  title: ''
  type: Pricing
  url: https://templated.email/pricing.html
- group: start
  title: ''
  type: Login
  url: https://app.templated.email/login
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.templated.email
- group: operate
  title: ''
  type: ChangeLog
  url: https://developer.templated.email/docs/changelog
- group: company
  title: ''
  type: Blog
  url: https://templated.email/blog/
- group: start
  title: ''
  type: GettingStarted
  url: https://developer.templated.email/docs/getting-started/overview
- group: docs
  title: ''
  type: Documentation
  url: https://developer.templated.email/
- group: docs
  title: ''
  type: APIReference
  url: https://developer.templated.email/api-reference
- group: auth
  href: https://artifacts.apis.io/templated-email/security/templated-email-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/templated-email-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://templated.email/
created: '2026-11-26'
description: Templated provides an AI‑powered platform for creating, editing, and exporting email templates. Its drag‑and‑drop editor, brand kit, and HTML import let marketers design responsive emails quickly, while one‑click integrations with Mailchimp, SendGrid, and Klaviyo enable seamless deployment. The service offers a free tier to start, with paid plans adding advanced AI suggestions, team collaboration, and premium support.
image: https://templated.email/og-image.png
json_schemas:
- name: ApiKeySummary
  property_count: 8
  slug: templated-email-api-key-summary
- name: BrandKit
  property_count: 12
  slug: templated-email-brand-kit
- name: Font
  property_count: 9
  slug: templated-email-font
- name: GuidedBrief
  property_count: 7
  slug: templated-email-guided-brief
- name: TemplateInput
  property_count: 10
  slug: templated-email-template-input
- name: Template
  property_count: 12
  slug: templated-email-template
jsonld:
- class_count: 14
  name: Templated Email Context
  property_count: 63
  slug: templated-email-context
layout: provider
modified: '2026-11-26'
name: Templated
nav: Providers
network: true
overview: 'Templated publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 12 APIs, including Accounts API, AI API, API Keys API, and 9 more. Tagged areas include Email, Artificial Intelligence, Marketing, Templates, and Software-as-a-Service.


  The Templated catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Templated''s developer surface includes changelog, authentication, pricing, engineering blog, getting-started guide, documentation, API reference, and 19 more developer resources.'
plans:
- name: Templated Plans Pricing
  plan_count: 3
  slug: templated-email-plans-pricing
random_paper: 5
rate_limits:
- limit_count: 5
  name: Templated Rate Limits
  slug: templated-email-rate-limits
rules:
- authorship: generated
  effective_rule_count: 100
  extends:
  - spectral:oas
  name: Templated API Rules
  rule_count: 59
  severity_counts:
    error: 52
    hint: 0
    info: 3
    warn: 4
  slug: templated-email-rules
score:
  band: developing
  composite: 54.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.38
      facet: regulatory
      mean: 15.1
      score: 12.6
      weight: 0.15
    - against: peer mean
      contribution: 1.51
      facet: upsert
      mean: 7.06
      score: 22.2
      weight: 0.1
    base: 53.13
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 54.27
  coverage:
    artifact_dirs: 28
    catalog_earned: 86.8
    catalog_earned_first_party: 24.0
    catalog_gap: 28.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 44.7
    contract_governance: 22.0
    contract_quality: 72.3
    developer_ergonomics: 52.9
    discoverability: 73.2
    operational_transparency: 42.9
  previous_composite: 54.3
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 12
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 12.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 22.2
security:
- kind: authentication
  name: Templated Authentication
  slug: templated-email-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Templated Domain Security
  slug: templated-email-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 6
skills:
- name: templated-email-brand-kit-management
  slug: templated-email-brand-kit-management
  url: https://artifacts.apis.io/templated-email/skills/templated-email-brand-kit-management.md
- name: templated-email-create-and-retrieve-template
  slug: templated-email-create-and-retrieve-template
  url: https://artifacts.apis.io/templated-email/skills/templated-email-create-and-retrieve-template.md
- name: templated-email-manage-member-role
  slug: templated-email-manage-member-role
  url: https://artifacts.apis.io/templated-email/skills/templated-email-manage-member-role.md
- name: templated-email-push-template
  slug: templated-email-push-template
  url: https://artifacts.apis.io/templated-email/skills/templated-email-push-template.md
- name: templated-email-sub-accounts-create-and-list
  slug: templated-email-sub-accounts-create-and-list
  url: https://artifacts.apis.io/templated-email/skills/templated-email-sub-accounts-create-and-list.md
- name: templated-email-sub-accounts-management
  slug: templated-email-sub-accounts-management
  url: https://artifacts.apis.io/templated-email/skills/templated-email-sub-accounts-management.md
slug: templated-email
tags:
- Email
- Artificial Intelligence
- Marketing
- Templates
- Software-as-a-Service
website: https://templated.email/
---
