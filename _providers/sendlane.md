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
  dimensions:
    agent_card: false
    agent_skills: derived
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: documented
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_server: false
    mcp_tool_quality: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    pagination_ratio: paginated
    protected_resource_metadata: false
    rate_limit_signal: documented
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 28.8
  scored_at: '2026-11-28'
api_count: 2
apis:
- baseURL: https://api.sendlane.com/v2
  baseurl_source: declared
  description: The Automations API from Sendlane — 1 operation(s) for automations.
  name: Sendlane Automations API
  slug: sendlane-automations-api
- baseURL: https://api.sendlane.com/v2
  baseurl_source: declared
  description: The Campaigns API from Sendlane — 3 operation(s) for campaigns.
  name: Sendlane Campaigns API
  slug: sendlane-campaigns-api
- baseURL: https://api.sendlane.com/v2
  baseurl_source: declared
  description: The Contacts API from Sendlane — 18 operation(s) for contacts.
  name: Sendlane Contacts API
  slug: sendlane-contacts-api
- baseURL: https://api.sendlane.com/v2
  baseurl_source: declared
  description: The Custom Fields API from Sendlane — 2 operation(s) for custom fields.
  name: Sendlane Custom Fields API
  slug: sendlane-custom-fields-api
- baseURL: https://api.sendlane.com/v2
  baseurl_source: declared
  description: The Custom Integration Events API from Sendlane — 2 operation(s) for custom integration events.
  name: Sendlane Custom Integration Events API
  slug: sendlane-custom-integration-events-api
- baseURL: https://api.sendlane.com/v2
  baseurl_source: declared
  description: The Custom Integration Webhooks API from Sendlane — 9 operation(s) for custom integration webhooks.
  name: Sendlane Custom Integration Webhooks API
  slug: sendlane-custom-integration-webhooks-api
- baseURL: https://api.sendlane.com/v2
  baseurl_source: declared
  description: The Custom Integrations API from Sendlane — 2 operation(s) for custom integrations.
  name: Sendlane Custom Integrations API
  slug: sendlane-custom-integrations-api
- baseURL: https://api.sendlane.com/v2
  baseurl_source: declared
  description: The List Contacts API from Sendlane — 2 operation(s) for list contacts.
  name: Sendlane List Contacts API
  slug: sendlane-list-contacts-api
- baseURL: https://api.sendlane.com/v2
  baseurl_source: declared
  description: The Lists API from Sendlane — 3 operation(s) for lists.
  name: Sendlane Lists API
  slug: sendlane-lists-api
- baseURL: https://api.sendlane.com/v2
  baseurl_source: declared
  description: The Segments API from Sendlane — 3 operation(s) for segments.
  name: Sendlane Segments API
  slug: sendlane-segments-api
- baseURL: https://api.sendlane.com/v2
  baseurl_source: declared
  description: The Senders API from Sendlane — 2 operation(s) for senders.
  name: Sendlane Senders API
  slug: sendlane-senders-api
- baseURL: https://api.sendlane.com/v2
  baseurl_source: declared
  description: The SMS API from Sendlane — 3 operation(s) for sms.
  name: Sendlane SMS API
  slug: sendlane-sms-api
- baseURL: https://api.sendlane.com/v2
  baseurl_source: declared
  description: The Suppression API from Sendlane — 3 operation(s) for suppression.
  name: Sendlane Suppression API
  slug: sendlane-suppression-api
- baseURL: https://api.sendlane.com/v2
  baseurl_source: declared
  description: The Tags API from Sendlane — 3 operation(s) for tags.
  name: Sendlane Tags API
  slug: sendlane-tags-api
artifact_total: 28
asyncapis:
- description: ''
  name: Sendlane Webhooks
  slug: sendlane-webhooks
collections:
- collection_type: open
  name: Api Reference
  slug: open-sendlane
