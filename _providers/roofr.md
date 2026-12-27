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
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: false
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: false
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 37.3
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: Roofr provides a private API accessible via sales‑gated access; no public OpenAPI spec was found.
  name: Roofr API
  slug: roofr-api-2
- description: Roofr API as documented publicly. Contract generated from the documentation by API Evangelist (2026-12-10); not the provider's own document.
  name: Roofr API
  slug: roofr-api
artifact_total: 17
asyncapis:
- description: ''
  name: Roofr Webhooks
  slug: roofr-webhooks
common:
- group: agent
  href: https://artifacts.apis.io/roofr/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: operate
  href: https://artifacts.apis.io/roofr/rate-limits/roofr-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/roofr-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/roofr/plans/roofr-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/roofr-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/roofr/rules/roofr-rules.yml
  title: ''
  type: Spectral
  url: rules/roofr-rules.yml
- group: design
  href: https://artifacts.apis.io/roofr/json-ld/roofr-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/roofr-context.jsonld
- group: design
  href: https://artifacts.apis.io/roofr/vocabulary/roofr-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/roofr-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/roofr/asyncapi/roofr-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/roofr-webhooks.yml
- group: design
  href: https://artifacts.apis.io/roofr/data-model/roofr-data-model.yml
  title: ''
  type: DataModel
  url: data-model/roofr-data-model.yml
- group: design
  href: https://artifacts.apis.io/roofr/conventions/roofr-conventions.yml
  title: ''
  type: Conventions
  url: conventions/roofr-conventions.yml
- group: auth
  href: https://artifacts.apis.io/roofr/authentication/roofr-authentication.yml
  title: ''
  type: Authentication
  url: authentication/roofr-authentication.yml
- group: design
  href: https://artifacts.apis.io/roofr/conformance/roofr-conformance.yml
  title: ''
  type: Conformance
  url: conformance/roofr-conformance.yml
- group: agent
  href: https://artifacts.apis.io/roofr/llms/roofr-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/roofr-llms.txt
- group: auth
  href: https://artifacts.apis.io/roofr/well-known/roofr-help-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/roofr-help-security.txt
- group: agent
  href: https://artifacts.apis.io/roofr/well-known/roofr-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/roofr-well-known.yml
- group: other
  href: https://artifacts.apis.io/roofr/hosts/roofr-hosts.yml
  title: ''
  type: Hosts
  url: hosts/roofr-hosts.yml
- group: build
  href: https://artifacts.apis.io/roofr/integrations/roofr-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/roofr-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/roofr/vendors/roofr-vendors.yml
  title: ''
  type: Vendors
  url: vendors/roofr-vendors.yml
- group: start
  title: ''
  type: GettingStarted
  url: https://developer.zendesk.com/documentation/conversations/getting-started/key-concepts
- group: docs
  title: ''
  type: Documentation
  url: https://help.roofr.com/
- group: company
  title: ''
  type: Website
  url: https://roofr.com
- group: commercial
  title: ''
  type: Pricing
  url: https://roofr.com/pricing
- group: company
  title: ''
  type: Blog
  url: https://roofr.com/blog
- group: operate
  title: ''
  type: Support
  url: https://roofrhelp.zendesk.com/hc/en-us
- group: start
  title: ''
  type: SignUp
  url: https://roofr.com/register
- group: start
  title: ''
  type: Login
  url: https://roofr.com/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://roofr.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://roofr.com/privacy
- group: auth
  href: https://artifacts.apis.io/roofr/security/roofr-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/roofr-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/roofr/terms/roofr-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/roofr-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/roofr/privacy/roofr-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/roofr-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/roofr/eligibility/roofr-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/roofr-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/roofr/ai-preferences/roofr-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/roofr-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/roofr/data-license/roofr-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/roofr-data-license.yml
coverage:
  checked: '2026-12-10'
  detail: API key is only issued via sales‑gated demo and not publicly documented.
  evidence:
  - status: 200
    url: https://roofr.com/pricing
  reason: sales-gate
  state: gated
