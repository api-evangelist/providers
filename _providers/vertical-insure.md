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
  - sandbox
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: verified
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
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 43.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 67
  human_in_the_loop: 0
  name: Vertical Insure Agentic Access
  operation_count: 87
  slug: vertical-insure-agentic-access
  summary_line: 87 operations · 67 acting
api_count: 1
apis:
- baseURL: https://api.verticalinsure.com
  baseurl_source: declared
  description: Endpoints for various customer operations.
  name: Vertical Insure Customer API
  slug: vertical-insure-customer-api
- baseURL: https://api.verticalinsure.com
  baseurl_source: declared
  description: Create and retrieve document signing submissions for quotes
  name: Vertical Insure Document Signatures API
  slug: vertical-insure-document-signatures-api
- baseURL: https://api.verticalinsure.com
  baseurl_source: declared
  description: Retrieve information about events
  name: Vertical Insure Events API
  slug: vertical-insure-events-api
- baseURL: https://api.verticalinsure.com
  baseurl_source: declared
  description: Endpoints for various partner operations.
  name: Vertical Insure Partner API
  slug: vertical-insure-partner-api
- baseURL: https://api.verticalinsure.com
  baseurl_source: declared
  description: Retrieve information about policies
  name: Vertical Insure Policies API
  slug: vertical-insure-policies-api
- baseURL: https://api.verticalinsure.com
  baseurl_source: declared
  description: Get details and criteria for quoting and issuing policies for insurance products.
  name: Vertical Insure Products API
  slug: vertical-insure-products-api
- baseURL: https://api.verticalinsure.com
  baseurl_source: declared
  description: Purchase and bind policies for insurance products.
  name: Vertical Insure Purchase & Bind Policies API
  slug: vertical-insure-purchase-bind-policies-api
- baseURL: https://api.verticalinsure.com
  baseurl_source: declared
  description: Request quotes for insurance products.
  name: Vertical Insure Quotes API
  slug: vertical-insure-quotes-api
- baseURL: https://api.verticalinsure.com
  baseurl_source: declared
  description: Retrieve reporting data for your platform.
  name: Vertical Insure Reports API
  slug: vertical-insure-reports-api
- baseURL: https://api.verticalinsure.com
  baseurl_source: declared
  description: The Room Block Protection API from Vertical Insure, for room block protection.
  name: Vertical Insure Room Block Protection API
  slug: vertical-insure-room-block-protection-api
- baseURL: https://api.verticalinsure.com
  baseurl_source: declared
  description: Upload supporting documents or third-party policies.
  name: Vertical Insure Uploads API
  slug: vertical-insure-uploads-api
- baseURL: https://api.verticalinsure.com
  baseurl_source: declared
  description: Subscribe to events published by the Vertical Insure API
  name: Vertical Insure Webhooks API
  slug: vertical-insure-webhooks-api
artifact_total: 32
asyncapis:
- description: ''
  name: Vertical Insure Webhooks
  slug: vertical-insure-webhooks
common:
- group: build
  href: https://artifacts.apis.io/vertical-insure/integrations/vertical-insure-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/vertical-insure-integration-edges.yml
- group: agent
  href: https://artifacts.apis.io/vertical-insure/agentic-access/vertical-insure-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/vertical-insure-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/vertical-insure/rules/vertical-insure-rules.yml
  title: ''
  type: Spectral
  url: rules/vertical-insure-rules.yml
- group: design
  href: https://artifacts.apis.io/vertical-insure/json-ld/vertical-insure-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/vertical-insure-context.jsonld
- group: design
  href: https://artifacts.apis.io/vertical-insure/vocabulary/vertical-insure-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/vertical-insure-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/vertical-insure/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/vertical-insure/asyncapi/vertical-insure-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/vertical-insure-webhooks.yml
- group: design
  href: https://artifacts.apis.io/vertical-insure/data-model/vertical-insure-data-model.yml
  title: ''
  type: DataModel
  url: data-model/vertical-insure-data-model.yml
- group: design
  href: https://artifacts.apis.io/vertical-insure/components/vertical-insure-components.yml
  title: ''
  type: Components
  url: components/vertical-insure-components.yml
