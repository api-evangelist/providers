---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: human-only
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
    pagination_ratio: paginated
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 0.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 33
  human_in_the_loop: 0
  name: Abound Agentic Access
  operation_count: 55
  slug: abound-agentic-access
  summary_line: 55 operations · 33 acting
api_count: 1
apis:
- baseURL: https://production-api.withabound.com
  baseurl_source: declared
  description: The 1099-INT API from Abound — 6 operation(s) for 1099-int.
  name: Abound 1099-INT API
  slug: abound-1099-int-api
- baseURL: https://production-api.withabound.com
  baseurl_source: declared
  description: The 1099-K API from Abound — 6 operation(s) for 1099-k.
  name: Abound 1099-K API
  slug: abound-1099-k-api
- baseURL: https://production-api.withabound.com
  baseurl_source: declared
  description: The 1099-MISC API from Abound — 6 operation(s) for 1099-misc.
  name: Abound 1099-MISC API
  slug: abound-1099-misc-api
- baseURL: https://production-api.withabound.com
  baseurl_source: declared
  description: The 1099-NEC API from Abound — 6 operation(s) for 1099-nec.
  name: Abound 1099-NEC API
  slug: abound-1099-nec-api
- baseURL: https://production-api.withabound.com
  baseurl_source: declared
  description: The Access Tokens API from Abound — 1 operation(s) for access tokens.
  name: Abound Access Tokens API
  slug: abound-access-tokens-api
- baseURL: https://production-api.withabound.com
  baseurl_source: declared
  description: The Electronic Delivery Consents API from Abound — 1 operation(s) for electronic delivery consents.
  name: Abound Electronic Delivery Consents API
  slug: abound-electronic-delivery-consents-api
- baseURL: https://production-api.withabound.com
  baseurl_source: declared
  description: The Mailings API from Abound — 2 operation(s) for mailings.
  name: Abound Mailings API
  slug: abound-mailings-api
- baseURL: https://production-api.withabound.com
  baseurl_source: declared
  description: The Tax Treaties API from Abound — 1 operation(s) for tax treaties.
  name: Abound Tax Treaties API
  slug: abound-tax-treaties-api
- baseURL: https://production-api.withabound.com
  baseurl_source: declared
  description: The TIN Verifications API from Abound — 2 operation(s) for tin verifications.
  name: Abound TIN Verifications API
  slug: abound-tin-verifications-api
- baseURL: https://production-api.withabound.com
  baseurl_source: declared
  description: The Users API from Abound — 2 operation(s) for users.
  name: Abound Users API
  slug: abound-users-api
- baseURL: https://production-api.withabound.com
  baseurl_source: declared
  description: The W-8BEN API from Abound — 2 operation(s) for w-8ben.
  name: Abound W-8BEN API
  slug: abound-w-8ben-api
- baseURL: https://production-api.withabound.com
  baseurl_source: declared
  description: The W-8BEN-E API from Abound — 2 operation(s) for w-8ben-e.
  name: Abound W-8BEN-E API
  slug: abound-w-8ben-e-api
- baseURL: https://production-api.withabound.com
  baseurl_source: declared
  description: The W-9 API from Abound — 2 operation(s) for w-9.
  name: Abound W-9 API
  slug: abound-w-9-api
arazzos:
- description: Create a user, collect their Form W-9, then run and read back a real-time TIN verification against the IRS.
  name: Collect a W-9 and verify the payee TIN
  slug: abound-collect-w9-and-verify-tin.arazzo
- description: Fix a filed return - either file a correction or void it entirely. Both only work after the document is FILED.
  name: Correct or void a filed 1099-NEC
  slug: abound-correct-or-void-1099.arazzo
- description: Run the full 1099-NEC lifecycle - create the document, file it with federal and state authorities, then mail the payee copy.
  name: Create, file and mail a Form 1099-NEC
  slug: abound-file-1099-nec.arazzo
