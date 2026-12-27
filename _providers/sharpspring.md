---
access_model:
  confidence: medium
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
  public: false
  source:
  - authentication
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: documented
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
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
    well_known_catalog: false
  schema_version: '0.2'
  score: 24.6
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: The SharpSpring (Constant Contact Lead Gen & CRM) Open API — a single HTTPS POST endpoint that accepts a JSON envelope of method, params and id, very similar to JSON-RPC. Version v1 resolves timestamp
  name: SharpSpring Open API
  slug: open-api
artifact_total: 8
asyncapis:
- description: ''
  name: Sharpspring Postbacks Webhooks
  slug: sharpspring-postbacks-webhooks
common:
- group: auth
  href: https://artifacts.apis.io/sharpspring/security/sharpspring-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/sharpspring-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://sharpspring.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://knowledgebase.constantcontact.com/lead-gen-crm/articles/KnowledgeBase/50374-Understanding-Lead-Gen--CRM-Open-API-Overview?lang=en_US
- group: docs
  title: ''
  type: Documentation
  url: https://knowledgebase.constantcontact.com/lead-gen-crm/articles/KnowledgeBase/50374-Understanding-Lead-Gen--CRM-Open-API-Overview?lang=en_US
- group: docs
  title: ''
  type: APIReference
  url: https://knowledgebase.constantcontact.com/lead-gen-crm/articles/KnowledgeBase/50564-Understanding-Lead-Gen--CRM-Open-API-Methods?lang=en_US
- group: start
  title: ''
  type: GettingStarted
  url: https://knowledgebase.constantcontact.com/lead-gen-crm/articles/KnowledgeBase/50404-Understanding-Lead-Gen-CRM-Open-API-Example-Code?lang=en_US
- group: operate
  title: ''
  type: Support
  url: https://sharpspring.com/customer-support/
- group: operate
  title: ''
  type: HelpCenter
  url: https://knowledgebase.constantcontact.com/lead-gen-crm?lang=en_US
- group: company
  title: ''
  type: Blog
  url: https://www.constantcontact.com/blog/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/sharpspring
- group: operate
  title: ''
  type: StatusPage
  url: https://status.sharpspring.com/
- group: commercial
  title: ''
  type: Pricing
  url: https://sharpspring.com/agency-pricing/
- group: start
  title: ''
  type: SignUp
  url: https://www.constantcontact.com/signup/lead-gen-crm/demo
- group: start
  title: ''
  type: Login
  url: https://api.sharpspring.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.constantcontact.com/legal/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.constantcontact.com/legal/privacy-notice
- group: auth
  title: ''
  type: Security
  url: https://www.constantcontact.com/disclosure
- group: build
  title: ''
  type: Integrations
  url: https://sharpspring.com/app-marketplace/
- group: agent
  href: https://artifacts.apis.io/sharpspring/well-known/sharpspring-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/sharpspring-well-known.yml
- group: auth
  href: https://artifacts.apis.io/sharpspring/well-known/sharpspring-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/sharpspring-security.txt
- group: agent
  href: https://artifacts.apis.io/sharpspring/llms/sharpspring-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/sharpspring-llms.txt
- group: auth
  href: https://artifacts.apis.io/sharpspring/authentication/sharpspring-authentication.yml
  title: ''
  type: Authentication
  url: authentication/sharpspring-authentication.yml
- group: design
  href: https://artifacts.apis.io/sharpspring/conventions/sharpspring-conventions.yml
  title: ''
  type: Conventions
  url: conventions/sharpspring-conventions.yml
- group: design
  href: https://artifacts.apis.io/sharpspring/errors/sharpspring-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/sharpspring-problem-types.yml
- group: operate
  href: https://artifacts.apis.io/sharpspring/rate-limits/sharpspring-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/sharpspring-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/sharpspring/plans/sharpspring-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/sharpspring-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/sharpspring/lifecycle/sharpspring-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/sharpspring-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/sharpspring/conformance/sharpspring-conformance.yml
  title: ''
  type: Conformance
  url: conformance/sharpspring-conformance.yml