- group: operate
  href: https://artifacts.apis.io/vertical-insure/changelog/vertical-insure-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/vertical-insure-changelog.yml
- group: design
  href: https://artifacts.apis.io/vertical-insure/conventions/vertical-insure-conventions.yml
  title: ''
  type: Conventions
  url: conventions/vertical-insure-conventions.yml
- group: start
  href: https://artifacts.apis.io/vertical-insure/sandbox/vertical-insure-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/vertical-insure-sandbox.yml
- group: auth
  title: ''
  type: Compliance
  url: https://trust.verticalinsure.com/
- group: auth
  title: ''
  type: Security
  url: https://verticalinsure.com/vulnerability-disclosure
- group: auth
  href: https://artifacts.apis.io/vertical-insure/authentication/vertical-insure-authentication.yml
  title: ''
  type: Authentication
  url: authentication/vertical-insure-authentication.yml
- group: design
  href: https://artifacts.apis.io/vertical-insure/lifecycle/vertical-insure-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/vertical-insure-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/vertical-insure/errors/vertical-insure-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/vertical-insure-problem-types.yml
- group: design
  href: https://artifacts.apis.io/vertical-insure/conformance/vertical-insure-conformance.yml
  title: ''
  type: Conformance
  url: conformance/vertical-insure-conformance.yml
- group: other
  href: https://artifacts.apis.io/vertical-insure/overlays/vertical-insure-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/vertical-insure-openapi-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/vertical-insure/llms/vertical-insure-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/vertical-insure-llms.txt
- group: auth
  href: https://artifacts.apis.io/vertical-insure/well-known/vertical-insure-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/vertical-insure-security.txt
- group: agent
  href: https://artifacts.apis.io/vertical-insure/well-known/vertical-insure-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/vertical-insure-well-known.yml
- group: other
  href: https://artifacts.apis.io/vertical-insure/hosts/vertical-insure-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/vertical-insure-hosts.yml
- group: other
  href: https://artifacts.apis.io/vertical-insure/vendors/vertical-insure-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/vertical-insure-vendors.yml
- group: build
  href: https://artifacts.apis.io/vertical-insure/packages/vertical-insure-packages.yml
  title: ''
  type: SDKs
  url: packages/vertical-insure-packages.yml
- group: build
  href: https://artifacts.apis.io/vertical-insure/packages/vertical-insure-packages.yml
  title: ''
  type: Packages
  url: packages/vertical-insure-packages.yml
- group: auth
  href: https://artifacts.apis.io/vertical-insure/security/vertical-insure-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/vertical-insure-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/vertical-insure/security/vertical-insure-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/vertical-insure-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/vertical-insure/security/vertical-insure-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/vertical-insure-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://verticalinsure.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.verticalinsure.com/
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.verticalinsure.com/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.verticalinsure.com/api
- group: design
  title: ''
  type: Webhooks
  url: https://docs.verticalinsure.com/webhooks
- group: start
  title: ''
  type: DeveloperPortal
  url: https://partners.verticalinsure.com/
- group: start
  title: ''
  type: Login
  url: https://partners.verticalinsure.com/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.verticalinsure.com/
- group: company
  title: ''
  type: Blog
  url: https://verticalinsure.com/insights/
- group: company
  title: ''
  type: News
  url: https://verticalinsure.com/news/
- group: operate
  title: ''
  type: Support
  url: https://verticalinsure.com/contact-us/
- group: auth
  title: ''
  type: TrustCenter
  url: https://trust.verticalinsure.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://verticalinsure.com/legal/terms-and-conditions/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://verticalinsure.com/legal/privacy-policy/
- group: company
  title: ''
  type: Careers
  url: https://verticalinsure.com/careers/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/vertical-insure
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/@VerticalInsure
created: '2026-12-24'
description: Vertical Insure, Inc. is an embedded insurance company that helps software platforms launch and scale insurance offerings inside their own products, from implementation through claims and customer support. Its developer platform offers a REST API (with a published OpenAPI specification), a drop-in JavaScript offer component with React and Vue packages, webhooks, test and live credentials, and a Partner Portal. It serves verticals such as sports and registrations, events, travel, rentals, education, construction, legal software and associations.
image: https://verticalinsure.com/wp-content/uploads/2026/07/Vi_Protection-Built-In.png
json_schemas:
- name: PolicyDTO_CollectiblesInsurancePolicyAttributesV2_
  property_count: 27
  slug: vertical-insure-policy-dto-collectibles-insurance-policy-attributes-v2
