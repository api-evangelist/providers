---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Enterprise · Self-serve signup
  onboarding: self-serve
  pricing: enterprise
  public: false
  source:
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
    error_semantics: documented
    event_surface_described: verified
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 33.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 20
  human_in_the_loop: 0
  name: Adonis Agentic Access
  operation_count: 36
  slug: tryadonis-com-agentic-access
  summary_line: 36 operations · 20 acting
api_count: 2
apis:
- baseURL: https://api.adonis.io
  baseurl_source: declared
  description: 'Insurance billing API for the Adonis revenue cycle platform: create and manage patients, service facilities, rendering providers, provider licenses and identifiers, payer contracts and provider assign'
  name: Adonis Billing API
  slug: adonis-billing-api
- baseURL: https://api.adonis.io
  baseurl_source: declared
  description: 'Insurance eligibility API for the Adonis platform: create a real-time eligibility verification for a patient against a payer and look up the payers Adonis supports, covering coverage eligibility, coor'
  name: Adonis Eligibility API
  slug: adonis-eligibility-api
- baseURL: https://api.adonis.io
  baseurl_source: declared
  description: The Payers API from Adonis, for payers.
  name: Adonis Payers API
  slug: tryadonis-com-payers-api
artifact_total: 20
asyncapis:
- description: ''
  name: Tryadonis Com Webhooks
  slug: tryadonis-com-webhooks
common:
- group: agent
  href: https://artifacts.apis.io/tryadonis-com/agentic-access/tryadonis-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/tryadonis-com-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/tryadonis-com/rules/tryadonis-com-rules.yml
  title: ''
  type: Spectral
  url: rules/tryadonis-com-rules.yml
- group: design
  href: https://artifacts.apis.io/tryadonis-com/json-ld/tryadonis-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/tryadonis-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/tryadonis-com/vocabulary/tryadonis-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/tryadonis-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/tryadonis-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/tryadonis-com/asyncapi/tryadonis-com-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/tryadonis-com-webhooks.yml
- group: design
  href: https://artifacts.apis.io/tryadonis-com/data-model/tryadonis-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/tryadonis-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/tryadonis-com/conventions/tryadonis-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/tryadonis-com-conventions.yml
- group: start
  href: https://artifacts.apis.io/tryadonis-com/sandbox/tryadonis-com-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/tryadonis-com-sandbox.yml
- group: auth
  href: https://artifacts.apis.io/tryadonis-com/authentication/tryadonis-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/tryadonis-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/tryadonis-com/lifecycle/tryadonis-com-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/tryadonis-com-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/tryadonis-com/errors/tryadonis-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/tryadonis-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/tryadonis-com/conformance/tryadonis-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/tryadonis-com-conformance.yml
- group: other
  href: https://artifacts.apis.io/tryadonis-com/overlays/tryadonis-com-billing-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/tryadonis-com-billing-overlay.yaml
- group: other
  href: https://artifacts.apis.io/tryadonis-com/hosts/tryadonis-com-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/tryadonis-com-hosts.yml
- group: build
  href: https://artifacts.apis.io/tryadonis-com/integrations/tryadonis-com-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/tryadonis-com-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/tryadonis-com/vendors/tryadonis-com-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/tryadonis-com-vendors.yml
- group: company
  title: ''
  type: Newsroom
  url: https://adonis.io/news/adonis-launch
- group: company
  title: ''
  type: Website
  url: https://adonis.io/
- group: auth
  href: https://artifacts.apis.io/tryadonis-com/security/tryadonis-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/tryadonis-com-domain-security.yml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://apidocs.tryadonis.com/
- group: docs
  title: ''
  type: Documentation
  url: https://apidocs.tryadonis.com/
- group: start
  title: ''
  type: GettingStarted
  url: https://apidocs.tryadonis.com/docs/adonis-billing-api/jm2924583wudo-sample-requests
- group: company
  title: ''
  type: Blog
  url: https://adonis.io/blog
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://adonis.io/privacy-policy
- group: build
  title: ''
  type: Integrations
  url: https://adonis.io/company/partners-integrations
- group: operate
  title: ''
  type: Support
  url: https://adonis.io/contact-us
- group: start
  title: ''
  type: Login
  url: https://app.adonis.io/