artifact_total: 67
asyncapis:
- description: 'The Abound webhook event surface: 44 HMAC-signed events covering Users, TIN Verifications, Mailings, Form 1099-INT/K/MISC/NEC and Forms W-9, W-8BEN and W-8BEN-E. Derived from the first-party Fern API '
  name: Abound API v4 - Webhooks
  slug: abound-webhooks-asyncapi
collections:
- collection_type: open
  name: Abound API - v4 1099-INT API
  slug: open-abound-1099-int-api
- collection_type: open
  name: Abound API - v4 1099-INT 1099-K API
  slug: open-abound-1099-k-api
- collection_type: open
  name: Abound API - v4 1099-INT 1099-MISC API
  slug: open-abound-1099-misc-api
- collection_type: open
  name: Abound API - v4 1099-INT 1099-NEC API
  slug: open-abound-1099-nec-api
- collection_type: open
  name: Abound API - v4 1099-INT Access Tokens API
  slug: open-abound-access-tokens-api
- collection_type: open
  name: Abound API - v4 1099-INT Electronic Delivery Consents API
  slug: open-abound-electronic-delivery-consents-api
- collection_type: open
  name: Abound API - v4 1099-INT Mailings API
  slug: open-abound-mailings-api
- collection_type: open
  name: Abound API - v4 1099-INT Tax Treaties API
  slug: open-abound-tax-treaties-api
- collection_type: open
  name: Abound API - v4 1099-INT TIN Verifications API
  slug: open-abound-tin-verifications-api
- collection_type: open
  name: Abound API - v4 1099-INT Users API
  slug: open-abound-users-api
- collection_type: open
  name: Abound API - v4 1099-INT W-8BEN API
  slug: open-abound-w-8ben-api
- collection_type: open
  name: Abound API - v4 1099-INT W-8BEN-E API
  slug: open-abound-w-8ben-e-api
- collection_type: open
  name: Abound API - v4 1099-INT W-9 API
  slug: open-abound-w-9-api
common:
- group: design
  href: https://artifacts.apis.io/abound/rules/abound-rules.yml
  title: ''
  type: Spectral
  url: rules/abound-rules.yml
- group: design
  href: https://artifacts.apis.io/abound/json-ld/abound-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/abound-context.jsonld
- group: design
  href: https://artifacts.apis.io/abound/vocabulary/abound-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/abound-vocabulary.yml
- group: operate
  href: https://artifacts.apis.io/abound/lifecycle/abound-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/abound-lifecycle.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.withabound.com/
- group: other
  href: https://artifacts.apis.io/abound/hosts/abound-hosts.yml
  title: ''
  type: Hosts
  url: hosts/abound-hosts.yml
- group: build
  href: https://artifacts.apis.io/abound/integrations/abound-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/abound-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/abound/capabilities/abound-capability-edges.yml
  title: Abound Business Capability Map
  type: CapabilityMap
  url: capabilities/abound-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/abound/overlays/abound-v4-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/abound-v4-overlay.yaml
- group: build
  href: https://artifacts.apis.io/abound/packages/abound-packages.yml
  title: ''
  type: Packages
  url: packages/abound-packages.yml
- group: build
  href: https://artifacts.apis.io/abound/packages/abound-packages.yml
  title: ''
  type: SDKs
  url: packages/abound-packages.yml
- group: auth
  href: https://artifacts.apis.io/abound/authentication/abound-authentication.yml
  title: ''
  type: Authentication
  url: authentication/abound-authentication.yml
- group: design
  href: https://artifacts.apis.io/abound/conventions/abound-conventions.yml
  title: ''
  type: Conventions
  url: conventions/abound-conventions.yml
- group: design
  href: https://artifacts.apis.io/abound/conventions/abound-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/abound-conventions.yml
- group: design
  href: https://artifacts.apis.io/abound/errors/abound-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/abound-problem-types.yml
- group: design
  href: https://artifacts.apis.io/abound/lifecycle/abound-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/abound-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/abound/conformance/abound-conformance.yml
  title: ''
  type: Conformance
  url: conformance/abound-conformance.yml