common:
- group: other
  href: https://artifacts.apis.io/sendlane/capabilities/sendlane-capability-edges.yml
  title: ''
  type: CapabilityMap
  url: capabilities/sendlane-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/sendlane/overlays/sendlane-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/sendlane-openapi-overlay.yaml
- group: auth
  href: https://artifacts.apis.io/sendlane/authentication/sendlane-authentication.yml
  title: ''
  type: Authentication
  url: authentication/sendlane-authentication.yml
- group: auth
  href: https://artifacts.apis.io/sendlane/security/sendlane-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/sendlane-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.sendlane.com/
- group: docs
  title: ''
  type: Documentation
  url: https://sendlane.stoplight.io/docs/api-documentation/c53add3c8b16f-overview
- group: build
  title: ''
  type: GitHubOrg
  url: https://github.com/sendlane
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/sendlane/
- group: company
  title: ''
  type: Blog
  url: https://www.sendlane.com/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://www.sendlane.com/pricing
- group: operate
  title: ''
  type: StatusPage
  url: https://status.sendlane.com/
- group: other
  title: ''
  type: X
  url: https://twitter.com/sendlane
- group: commercial
  href: https://artifacts.apis.io/sendlane/plans/sendlane-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/sendlane-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/sendlane/rate-limits/sendlane-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/sendlane-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/sendlane/finops/sendlane-finops.yml
  title: ''
  type: FinOps
  url: finops/sendlane-finops.yml
- group: design
  href: https://artifacts.apis.io/sendlane/conventions/sendlane-conventions.yml
  title: ''
  type: Conventions
  url: conventions/sendlane-conventions.yml
- group: design
  href: https://artifacts.apis.io/sendlane/errors/sendlane-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/sendlane-problem-types.yml
- group: design
  href: https://artifacts.apis.io/sendlane/data-model/sendlane-data-model.yml
  title: ''
  type: DataModel
  url: data-model/sendlane-data-model.yml
- group: design
  href: https://artifacts.apis.io/sendlane/lifecycle/sendlane-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/sendlane-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/sendlane/conformance/sendlane-conformance.yml
  title: ''
  type: Conformance
  url: conformance/sendlane-conformance.yml
- group: design
  href: https://artifacts.apis.io/sendlane/asyncapi/sendlane-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/sendlane-webhooks.yml
- group: start
  href: https://artifacts.apis.io/sendlane/sandbox/sendlane-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/sendlane-sandbox.yml
- group: design
  href: https://artifacts.apis.io/sendlane/components/sendlane-components.yml
  title: ''
  type: Components
  url: components/sendlane-components.yml
- group: operate
  href: https://artifacts.apis.io/sendlane/changelog/sendlane-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/sendlane-changelog.yml
- group: build
  href: https://artifacts.apis.io/sendlane/packages/sendlane-packages.yml
  title: ''
  type: Packages
  url: packages/sendlane-packages.yml
- group: agent
  href: https://artifacts.apis.io/sendlane/mcp/sendlane-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/sendlane-mcp.yml
- group: agent
  href: https://artifacts.apis.io/sendlane/llms/sendlane-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/sendlane-llms.txt
- group: agent
  href: https://artifacts.apis.io/sendlane/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/sendlane/json-ld/sendlane-context.jsonld
  title: ''
  type: JSONLDContext
  url: json-ld/sendlane-context.jsonld
- group: start
  title: ''
  type: DeveloperPortal
  url: https://sendlane.stoplight.io/docs/api-documentation/c53add3c8b16f-overview
- group: start
  title: ''
  type: GettingStarted
  url: https://help.sendlane.com/articles/3807111349-sendlane-custom-integration-setup-api-v2
- group: operate
  title: ''
  type: Support
  url: https://www.sendlane.com/contact-us
- group: operate
  title: ''
  type: HelpCenter
  url: https://help.sendlane.com/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/sendlane
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/sendlane/sendlane-s-public-workspace
- group: start
  title: ''
  type: SignUp
  url: https://auth.sendlane.com/register
