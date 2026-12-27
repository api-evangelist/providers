---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Paid (free trial) · Self-serve signup
  onboarding: self-serve
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - security
  - sandbox
  trial: true
  try_now: true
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
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 30.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 6
  human_in_the_loop: 0
  name: Documo Agentic Access
  operation_count: 13
  slug: documo-agentic-access
  summary_line: 13 operations · 6 acting
api_count: 1
apis:
- baseURL: https://api.documo.com/v1
  baseurl_source: declared
  description: Read account profile and settings.
  name: Documo Account API
  slug: documo-account-api
- baseURL: https://api.documo.com/v1
  baseurl_source: declared
  description: Send, resend, retrieve, list, and download faxes.
  name: Documo Fax API
  slug: documo-fax-api
- baseURL: https://api.documo.com/v1
  baseurl_source: declared
  description: Search, provision, list, and release inbound fax numbers.
  name: Documo Numbers API
  slug: documo-numbers-api
- baseURL: https://api.documo.com/v1
  baseurl_source: declared
  description: Manage webhook subscriptions for fax and number events.
  name: Documo Webhooks API
  slug: documo-webhooks-api
artifact_total: 33
collections:
- collection_type: open
  name: Documo Account API
  slug: open-documo-account-api
- collection_type: open
  name: Documo Account Fax API
  slug: open-documo-fax-api
- collection_type: open
  name: Documo Account Numbers API
  slug: open-documo-numbers-api
- collection_type: open
  name: Documo Account Webhooks API
  slug: open-documo-webhooks-api
- collection_type: open
  name: Documo API
  slug: open-documo
common:
- group: start
  href: https://artifacts.apis.io/documo/sandbox/documo-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/documo-sandbox.yml
- group: design
  href: https://artifacts.apis.io/documo/rules/documo-rules.yml
  title: ''
  type: Spectral
  url: rules/documo-rules.yml
- group: design
  href: https://artifacts.apis.io/documo/json-ld/documo-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/documo-context.jsonld
- group: design
  href: https://artifacts.apis.io/documo/vocabulary/documo-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/documo-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/documo/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/documo/data-model/documo-data-model.yml
  title: ''
  type: DataModel
  url: data-model/documo-data-model.yml
- group: auth
  title: ''
  type: Compliance
  url: https://www.documo.com/our-solution/
- group: design
  href: https://artifacts.apis.io/documo/errors/documo-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/documo-problem-types.yml
- group: design
  href: https://artifacts.apis.io/documo/conformance/documo-conformance.yml
  title: ''
  type: Conformance
  url: conformance/documo-conformance.yml
- group: agent
  href: https://artifacts.apis.io/documo/llms/documo-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/documo-llms.txt
- group: other
  href: https://artifacts.apis.io/documo/hosts/documo-hosts.yml
  title: ''
  type: Hosts
  url: hosts/documo-hosts.yml
- group: build
  href: https://artifacts.apis.io/documo/integrations/documo-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/documo-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/documo/vendors/documo-vendors.yml
  title: ''
  type: Vendors
  url: vendors/documo-vendors.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.documo.com/
- group: start
  title: ''
  type: SignUp
  url: https://www.documo.com/signup-form/
- group: other
  href: https://artifacts.apis.io/documo/capabilities/documo-capability-edges.yml
  title: Documo Business Capability Map
  type: CapabilityMap
  url: capabilities/documo-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/documo/agentic-access/documo-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/documo-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/documo/security/documo-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/documo-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/documo/security/documo-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/documo-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/documo/authentication/documo-authentication.yml
  title: ''
  type: Authentication
  url: authentication/documo-authentication.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/documo
- group: company
  title: ''
  type: Website
  url: https://www.documo.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.documo.com/
- group: docs
  title: ''
  type: APIReference
  url: https://www.documo.com/fax-api/
- group: commercial
  href: https://artifacts.apis.io/documo/plans/documo-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/documo-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/documo/rate-limits/documo-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/documo-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/documo/finops/documo-finops.yml
  title: ''
  type: FinOps
  url: finops/documo-finops.yml
- group: company
  title: ''
  type: Blog
  url: https://www.documo.com/blog/feed/
