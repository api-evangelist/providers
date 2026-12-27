---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Free · Self-serve signup
  onboarding: self-serve
  pricing: free
  public: false
  source:
  - plans
  - authentication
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
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: verified
    idempotency: verified
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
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
  score: 46.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 47
  human_in_the_loop: 0
  name: Apification Agentic Access
  operation_count: 97
  slug: apification-com-agentic-access
  summary_line: 97 operations · 47 acting
api_count: 1
apis:
- baseURL: https://www.apification.com/api/v1
  baseurl_source: declared
  description: The Account API from Apification, for account.
  name: Apification Account API
  slug: apification-com-account-api
- baseURL: https://www.apification.com/api/v1
  baseurl_source: declared
  description: The AI API from Apification, for ai.
  name: Apification AI API
  slug: apification-com-ai-api
- baseURL: https://www.apification.com/api/v1
  baseurl_source: declared
  description: The Auth API from Apification, for auth.
  name: Apification Auth API
  slug: apification-com-auth-api
- baseURL: https://www.apification.com/api/v1
  baseurl_source: declared
  description: The Billing API from Apification, for billing.
  name: Apification Billing API
  slug: apification-com-billing-api
- baseURL: https://www.apification.com/api/v1
  baseurl_source: declared
  description: The Cloud API from Apification, for cloud.
  name: Apification Cloud API
  slug: apification-com-cloud-api
- baseURL: https://www.apification.com/api/v1
  baseurl_source: declared
  description: The File Transformer API from Apification, for file transformer.
  name: Apification File Transformer API
  slug: apification-com-file-transformer-api
- baseURL: https://www.apification.com/api/v1
  baseurl_source: declared
  description: The Folders API from Apification, for folders.
  name: Apification Folders API
  slug: apification-com-folders-api
- baseURL: https://www.apification.com/api/v1
  baseurl_source: declared
  description: The Interactive services API from Apification, for interactive services.
  name: Apification Interactive services API
  slug: apification-com-interactive-services-api
- baseURL: https://www.apification.com/api/v1
  baseurl_source: declared
  description: The Marketplace API from Apification, for marketplace.
  name: Apification Marketplace API
  slug: apification-com-marketplace-api
- baseURL: https://www.apification.com/api/v1
  baseurl_source: declared
  description: The Users API from Apification, for users.
  name: Apification Users API
  slug: apification-com-users-api
- baseURL: https://www.apification.com/api/v1
  baseurl_source: declared
  description: The Webhooks API from Apification, for webhooks.
  name: Apification Webhooks API
  slug: apification-com-webhooks-api
artifact_total: 28
asyncapis:
- description: ''
  name: Apification Com Webhooks
  slug: apification-com-webhooks
common:
- group: other
  href: https://artifacts.apis.io/apification-com/capabilities/apification-com-capability-edges.yml
  title: Apification Business Capability Map
  type: CapabilityMap
  url: capabilities/apification-com-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/apification-com/agentic-access/apification-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/apification-com-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/apification-com/plans/apification-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/apification-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/apification-com/rules/apification-com-rules.yml
  title: ''
  type: Spectral
  url: rules/apification-com-rules.yml
- group: design
  href: https://artifacts.apis.io/apification-com/json-ld/apification-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/apification-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/apification-com/vocabulary/apification-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/apification-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/apification-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/apification-com/asyncapi/apification-com-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/apification-com-webhooks.yml
- group: design
  href: https://artifacts.apis.io/apification-com/data-model/apification-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/apification-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/apification-com/conventions/apification-com-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/apification-com-conventions.yml
- group: design
  href: https://artifacts.apis.io/apification-com/conventions/apification-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/apification-com-conventions.yml
- group: design
  href: https://artifacts.apis.io/apification-com/errors/apification-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/apification-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/apification-com/conformance/apification-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/apification-com-conformance.yml
- group: other
  href: https://artifacts.apis.io/apification-com/hosts/apification-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/apification-com-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.apification.com/en/legal/terms
- group: operate
  title: ''
  type: Support
  url: https://www.apification.com/en/support