- group: start
  title: ''
  type: Login
  url: https://auth.sendlane.com/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.sendlane.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.sendlane.com/privacy
- group: commercial
  href: https://artifacts.apis.io/sendlane/terms/sendlane-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/sendlane-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/sendlane/privacy/sendlane-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/sendlane-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/sendlane/eligibility/sendlane-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/sendlane-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/sendlane/ai-preferences/sendlane-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/sendlane-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/sendlane/data-license/sendlane-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/sendlane-data-license.yml
created: '2026-06-13'
description: Email and SMS marketing platform built for e-commerce brands, unifying email, SMS, reviews and forms in one account. The Sendlane v2 REST API manages contacts, lists, segments, tags, custom fields, sender profiles, suppression lists and email and SMS consent, returns campaign and SMS performance and revenue reporting, and ingests e-commerce behaviour events such as product views, cart abandonment and orders placed to drive automations and revenue attribution.
finops:
- has_sources: true
  method: derived
  name: Sendlane Finops
  primary_unit: sms credit
  service_category: ''
  slug: sendlane-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/sendlane.png
jsonld:
- class_count: 4
  name: Sendlane Context
  property_count: 14
  slug: sendlane-context
layout: provider
modified: '2026-08-13'
name: Sendlane
nav: Providers
network: true
overview: 'Sendlane publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 14 APIs, including Automations API, Campaigns API, Contacts API, and 11 more. Tagged areas include Email Marketing, SMS Marketing, E-Commerce, Marketing Automation, and Contacts.


  The Sendlane catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Sendlane''s developer surface includes authentication, documentation, engineering blog, pricing, sandbox, changelog, getting-started guide, and 37 more developer resources.'
plans:
- name: Sendlane Plans Pricing
  plan_count: 9
  slug: sendlane-plans-pricing
- name: Sendlane Price Estimates
  plan_count: 0
  slug: sendlane-price-estimates
random_paper: 10
rate_limits:
- limit_count: 1
  name: Sendlane Rate Limits
  slug: sendlane-rate-limits
rules:
- authorship: generated
  effective_rule_count: 98
  extends:
  - spectral:oas
  name: Sendlane API Rules
  rule_count: 57
  severity_counts:
    error: 50
    hint: 0
    info: 1
    warn: 6
  slug: sendlane-rules
score:
  band: strong
  composite: 62.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.53
      facet: regulatory
      mean: 15.1
      score: 18.6
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 62.56
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 62.38
  coverage:
    artifact_dirs: 41
    catalog_earned: 72.5
    catalog_earned_first_party: 20.0
    catalog_gap: 42.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 83.0
    contract_governance: 18.2
    contract_quality: 61.1
    developer_ergonomics: 70.8
    discoverability: 66.1
    operational_transparency: 59.5
  previous_composite: 62.4
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 14
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 18.6
  schema_version: 0.30.0
  scored_at: '2026-11-28'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/sendlane/sendlane-2026-06-20T193659.png
security:
- kind: authentication
  name: Sendlane Authentication
  slug: sendlane-authentication
  summary_line: apiKey · 2 schemes
- kind: domain-security
  name: Sendlane Domain Security
  slug: sendlane-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
skill_count: 4
skills:
- name: sendlane-manage-consent-and-suppression
  slug: sendlane-manage-consent-and-suppression
- name: sendlane-onboard-contacts
  slug: sendlane-onboard-contacts
- name: sendlane-pull-campaign-performance
  slug: sendlane-pull-campaign-performance
- name: sendlane-track-ecommerce-events
  slug: sendlane-track-ecommerce-events
slug: sendlane
tags:
- Email Marketing
- SMS Marketing
- E-Commerce
- Marketing Automation
- Contacts
- Campaigns
- Segmentation
- Consent Management
- Suppression
- Event Tracking
- Revenue Attribution
website: https://www.sendlane.com/
---