- group: operate
  title: ''
  type: Contact
  url: https://adonis.io/request-a-demo
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/adonis-technologies/
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/channel/UCPhCxQbO6PgpxFHeh7cq_YA
- group: other
  title: ''
  type: X
  url: https://x.com/adonisrcm/
created: '2026-12-24'
description: Adonis (Adonis Technology, Inc., formerly reachable at tryadonis.com and now at adonis.io) builds AI-powered healthcare revenue cycle management software for provider groups, hospitals and health systems, digital health organizations and practice management services. Its developer APIs let integrators push patients, service facilities, rendering providers and payer contracts into Adonis, upload charge entries for automated claim submission, track claim status, read EDI 835 remittances, and run real-time insurance eligibility verification, with webhooks for claim, payment and record changes.
image: https://cdn.prod.website-files.com/6412efc442451d71fb8e04c3/698e543b69c56f192d52304b_OGI%20Pysical%20Group%20Practices%20(1).webp
json_schemas:
- name: Encounter
  property_count: 29
  slug: tryadonis-com-encounter
- name: Patient
  property_count: 12
  slug: tryadonis-com-patient
- name: ProviderRequest
  property_count: 19
  slug: tryadonis-com-provider-request
- name: ProviderResponseResource
  property_count: 20
  slug: tryadonis-com-provider-response-resource
- name: RemittanceResource
  property_count: 17
  slug: tryadonis-com-remittance-resource
- name: UpdateProviderRequest
  property_count: 17
  slug: tryadonis-com-update-provider-request
jsonld:
- class_count: 53
  name: Tryadonis Com Context
  property_count: 163
  slug: tryadonis-com-context
layout: provider
modified: '2026-12-24'
name: Adonis
nav: Providers
network: true
overview: 'Adonis publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 3 APIs: Billing API, Eligibility API, and Payers API. Tagged areas include Company, Healthcare, Revenue Cycle Management, Medical Billing, and Insurance Eligibility.


  The Adonis catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Adonis'' developer surface includes sandbox, authentication, documentation, getting-started guide, engineering blog, support, YouTube channel, and 25 more developer resources.'
plans:
- name: Adonis Plans Pricing
  plan_count: 0
  slug: tryadonis-com-plans-pricing
random_paper: 33
rate_limits:
- limit_count: 0
  name: Adonis Rate Limits
  slug: tryadonis-com-rate-limits
rules:
- authorship: generated
  effective_rule_count: 79
  extends:
  - spectral:oas
  name: Adonis API Rules
  rule_count: 38
  severity_counts:
    error: 30
    hint: 0
    info: 1
    warn: 7
  slug: tryadonis-com-rules
score:
  band: developing
  composite: 42.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.45
      facet: regulatory
      mean: 16.6
      score: 13.6
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 43.22
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 42.06
  coverage:
    artifact_dirs: 27
    catalog_earned: 62.8
    catalog_earned_first_party: 0.0
    catalog_gap: 52.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 19.1
    contract_governance: 22.0
    contract_quality: 70.1
    developer_ergonomics: 57.6
    discoverability: 67.9
    operational_transparency: 7.1
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 3
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Insurance
    regime_id: insurance
    score: 13.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Adonis Authentication
  slug: tryadonis-com-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Adonis Domain Security
  slug: tryadonis-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 3
skills:
- name: adonis-reconcile-remittances
  slug: tryadonis-com-adonis-reconcile-remittances
  url: https://artifacts.apis.io/tryadonis-com/skills/tryadonis-com-adonis-reconcile-remittances.md
- name: adonis-submit-claim
  slug: tryadonis-com-adonis-submit-claim
  url: https://artifacts.apis.io/tryadonis-com/skills/tryadonis-com-adonis-submit-claim.md
- name: adonis-verify-eligibility
  slug: tryadonis-com-adonis-verify-eligibility
  url: https://artifacts.apis.io/tryadonis-com/skills/tryadonis-com-adonis-verify-eligibility.md
slug: tryadonis-com
tags:
- Company
- Healthcare
- Revenue Cycle Management
- Medical Billing
- Insurance Eligibility
- Claims
- Remittances
- Webhook
- Artificial Intelligence
website: https://adonis.io/
---