created: '2026-07-17'
description: 'Roofr is an all-in-one roofing software and CRM built for roofing contractors, bundling aerial roof measurement reports, an instant online estimator, digital proposals with e-signature, integrated payments, material ordering, a job calendar, and pipeline/CRM tooling into one platform to help roofers win, run, and close jobs. Roofr does not publish a public developer API or self-serve documentation: the only API key it issues (under Settings and Integrations) exists to connect Roofr to Zapier, and any broader programmatic access is sales-gated behind a demo. Automation for external systems is delivered primarily through Zapier triggers (new Instant Estimator lead, proposal signed, proposal marked lost) rather than a documented REST API. Roofr is a portfolio company of Bullpen Capital.'
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/roofr.png
json_schemas:
- name: GetApiV2ChatRolesResponse
  property_count: 6
  slug: roofr-get-api-v2-chat-roles-response
- name: GetV2TagsResponse
  property_count: 2
  slug: roofr-get-v2-tags-response
- name: PostApiV2ChatChatsRequest
  property_count: 5
  slug: roofr-post-api-v2-chat-chats-request
- name: PostApiV2ChatChatsResponse
  property_count: 12
  slug: roofr-post-api-v2-chat-chats-response
- name: PostApiV2ChatRolesResponse
  property_count: 6
  slug: roofr-post-api-v2-chat-roles-response
- name: PutApiV2ChatGoalsGoalidResponse
  property_count: 7
  slug: roofr-put-api-v2-chat-goals-goalid-response
jsonld:
- class_count: 20
  name: Roofr Context
  property_count: 32
  slug: roofr-context
layout: provider
modified: '2026-07-21'
name: Roofr
nav: Providers
network: true
overview: 'Roofr is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Software-as-a-Service, Roofing, Construction, and CRM.


  The Roofr catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Roofr''s developer surface includes authentication, getting-started guide, documentation, pricing, engineering blog, support, signup flow, and 26 more developer resources.'
plans:
- name: Roofr Plans Pricing
  plan_count: 3
  slug: roofr-plans-pricing
random_paper: 32
rate_limits:
- limit_count: 15
  name: Roofr Rate Limits
  slug: roofr-rate-limits
rules:
- authorship: generated
  effective_rule_count: 83
  extends:
  - spectral:oas
  name: Roofr API Rules
  rule_count: 42
  severity_counts:
    error: 39
    hint: 0
    info: 2
    warn: 1
  slug: roofr-rules
score:
  band: developing
  composite: 48.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.55
      facet: regulatory
      mean: 19.5
      score: 23.2
      weight: 0.15
    base: 47.8
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 48.36
  coverage:
    artifact_dirs: 33
    catalog_earned: 81.8
    catalog_earned_first_party: 24.0
    catalog_gap: 33.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 76.6
    contract_governance: 22.0
    contract_quality: 32.9
    developer_ergonomics: 41.2
    discoverability: 75.0
    operational_transparency: 45.2
  previous_composite: 48.4
  provenance:
    conformance: derived
    contracts:
      callable: 0.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: derived
    skills: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 23.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/roofr/roofr-2026-09-02T154112.png
security:
- kind: authentication
  name: Roofr Authentication
  slug: roofr-authentication
  summary_line: 5 schemes
- kind: domain-security
  name: Roofr Domain Security
  slug: roofr-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 2
skills:
- name: roofr-create-and-retrieve-tag
  slug: roofr-create-and-retrieve-tag
  url: https://artifacts.apis.io/roofr/skills/roofr-create-and-retrieve-tag.md
- name: roofr-manage-chat-goals
  slug: roofr-manage-chat-goals
  url: https://artifacts.apis.io/roofr/skills/roofr-manage-chat-goals.md
slug: roofr
tags:
- Company
- Software-as-a-Service
- Roofing
- Construction
- CRM
- Proposals
- Payments
- Field Service Management
- Contractor Software
website: https://roofr.com
---
