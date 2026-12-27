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
  band: agent-native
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
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: verified
    idempotency: verified
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: verified
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 55.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 20
  human_in_the_loop: 0
  name: Truemed Agentic Access
  operation_count: 37
  slug: truemed-agentic-access
  summary_line: 37 operations · 20 acting
api_count: 1
apis:
- description: REST API for merchants to manage payments, eligibility checks, and documentation generation.
  name: Truemed API
  slug: truemed-api
- baseURL: https://dev-api.truemed.com
  baseurl_source: declared
  description: The disputes API from Truemed — 8 operation(s) for disputes.
  name: Truemed Disputes API
  slug: truemed-disputes-api
- baseURL: https://dev-api.truemed.com
  baseurl_source: declared
  description: The eligibility API from Truemed — 3 operation(s) for eligibility.
  name: Truemed Eligibility API
  slug: truemed-eligibility-api
- baseURL: https://dev-api.truemed.com
  baseurl_source: declared
  description: The files API from Truemed — 3 operation(s) for files.
  name: Truemed Files API
  slug: truemed-files-api
- baseURL: https://dev-api.truemed.com
  baseurl_source: declared
  description: The paymentSessions API from Truemed — 7 operation(s) for paymentsessions.
  name: Truemed Payment Sessions API
  slug: truemed-paymentsessions-api
- baseURL: https://dev-api.truemed.com
  baseurl_source: declared
  description: The paymentTokens API from Truemed — 6 operation(s) for paymenttokens.
  name: Truemed Payment Tokens API
  slug: truemed-paymenttokens-api
- baseURL: https://dev-api.truemed.com
  baseurl_source: declared
  description: The qualificationSessions API from Truemed — 3 operation(s) for qualificationsessions.
  name: Truemed Qualification Sessions API
  slug: truemed-qualificationsessions-api
- baseURL: https://dev-api.truemed.com
  baseurl_source: declared
  description: The reconciliations API from Truemed — 2 operation(s) for reconciliations.
  name: Truemed Reconciliations API
  slug: truemed-reconciliations-api
- baseURL: https://dev-api.truemed.com
  baseurl_source: declared
  description: The Product Catalog API from Truemed — 5 operation(s) for product catalog.
  name: Truemed Product Catalog API
  slug: truemed-product-catalog-api
artifact_total: 20
asyncapis:
- description: ''
  name: Truemed Webhooks
  slug: truemed-webhooks
common:
- group: other
  href: https://artifacts.apis.io/truemed/capabilities/truemed-capability-edges.yml
  title: Truemed Business Capability Map
  type: CapabilityMap
  url: capabilities/truemed-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/truemed/agentic-access/truemed-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/truemed-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/truemed/rules/truemed-rules.yml
  title: ''
  type: Spectral
  url: rules/truemed-rules.yml
- group: design
  href: https://artifacts.apis.io/truemed/json-ld/truemed-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/truemed-context.jsonld
- group: design
  href: https://artifacts.apis.io/truemed/vocabulary/truemed-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/truemed-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/truemed/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/truemed/asyncapi/truemed-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/truemed-webhooks.yml
- group: design
  href: https://artifacts.apis.io/truemed/data-model/truemed-data-model.yml
  title: ''
  type: DataModel
  url: data-model/truemed-data-model.yml
- group: operate
  href: https://artifacts.apis.io/truemed/changelog/truemed-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/truemed-changelog.yml
- group: design
  href: https://artifacts.apis.io/truemed/conventions/truemed-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/truemed-conventions.yml
- group: design
  href: https://artifacts.apis.io/truemed/conventions/truemed-conventions.yml
  title: ''
  type: Conventions
  url: conventions/truemed-conventions.yml
- group: auth
  title: ''
  type: Compliance
  url: https://trust.truemed.com/
- group: auth
  href: https://artifacts.apis.io/truemed/authentication/truemed-authentication.yml
  title: ''
  type: Authentication
  url: authentication/truemed-authentication.yml
- group: design
  href: https://artifacts.apis.io/truemed/errors/truemed-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/truemed-problem-types.yml
- group: design
  href: https://artifacts.apis.io/truemed/conformance/truemed-conformance.yml
  title: ''
  type: Conformance
  url: conformance/truemed-conformance.yml
- group: agent
  href: https://artifacts.apis.io/truemed/llms/truemed-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/truemed-llms.txt
- group: auth
  href: https://artifacts.apis.io/truemed/well-known/truemed-support-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/truemed-support-security.txt
- group: auth
  href: https://artifacts.apis.io/truemed/well-known/truemed-help-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/truemed-help-security.txt
- group: auth
  href: https://artifacts.apis.io/truemed/well-known/truemed-docs-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/truemed-docs-security.txt
