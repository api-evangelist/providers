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
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 42.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 54
  human_in_the_loop: 1
  name: Preczn Agentic Access
  operation_count: 95
  slug: preczn-agentic-access
  summary_line: 95 operations · 54 acting · 1 human-in-the-loop
api_count: 1
apis:
- baseURL: https://api.preczn.com
  baseurl_source: declared
  description: The BIN Lookup API from Preczn, for bin lookup.
  name: Preczn BIN Lookup API
  slug: preczn-bin-lookup-api
- baseURL: https://api.preczn.com
  baseurl_source: declared
  description: The Boarding Domains API from Preczn, for boarding domains.
  name: Preczn Boarding Domains API
  slug: preczn-boarding-domains-api
- baseURL: https://api.preczn.com
  baseurl_source: declared
  description: The Boarding Form Templates API from Preczn, for boarding form templates.
  name: Preczn Boarding Form Templates API
  slug: preczn-boarding-form-templates-api
- baseURL: https://api.preczn.com
  baseurl_source: declared
  description: The Boarding Forms API from Preczn, for boarding forms.
  name: Preczn Boarding Forms API
  slug: preczn-boarding-forms-api
- baseURL: https://api.preczn.com
  baseurl_source: declared
  description: The Loans API from Preczn, for loans.
  name: Preczn Loans API
  slug: preczn-loans-api
- baseURL: https://api.preczn.com
  baseurl_source: declared
  description: The Merchant Contacts API from Preczn, for merchant contacts.
  name: Preczn Merchant Contacts API
  slug: preczn-merchant-contacts-api
- baseURL: https://api.preczn.com
  baseurl_source: declared
  description: The Merchant Locations API from Preczn, for merchant locations.
  name: Preczn Merchant Locations API
  slug: preczn-merchant-locations-api
- baseURL: https://api.preczn.com
  baseurl_source: declared
  description: The Merchant Vault API from Preczn, for merchant vault.
  name: Preczn Merchant Vault API
  slug: preczn-merchant-vault-api
- baseURL: https://api.preczn.com
  baseurl_source: declared
  description: The Payment Processing API from Preczn, for payment processing.
  name: Preczn Payment Processing API
  slug: preczn-payment-processing-api
- baseURL: https://api.preczn.com
  baseurl_source: declared
  description: The Payment Tokens API from Preczn, for payment tokens.
  name: Preczn Payment Tokens API
  slug: preczn-payment-tokens-api
- baseURL: https://api.preczn.com
  baseurl_source: declared
  description: The Plans API from Preczn, for plans.
  name: Preczn Plans API
  slug: preczn-plans-api
- baseURL: https://api.preczn.com
  baseurl_source: declared
  description: The Requirements Template API from Preczn, for requirements template.
  name: Preczn Requirements Template API
  slug: preczn-requirements-template-api
- baseURL: https://api.preczn.com
  baseurl_source: declared
  description: The SAQ API from Preczn, for saq.
  name: Preczn SAQ API
  slug: preczn-saq-api
- baseURL: https://api.preczn.com
  baseurl_source: declared
  description: The Session Management API from Preczn, for session management.
  name: Preczn Session Management API
  slug: preczn-session-management-api
- baseURL: https://api.preczn.com
  baseurl_source: declared
  description: The Token Migrations API from Preczn, for token migrations.
  name: Preczn Token Migrations API
  slug: preczn-token-migrations-api
- baseURL: https://api.preczn.com
  baseurl_source: declared
  description: The Webhooks API API from Preczn, for webhooks api.
  name: Preczn Webhooks API
  slug: preczn-webhooks-api-api
artifact_total: 33
asyncapis:
- description: ''
  name: Preczn Webhooks
  slug: preczn-webhooks
common:
- group: agent
  href: https://artifacts.apis.io/preczn/agentic-access/preczn-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/preczn-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/preczn/rules/preczn-rules.yml
  title: ''
  type: Spectral
  url: rules/preczn-rules.yml
- group: design
  href: https://artifacts.apis.io/preczn/json-ld/preczn-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/preczn-context.jsonld
- group: design
  href: https://artifacts.apis.io/preczn/vocabulary/preczn-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/preczn-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/preczn/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/preczn/asyncapi/preczn-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/preczn-webhooks.yml
- group: design
  href: https://artifacts.apis.io/preczn/data-model/preczn-data-model.yml
  title: ''
  type: DataModel
  url: data-model/preczn-data-model.yml
- group: design
  href: https://artifacts.apis.io/preczn/conventions/preczn-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/preczn-conventions.yml
- group: design
  href: https://artifacts.apis.io/preczn/conventions/preczn-conventions.yml
  title: ''
  type: Conventions
  url: conventions/preczn-conventions.yml