- group: other
  href: https://artifacts.apis.io/documo/compliance/documo-compliance.yml
  title: ''
  type: Attestations
  url: compliance/documo-compliance.yml
created: '2026-06-21'
description: Documo provides a cloud‑based fax and document delivery service focused on healthcare organizations. Its REST API enables developers to send, receive, and track faxes, provision and manage inbound fax numbers, and subscribe to real‑time delivery events via webhooks. Built with HIPAA‑compliant security, the platform automates document workflows, integrates with electronic health record systems, and supports secure messaging and e‑signatures, helping providers reduce manual processing and improve patient care efficiency.
finops:
- has_sources: true
  method: generated
  name: Documo Finops
  primary_unit: ''
  service_category: Communications and Document Delivery
  slug: documo-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/documo.png
json_schemas:
- name: Account
  property_count: 6
  slug: documo-account
- name: CreateWebhookRequest
  property_count: 3
  slug: documo-create-webhook-request
- name: DeleteResult
  property_count: 2
  slug: documo-delete-result
- name: FaxList
  property_count: 4
  slug: documo-fax-list
- name: FaxNumber
  property_count: 7
  slug: documo-fax-number
- name: Fax
  property_count: 17
  slug: documo-fax
- name: NumberList
  property_count: 2
  slug: documo-number-list
- name: ProvisionNumberRequest
  property_count: 2
  slug: documo-provision-number-request
- name: ResendFaxRequest
  property_count: 1
  slug: documo-resend-fax-request
- name: SendFaxRequest
  property_count: 11
  slug: documo-send-fax-request
- name: WebhookList
  property_count: 2
  slug: documo-webhook-list
- name: Webhook
  property_count: 5
  slug: documo-webhook
jsonld:
- class_count: 13
  name: Documo Context
  property_count: 43
  slug: documo-context
layout: provider
modified: '2026-06-21'
name: Documo
nav: Providers
network: true
overview: 'Documo publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 4 APIs, including Account API, Fax API, Numbers API, and 1 more. Tagged areas include Fax, Cloud Fax, Document Delivery, HIPAA, and Communications.


  The Documo catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Documo''s developer surface includes sandbox, signup flow, authentication, documentation, API reference, engineering blog, and 23 more developer resources.'
plans:
- name: Documo Plans Pricing
  plan_count: 5
  slug: documo-plans-pricing
random_paper: 7
rate_limits:
- limit_count: 4
  name: Documo Rate Limits
  slug: documo-rate-limits
rules:
- authorship: generated
  effective_rule_count: 104
  extends:
  - spectral:oas
  name: Documo API Rules
  rule_count: 63
  severity_counts:
    error: 61
    hint: 0
    info: 1
    warn: 1
  slug: documo-rules
score:
  band: developing
  composite: 48.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.29
      facet: regulatory
      mean: 15.1
      score: 17.0
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 49.1
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 48.68
  coverage:
    artifact_dirs: 32
    catalog_earned: 77.8
    catalog_earned_first_party: 12.0
    catalog_gap: 37.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 53.2
    contract_governance: 22.0
    contract_quality: 73.6
    developer_ergonomics: 36.6
    discoverability: 73.2
    operational_transparency: 21.4
  previous_composite: 48.7
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 4
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 17.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/documo/documo-2026-07-25T212222.png
security:
- kind: authentication
  name: Documo Authentication
  slug: documo-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Documo Domain Security
  slug: documo-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Documo Trust Center
  slug: documo-trust-center
  summary_line: SOC 2, HIPAA
skill_count: 3
skills:
- name: documo-manage-webhooks
  slug: documo-manage-webhooks
  url: https://artifacts.apis.io/documo/skills/documo-manage-webhooks.md
- name: documo-provision-number
  slug: documo-provision-number
  url: https://artifacts.apis.io/documo/skills/documo-provision-number.md
- name: documo-send-and-retrieve-fax
  slug: documo-send-and-retrieve-fax
  url: https://artifacts.apis.io/documo/skills/documo-send-and-retrieve-fax.md
slug: documo
tags:
- Fax
- Cloud Fax
- Document Delivery
- HIPAA
- Communications
website: https://www.documo.com/
---