- group: design
  href: https://artifacts.apis.io/abound/data-model/abound-data-model.yml
  title: ''
  type: DataModel
  url: data-model/abound-data-model.yml
- group: design
  href: https://artifacts.apis.io/abound/components/abound-components.yml
  title: ''
  type: Components
  url: components/abound-components.yml
- group: start
  href: https://artifacts.apis.io/abound/sandbox/abound-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/abound-sandbox.yml
- group: design
  href: https://artifacts.apis.io/abound/asyncapi/abound-webhooks-asyncapi.yml
  title: ''
  type: Webhooks
  url: asyncapi/abound-webhooks-asyncapi.yml
- group: agent
  href: https://artifacts.apis.io/abound/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/abound/mcp/abound-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/abound-mcp.yml
- group: auth
  href: https://artifacts.apis.io/abound/security/abound-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/abound-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/abound/agentic-access/abound-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/abound-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/abound/arazzo/abound-collect-w9-and-verify-tin.arazzo.yml
  title: Collect a W-9 and verify the payee TIN
  type: Arazzo
  url: arazzo/abound-collect-w9-and-verify-tin.arazzo.yml
- group: design
  href: https://artifacts.apis.io/abound/arazzo/abound-file-1099-nec.arazzo.yml
  title: Create, file and mail a Form 1099-NEC
  type: Arazzo
  url: arazzo/abound-file-1099-nec.arazzo.yml
- group: design
  href: https://artifacts.apis.io/abound/arazzo/abound-correct-or-void-1099.arazzo.yml
  title: Correct or void a filed 1099-NEC
  type: Arazzo
  url: arazzo/abound-correct-or-void-1099.arazzo.yml
coverage:
  checked: '2026-12-07'
  detail: The Abound API hosts (production-api.withabound.com, api.withabound.com, sandbox-api.withabound.com) are unreachable and no documentation or spec is available.
  evidence:
  - status: 0
    url: https://production-api.withabound.com/openapi.json
  reason: defunct
  state: none
created: '2026-07-17'
description: 'Abound was a US tax-compliance API company for platforms, marketplaces and fintechs serving the 1099 economy. Its v4 REST API covered the full information-return lifecycle: collecting Form W-9, W-8BEN and W-8BEN-E from payees, running real-time TIN verification against the IRS, then generating, filing, correcting, voiding and physically mailing Form 1099-NEC, 1099-MISC, 1099-K and 1099-INT to federal and state tax authorities. It also shipped drop-in UI components for payee onboarding, a 44-event webhook surface, and an official TypeScript SDK. Abound was acquired (announced November 2024) and the service has since been retired: the withabound.com DNS zone is fully de-delegated, the API and docs hosts no longer resolve, and the GitHub organization has been removed. This profile preserves the API surface, recovered from the first-party Fern API Definition shipped inside the official npm package.'
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/abound.png
json_schemas:
- name: AccessTokenSchema
  property_count: 5
  slug: abound-access-token-schema
- name: EDeliveryConsentSchema
  property_count: 5
  slug: abound-edelivery-consent-schema
- name: Form1099IntCorrectRequestSchema
  property_count: 3
  slug: abound-form1099-int-correct-request-schema
- name: Form1099IntRequestSchema
  property_count: 5
  slug: abound-form1099-int-request-schema
- name: Form1099IntSchema
  property_count: 14
  slug: abound-form1099-int-schema
- name: Form1099KCorrectRequestSchema
  property_count: 3
  slug: abound-form1099-kcorrect-request-schema
- name: Form1099KRequestSchema
  property_count: 5
  slug: abound-form1099-krequest-schema
- name: Form1099KSchema
  property_count: 14
  slug: abound-form1099-kschema
- name: Form1099MiscCorrectRequestSchema
  property_count: 3
  slug: abound-form1099-misc-correct-request-schema