- group: design
  href: https://artifacts.apis.io/sharpspring/data-model/sharpspring-data-model.yml
  title: ''
  type: DataModel
  url: data-model/sharpspring-data-model.yml
- group: build
  href: https://artifacts.apis.io/sharpspring/packages/sharpspring-packages.yml
  title: ''
  type: Packages
  url: packages/sharpspring-packages.yml
- group: design
  href: https://artifacts.apis.io/sharpspring/asyncapi/sharpspring-postbacks-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/sharpspring-postbacks-webhooks.yml
- group: auth
  href: https://artifacts.apis.io/sharpspring/security/sharpspring-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/sharpspring-vulnerability-disclosure.yml
created: '2026-08-12'
description: SharpSpring — now sold as Constant Contact Lead Gen & CRM after Constant Contact acquired the company in 2021 — is a marketing automation and CRM platform for small businesses and digital marketing agencies, covering email marketing, landing pages, forms, visual automation workflows, social management, campaign tracking, lead scoring and a built-in sales CRM. Its developer surface is the SharpSpring Open API, a JSON-RPC-style HTTPS POST endpoint at api.sharpspring.com/pubapi/ that exposes roughly 120 published methods over leads, accounts, opportunities, campaigns, deal stages, emails, email jobs, lists and list members, fields, folders, notes, products and tasks. Authentication is a static account ID plus secret key generated in the application; there is no OAuth, no scopes and no OpenAPI description. Event delivery is handled by workflow and form Postback URLs rather than a webhook subscription API.
finops:
- has_sources: true
  method: derived
  name: SharpSpring Finops
  primary_unit: ''
  service_category: ''
  slug: sharpspring-finops
  template: true
image: https://sharpspring.com/wp-content/uploads/2021/10/SharpSpring-From-CTCT-Logo-RGB-Color-1200.png
layout: provider
modified: '2026-08-12'
name: SharpSpring
nav: Providers
network: true
overview: 'SharpSpring is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Marketing, Marketing Automation, CRM, and Email Marketing.


  The SharpSpring catalog on APIs.io includes 1 event-driven AsyncAPI specification.


  SharpSpring''s developer surface includes documentation, API reference, getting-started guide, support, engineering blog, pricing, signup flow, and 25 more developer resources.'
plans:
- name: SharpSpring Plans Pricing
  plan_count: 0
  slug: sharpspring-plans-pricing
random_paper: 1
rate_limits:
- limit_count: 5
  name: SharpSpring Rate Limits
  slug: sharpspring-rate-limits
score:
  band: developing
  composite: 46.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.37
      facet: regulatory
      mean: 15.1
      score: 30.9
      weight: 0.15
    base: 43.66
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 46.03
  coverage:
    artifact_dirs: 22
    catalog_earned: 49.0
    catalog_earned_first_party: 12.0
    catalog_gap: 66.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 36.2
    contract_governance: 4.5
    contract_quality: 39.0
    developer_ergonomics: 55.8
    discoverability: 66.1
    operational_transparency: 64.3
  previous_composite: 46.0
  provenance:
    conformance: derived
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
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/sharpspring/sharpspring-2026-08-17T081825.png
security:
- kind: authentication
  name: SharpSpring Authentication
  slug: sharpspring-authentication
  summary_line: apiKey · 2 schemes
- kind: domain-security
  name: SharpSpring Domain Security
  slug: sharpspring-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: SharpSpring Vulnerability Disclosure
  slug: sharpspring-vulnerability-disclosure
  summary_line: Hackerone · security.txt · contact published
slug: sharpspring
tags:
- Company
- Marketing
- Marketing Automation
- CRM
- Email Marketing
- Sales
- Leads
- Campaigns
- Automation
- Software-as-a-Service
website: https://sharpspring.com/
---