- name: PolicyDTO_EventDepositCancellationPolicyAttributes_
  property_count: 27
  slug: vertical-insure-policy-dto-event-deposit-cancellation-policy-attributes
- name: PolicyDTO_EventExhibitorLiabilityPolicyAttributes_
  property_count: 27
  slug: vertical-insure-policy-dto-event-exhibitor-liability-policy-attributes
- name: PolicyDTO_EventHostLiabilityRentalCoveragePolicyAttributes_
  property_count: 27
  slug: vertical-insure-policy-dto-event-host-liability-rental-coverage-policy-attributes
- name: PolicyDTO_RegistrationCancellationPolicyAttributes_
  property_count: 27
  slug: vertical-insure-policy-dto-registration-cancellation-policy-attributes
- name: Policy_PolicyAttributes_
  property_count: 46
  slug: vertical-insure-policy-policy-attributes
jsonld:
- class_count: 120
  name: Vertical Insure Context
  property_count: 249
  slug: vertical-insure-context
layout: provider
modified: '2026-12-24'
name: Vertical Insure
nav: Providers
network: true
overview: 'Vertical Insure publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 12 APIs, including Customer API, Document Signatures API, Events API, and 9 more. Tagged areas include Company, Insurance, Embedded Insurance, Insurtech, and Vertical SaaS.


  The Vertical Insure catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Vertical Insure''s developer surface includes changelog, sandbox, authentication, documentation, getting-started guide, API reference, engineering blog, and 39 more developer resources.'
plans:
- name: Vertical Insure Plans Pricing
  plan_count: 0
  slug: vertical-insure-plans-pricing
random_paper: 5
rate_limits:
- limit_count: 0
  name: Vertical Insure Rate Limits
  slug: vertical-insure-rate-limits
rules:
- authorship: generated
  effective_rule_count: 95
  extends:
  - spectral:oas
  name: Vertical Insure API Rules
  rule_count: 54
  severity_counts:
    error: 45
    hint: 0
    info: 2
    warn: 7
  slug: vertical-insure-rules
score:
  band: strong
  composite: 61.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.46
      facet: regulatory
      mean: 16.6
      score: 33.0
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 59.87
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 61.63
  coverage:
    artifact_dirs: 30
    catalog_earned: 62.8
    catalog_earned_first_party: 0.0
    catalog_gap: 52.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 40.4
    contract_governance: 35.6
    contract_quality: 75.1
    developer_ergonomics: 71.5
    discoverability: 85.7
    operational_transparency: 45.2
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 12
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Insurance
    regime_id: insurance
    score: 33.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Vertical Insure Authentication
  slug: vertical-insure-authentication
  summary_line: 4 schemes
- kind: domain-security
  name: Vertical Insure Domain Security
  slug: vertical-insure-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Vertical Insure Vulnerability Disclosure
  slug: vertical-insure-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: Vertical Insure Trust Center
  slug: vertical-insure-trust-center
  summary_line: SOC 2, GDPR
skill_count: 4
skills:
- name: manage-webhooks
  slug: vertical-insure-manage-webhooks
  url: https://artifacts.apis.io/vertical-insure/skills/vertical-insure-manage-webhooks.md
- name: policy-reporting
  slug: vertical-insure-policy-reporting
  url: https://artifacts.apis.io/vertical-insure/skills/vertical-insure-policy-reporting.md
- name: quote-and-purchase-travel
  slug: vertical-insure-quote-and-purchase-travel
  url: https://artifacts.apis.io/vertical-insure/skills/vertical-insure-quote-and-purchase-travel.md
- name: service-policy
  slug: vertical-insure-service-policy
  url: https://artifacts.apis.io/vertical-insure/skills/vertical-insure-service-policy.md
slug: vertical-insure
tags:
- Company
- Insurance
- Embedded Insurance
- Insurtech
- Vertical SaaS
- Payments
- Webhook
website: https://verticalinsure.com/
---