- group: auth
  title: ''
  type: Security
  url: https://www.apification.com/en/features/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.apification.com/en/legal/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://www.apification.com/en/pricing
- group: start
  title: ''
  type: Login
  url: https://www.apification.com/en/login
- group: auth
  href: https://artifacts.apis.io/apification-com/authentication/apification-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/apification-com-authentication.yml
- group: auth
  href: https://artifacts.apis.io/apification-com/security/apification-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/apification-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.apification.com/en
- group: docs
  title: ''
  type: Documentation
  url: https://www.apification.com/en/developers/api-reference
- group: company
  title: ''
  type: Blog
  url: https://www.apification.com/en/blog
created: '2026-12-02'
description: Apification provides a digital services platform that enables users to create, integrate, and monetize a wide range of cloud-based tools such as file transformation, document storage, electronic signatures, surveys, polls, and event registrations. Through its API catalog, developers can embed these capabilities into their applications, automate workflows, and access a marketplace of ready‑to‑run services without building them from scratch. The platform emphasizes modularity, scalability, and a partner ecosystem for extending functionality.
json_schemas:
- name: CloudService
  property_count: 19
  slug: apification-com-cloud-service
- name: FileTransformationJob
  property_count: 15
  slug: apification-com-file-transformation-job
- name: WebhookDelivery
  property_count: 11
  slug: apification-com-webhook-delivery
- name: WebhookEndpointCreate
  property_count: 4
  slug: apification-com-webhook-endpoint-create
- name: WebhookEndpoint
  property_count: 8
  slug: apification-com-webhook-endpoint
- name: WebhookEndpointUpdate
  property_count: 5
  slug: apification-com-webhook-endpoint-update
jsonld:
- class_count: 43
  name: Apification Com Context
  property_count: 114
  slug: apification-com-context
layout: provider
modified: '2026-12-02'
name: Apification
nav: Providers
network: true
overview: 'Apification publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 11 APIs, including Account API, AI API, Auth API, and 8 more. Tagged areas include Company, Cloud, Automation, and Digital Services.


  The Apification catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Apification''s developer surface includes support, pricing, authentication, documentation, engineering blog, and 20 more developer resources.'
plans:
- name: Apification Plans Pricing
  plan_count: 1
  slug: apification-com-plans-pricing
random_paper: 3
rules:
- authorship: generated
  effective_rule_count: 97
  extends:
  - spectral:oas
  name: Apification API Rules
  rule_count: 56
  severity_counts:
    error: 45
    hint: 0
    info: 4
    warn: 7
  slug: apification-com-rules
score:
  band: developing
  composite: 46.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.54
      facet: regulatory
      mean: 15.1
      score: 25.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 45.4
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 46.24
  coverage:
    artifact_dirs: 25
    catalog_earned: 63.8
    catalog_earned_first_party: 8.0
    catalog_gap: 51.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 53.2
    contract_governance: 22.0
    contract_quality: 74.6
    developer_ergonomics: 29.7
    discoverability: 53.6
    operational_transparency: 16.7
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 46.2
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 11
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 25.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/apification-com/apification-com-2026-12-08T192429.png
security:
- kind: authentication
  name: Apification Authentication
  slug: apification-com-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Apification Domain Security
  slug: apification-com-domain-security
  summary_line: TLSv1.3 · DMARC
skill_count: 4
skills:
- name: apification-com-billing-summary
  slug: apification-com-billing-summary
  url: https://artifacts.apis.io/apification-com/skills/apification-com-billing-summary.md
- name: apification-com-cloud-upload-service
  slug: apification-com-cloud-upload-service
  url: https://artifacts.apis.io/apification-com/skills/apification-com-cloud-upload-service.md
- name: apification-com-manage-user
  slug: apification-com-manage-user
  url: https://artifacts.apis.io/apification-com/skills/apification-com-manage-user.md
- name: apification-com-marketplace-install-and-launch
  slug: apification-com-marketplace-install-and-launch
  url: https://artifacts.apis.io/apification-com/skills/apification-com-marketplace-install-and-launch.md
slug: apification-com
tags:
- Company
- Cloud
- Automation
- Digital Services
website: https://www.apification.com/en
---