- name: Form1099MiscRequestSchema
  property_count: 5
  slug: abound-form1099-misc-request-schema
- name: Form1099MiscSchema
  property_count: 14
  slug: abound-form1099-misc-schema
- name: Form1099NecCorrectRequestSchema
  property_count: 3
  slug: abound-form1099-nec-correct-request-schema
- name: Form1099NecRequestSchema
  property_count: 5
  slug: abound-form1099-nec-request-schema
- name: Form1099NecSchema
  property_count: 14
  slug: abound-form1099-nec-schema
- name: MailingRequestSchema
  property_count: 2
  slug: abound-mailing-request-schema
- name: MailingSchema
  property_count: 8
  slug: abound-mailing-schema
- name: OkSchema
  property_count: 0
  slug: abound-ok-schema
- name: TaxTreatySchema
  property_count: 4
  slug: abound-tax-treaty-schema
- name: TinVerificationRequestSchema
  property_count: 3
  slug: abound-tin-verification-request-schema
- name: TinVerificationSchema
  property_count: 8
  slug: abound-tin-verification-schema
- name: UserRequestSchema
  property_count: 3
  slug: abound-user-request-schema
- name: UserSchema
  property_count: 5
  slug: abound-user-schema
- name: W8BenERequestSchema
  property_count: 3
  slug: abound-w8-ben-erequest-schema
- name: W8BenESchema
  property_count: 7
  slug: abound-w8-ben-eschema
- name: W8BenRequestSchema
  property_count: 3
  slug: abound-w8-ben-request-schema
- name: W8BenSchema
  property_count: 7
  slug: abound-w8-ben-schema
- name: W9RequestSchema
  property_count: 4
  slug: abound-w9-request-schema
- name: W9Schema
  property_count: 7
  slug: abound-w9-schema
jsonld:
- class_count: 56
  name: Abound Context
  property_count: 138
  slug: abound-context
layout: provider
modified: '2026-09-16'
name: Abound
nav: Providers
network: true
overview: 'Abound publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 13 APIs, including 1099-INT API, 1099-K API, 1099-MISC API, and 10 more. Tagged areas include Company, Tax, Tax Compliance, Regulatory Compliance, and Financial Services.


  The Abound catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Abound''s developer surface includes authentication, sandbox, and 26 more developer resources.'
random_paper: 33
rules:
- authorship: generated
  effective_rule_count: 98
  extends:
  - spectral:oas
  name: Abound API Rules
  rule_count: 57
  severity_counts:
    error: 50
    hint: 0
    info: 2
    warn: 5
  slug: abound-rules
score:
  band: minimal
  composite: 0.0
  coverage:
    artifact_dirs: 34
    catalog_earned: 62.8
    catalog_earned_first_party: 0.0
    catalog_gap: 52.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 0.0
    operational_transparency: 0.0
  lifecycle: defunct
  previous_composite: 0.0
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 13
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Government & Public Sector
    regime_id: government
    score: 13.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Abound Authentication
  slug: abound-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Abound Domain Security
  slug: abound-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
skill_count: 4
skills:
- name: collect-a-w-9-and-verify-the-payee-tin
  slug: abound-collect-w9-and-verify-tin
  url: https://artifacts.apis.io/abound/skills/abound-collect-w9-and-verify-tin.md
- name: consume-abound-webhooks
  slug: abound-consume-webhooks
  url: https://artifacts.apis.io/abound/skills/abound-consume-webhooks.md
- name: correct-or-void-a-filed-1099
  slug: abound-correct-or-void-1099
  url: https://artifacts.apis.io/abound/skills/abound-correct-or-void-1099.md
- name: create-file-and-mail-a-form-1099-nec
  slug: abound-file-1099-nec
  url: https://artifacts.apis.io/abound/skills/abound-file-1099-nec.md
slug: abound
tags:
- Company
- Tax
- Tax Compliance
- Regulatory Compliance
- Financial Services
- Identity Verification
- Government
- Documents
- Webhook
- Retired
---