- group: auth
  title: ''
  type: Compliance
  url: https://trust.preczn.com/
- group: auth
  href: https://artifacts.apis.io/preczn/authentication/preczn-authentication.yml
  title: ''
  type: Authentication
  url: authentication/preczn-authentication.yml
- group: design
  href: https://artifacts.apis.io/preczn/errors/preczn-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/preczn-problem-types.yml
- group: design
  href: https://artifacts.apis.io/preczn/conformance/preczn-conformance.yml
  title: ''
  type: Conformance
  url: conformance/preczn-conformance.yml
- group: agent
  href: https://artifacts.apis.io/preczn/llms/preczn-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/preczn-llms.txt
- group: agent
  href: https://artifacts.apis.io/preczn/well-known/preczn-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/preczn-well-known.yml
- group: other
  href: https://artifacts.apis.io/preczn/hosts/preczn-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/preczn-hosts.yml
- group: other
  href: https://artifacts.apis.io/preczn/vendors/preczn-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/preczn-vendors.yml
- group: operate
  title: ''
  type: ChangeLog
  url: https://docs.preczn.com/changelog
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.preczn.com/docs/getting-started
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Preczn
- group: auth
  href: https://artifacts.apis.io/preczn/security/preczn-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/preczn-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/preczn/security/preczn-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/preczn-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.preczn.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.preczn.com/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.preczn.com/reference/payment-processing
created: '2026-12-19'
description: Preczn is a stub company identified in the secondary-market harvest backlog. It currently has no publicly documented API, website, or detailed corporate information available. The profile serves as a placeholder for future enrichment when authoritative sources become available, ensuring the provider can be tracked within the API Evangelist ecosystem.
image: https://www.preczn.com/brand/og-card.png
json_schemas:
- name: ConnectionSpecificRequirements
  property_count: 27
  slug: preczn-connection-specific-requirements
- name: FormDto
  property_count: 24
  slug: preczn-form-dto
- name: MerchantOut
  property_count: 47
  slug: preczn-merchant-out
- name: Merchant
  property_count: 34
  slug: preczn-merchant
- name: TransactionRequest
  property_count: 32
  slug: preczn-transaction-request
- name: UpdateMerchant
  property_count: 33
  slug: preczn-update-merchant
jsonld:
- class_count: 120
  name: Preczn Context
  property_count: 292
  slug: preczn-context
layout: provider
modified: '2026-12-19'
name: Preczn
nav: Providers
network: true
overview: 'Preczn publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 16 APIs, including BIN Lookup API, Boarding Domains API, Boarding Form Templates API, and 13 more. Tagged areas include Company, Data, Technology, and Platform.


  The Preczn catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Preczn''s developer surface includes authentication, changelog, getting-started guide, documentation, API reference, and 20 more developer resources.'
random_paper: 18
rules:
- authorship: generated
  effective_rule_count: 93
  extends:
  - spectral:oas
  name: Preczn API Rules
  rule_count: 52
  severity_counts:
    error: 41
    hint: 0
    info: 2
    warn: 9
  slug: preczn-rules
score:
  band: developing
  composite: 42.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.45
      facet: regulatory
      mean: 15.1
      score: 18.1
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 42.32
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 42.07
  coverage:
    artifact_dirs: 22
    catalog_earned: 57.8
    catalog_earned_first_party: 0.0
    catalog_gap: 57.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 12.8
    contract_governance: 22.0
    contract_quality: 76.1
    developer_ergonomics: 41.3
    discoverability: 64.3
    operational_transparency: 26.2
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 16
    mcp: unknown
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 18.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Preczn Authentication
  slug: preczn-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Preczn Domain Security
  slug: preczn-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
- kind: trust-center
  name: Preczn Trust Center
  slug: preczn-trust-center
  summary_line: SOC 2
skill_count: 4
skills:
- name: preczn-create-and-onboard-merchant
  slug: preczn-create-and-onboard-merchant
  url: https://artifacts.apis.io/preczn/skills/preczn-create-and-onboard-merchant.md
- name: preczn-create-and-retrieve-token
  slug: preczn-create-and-retrieve-token
  url: https://artifacts.apis.io/preczn/skills/preczn-create-and-retrieve-token.md
- name: preczn-create-form-and-set-primary-location
  slug: preczn-create-form-and-set-primary-location
  url: https://artifacts.apis.io/preczn/skills/preczn-create-form-and-set-primary-location.md
- name: preczn-manage-webhooks
  slug: preczn-manage-webhooks
  url: https://artifacts.apis.io/preczn/skills/preczn-manage-webhooks.md
slug: preczn
tags:
- Company
- Data
- Technology
- Platform
website: https://www.preczn.com/
---