- group: auth
  href: https://artifacts.apis.io/truemed/well-known/truemed-developers-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/truemed-developers-security.txt
- group: agent
  href: https://artifacts.apis.io/truemed/well-known/truemed-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/truemed-well-known.yml
- group: other
  href: https://artifacts.apis.io/truemed/hosts/truemed-hosts.yml
  title: ''
  type: Hosts
  url: hosts/truemed-hosts.yml
- group: other
  href: https://artifacts.apis.io/truemed/vendors/truemed-vendors.yml
  title: ''
  type: Vendors
  url: vendors/truemed-vendors.yml
- group: operate
  title: ''
  type: Support
  url: https://help.truemed.com
- group: start
  title: ''
  type: Login
  url: https://api.truemed.com/admin/login/?next=/admin/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developers.truemed.com/welcome
- group: operate
  title: ''
  type: ChangeLog
  url: https://docs.truemed.com/changelog
- group: start
  title: ''
  type: GettingStarted
  url: https://developers.truemed.com/guides/get-started/stripe-onboarding
- group: auth
  href: https://artifacts.apis.io/truemed/security/truemed-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/truemed-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/truemed/security/truemed-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/truemed-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://truemed.com/
- group: docs
  title: ''
  type: Documentation
  url: https://developers.truemed.com/
- group: docs
  title: ''
  type: APIReference
  url: https://developers.truemed.com/api-reference
- group: company
  title: ''
  type: Blog
  url: https://www.truemed.com/blog
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.truemed.com/legal/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.truemed.com/legal/privacy
created: '2026-11-15'
description: Truemed is a health‑benefits platform that enables consumers to use pre‑tax HSA/FSA dollars for eligible health‑related purchases. By integrating with partner brands, Truemed provides a clinical intake flow, eligibility review by licensed clinicians, and issuance of a Letter of Medical Necessity, allowing compliant payment and documentation. The service aims to simplify tax‑advantaged spending, offering average savings of around 30% for users. Truemed operates a REST API for merchants to manage payments, eligibility checks, and documentation generation, with production endpoints at https://api.truemed.com and a developer portal at https://developers.truemed.com.
image: https://www.truemed.com/images/og-image.jpg
jsonld:
- class_count: 120
  name: Truemed Context
  property_count: 156
  slug: truemed-context
layout: provider
modified: '2026-11-15'
name: Truemed
nav: Providers
network: true
overview: 'Truemed publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 9 APIs, including Disputes API, Eligibility API, Files API, and 6 more. Tagged areas include Company, Health, Fintech, HSA, and FSA.


  The Truemed catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Truemed''s developer surface includes changelog, authentication, support, getting-started guide, documentation, API reference, engineering blog, and 29 more developer resources.'
random_paper: 38
rules:
- authorship: generated
  effective_rule_count: 97
  extends:
  - spectral:oas
  name: Truemed API Rules
  rule_count: 56
  severity_counts:
    error: 49
    hint: 0
    info: 1
    warn: 6
  slug: truemed-rules
score:
  band: strong
  composite: 54.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.82
      facet: regulatory
      mean: 12.1
      score: 24.2
      weight: 0.15
    - against: peer mean
      contribution: 1.51
      facet: upsert
      mean: 7.06
      score: 22.2
      weight: 0.1
    base: 51.54
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 54.86
  coverage:
    artifact_dirs: 27
    catalog_earned: 53.8
    catalog_earned_first_party: 0.0
    catalog_gap: 61.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 40.4
    contract_governance: 22.0
    contract_quality: 67.5
    developer_ergonomics: 57.6
    discoverability: 83.9
    operational_transparency: 31.0
  previous_composite: 54.9
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 8
    mcp: unknown
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 24.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 22.2
security:
- kind: authentication
  name: Truemed Authentication
  slug: truemed-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Truemed Domain Security
  slug: truemed-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Truemed Trust Center
  slug: truemed-trust-center
  summary_line: SOC 2
skill_count: 4
skills:
- name: truemed-create-and-retrieve-payment-token
  slug: truemed-create-and-retrieve-payment-token
  url: https://artifacts.apis.io/truemed/skills/truemed-create-and-retrieve-payment-token.md
- name: truemed-files-upload-download
  slug: truemed-files-upload-download
  url: https://artifacts.apis.io/truemed/skills/truemed-files-upload-download.md
- name: truemed-list-and-detail-catalog-items
  slug: truemed-list-and-detail-catalog-items
  url: https://artifacts.apis.io/truemed/skills/truemed-list-and-detail-catalog-items.md
- name: truemed-qualification-session-management
  slug: truemed-qualification-session-management
  url: https://artifacts.apis.io/truemed/skills/truemed-qualification-session-management.md
slug: truemed
tags:
- Company
- Health
- Fintech
- HSA
- FSA
- Payments
website: https://truemed.com/
---
