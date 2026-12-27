---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Self-serve signup
  onboarding: self-serve
  pricing: unknown
  public: false
  source:
  - authentication
  - security
  - sandbox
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
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 60.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 18
  human_in_the_loop: 0
  name: Lumanu Agentic Access
  operation_count: 40
  slug: lumanu-agentic-access
  summary_line: 40 operations · 18 acting
api_count: 1
apis:
- baseURL: https://api.demo.lumanu.link/api/rest
  baseurl_source: declared
  description: The Funding API from Lumanu, for funding.
  name: Lumanu Funding API
  slug: lumanu-funding-api
- baseURL: https://api.demo.lumanu.link/api/rest
  baseurl_source: declared
  description: The Payable API from Lumanu, for payable.
  name: Lumanu Payable API
  slug: lumanu-payable-api
- baseURL: https://api.demo.lumanu.link/api/rest
  baseurl_source: declared
  description: The Role API from Lumanu, for role.
  name: Lumanu Role API
  slug: lumanu-role-api
- baseURL: https://api.demo.lumanu.link/api/rest
  baseurl_source: declared
  description: The User API from Lumanu, for user.
  name: Lumanu User API
  slug: lumanu-user-api
- baseURL: https://api.demo.lumanu.link/api/rest
  baseurl_source: declared
  description: The Workspace API from Lumanu, for workspace.
  name: Lumanu Workspace API
  slug: lumanu-workspace-api
artifact_total: 19
asyncapis:
- description: ''
  name: Lumanu Webhooks
  slug: lumanu-webhooks
common:
- group: agent
  href: https://artifacts.apis.io/lumanu/agentic-access/lumanu-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/lumanu-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/lumanu/rules/lumanu-rules.yml
  title: ''
  type: Spectral
  url: rules/lumanu-rules.yml
- group: design
  href: https://artifacts.apis.io/lumanu/json-ld/lumanu-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/lumanu-context.jsonld
- group: design
  href: https://artifacts.apis.io/lumanu/vocabulary/lumanu-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/lumanu-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/lumanu/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/lumanu/asyncapi/lumanu-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/lumanu-webhooks.yml
- group: design
  href: https://artifacts.apis.io/lumanu/data-model/lumanu-data-model.yml
  title: ''
  type: DataModel
  url: data-model/lumanu-data-model.yml
- group: design
  href: https://artifacts.apis.io/lumanu/conventions/lumanu-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/lumanu-conventions.yml
- group: design
  href: https://artifacts.apis.io/lumanu/conventions/lumanu-conventions.yml
  title: ''
  type: Conventions
  url: conventions/lumanu-conventions.yml
- group: start
  href: https://artifacts.apis.io/lumanu/sandbox/lumanu-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/lumanu-sandbox.yml
- group: auth
  href: https://artifacts.apis.io/lumanu/authentication/lumanu-authentication.yml
  title: ''
  type: Authentication
  url: authentication/lumanu-authentication.yml
- group: design
  href: https://artifacts.apis.io/lumanu/errors/lumanu-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/lumanu-problem-types.yml
- group: design
  href: https://artifacts.apis.io/lumanu/conformance/lumanu-conformance.yml
  title: ''
  type: Conformance
  url: conformance/lumanu-conformance.yml
- group: agent
  href: https://artifacts.apis.io/lumanu/llms/lumanu-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/lumanu-llms.txt
- group: agent
  href: https://artifacts.apis.io/lumanu/well-known/lumanu-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/lumanu-well-known.yml
- group: other
  href: https://artifacts.apis.io/lumanu/hosts/lumanu-hosts.yml
  title: ''
  type: Hosts
  url: hosts/lumanu-hosts.yml
- group: other
  href: https://artifacts.apis.io/lumanu/vendors/lumanu-vendors.yml
  title: ''
  type: Vendors
  url: vendors/lumanu-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.lumanu.com/terms-and-conditions
- group: operate
  title: ''
  type: Support
  url: https://help.lumanu.com/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.lumanu.com/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.lumanu.com/privacy-policy
- group: commercial
  title: ''
  type: Pricing
  url: https://www.lumanu.com/pricing
- group: operate
  title: ''
  type: ChangeLog
  url: https://developers.lumanu.com/changelog
- group: company
  title: ''
  type: Blog
  url: https://www.lumanu.com/blog/lumanu-plaid
- group: docs
  title: ''
  type: APIReference
  url: https://developers.lumanu.com/reference
- group: start
  title: ''
  type: GettingStarted
  url: https://developers.lumanu.com/docs/quickstart-guide
- group: docs
  title: ''
  type: Documentation
  url: https://developers.lumanu.com/
- group: auth
  href: https://artifacts.apis.io/lumanu/security/lumanu-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/lumanu-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.lumanu.com/
created: '2026-12-15'
description: Lumanu provides a payment and compliance infrastructure tailored for the creator economy. It acts as the merchant of record, handling onboarding, compliance, payouts, and tax reporting for creators, brands, agencies, and platforms. The service streamlines payments and regulatory obligations, enabling seamless monetization across multiple channels while ensuring legal and financial compliance.
image: https://framerusercontent.com/assets/T7HJMx9B8K40fToZYsLOwDto0E.png
json_schemas:
- name: CustomFieldPolicy
  property_count: 6
  slug: lumanu-custom-field-policy
- name: Funding
  property_count: 24
  slug: lumanu-funding
- name: PartnerInvite
  property_count: 13
  slug: lumanu-partner-invite
- name: Partner
  property_count: 12
  slug: lumanu-partner
- name: Payable
  property_count: 19
  slug: lumanu-payable
- name: Workspace
  property_count: 8
  slug: lumanu-workspace
jsonld:
- class_count: 12
  name: Lumanu Context
  property_count: 70
  slug: lumanu-context
layout: provider
modified: '2026-12-15'
name: Lumanu
nav: Providers
network: true
overview: 'Lumanu publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 5 APIs, including Funding API, Payable API, Role API, and 2 more. Tagged areas include Company, Payments, Compliance, Creator Economy, and Fintech.


  The Lumanu catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Lumanu''s developer surface includes sandbox, authentication, support, pricing, changelog, engineering blog, API reference, and 22 more developer resources.'
plans:
- name: Lumanu Plans Pricing
  plan_count: 0
  slug: lumanu-plans-pricing
random_paper: 18
rules:
- authorship: generated
  effective_rule_count: 93
  extends:
  - spectral:oas
  name: Lumanu API Rules
  rule_count: 52
  severity_counts:
    error: 47
    hint: 0
    info: 3
    warn: 2
  slug: lumanu-rules
score:
  band: developing
  composite: 49.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.06
      facet: regulatory
      mean: 19.5
      score: 19.9
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 50.07
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 49.42
  coverage:
    artifact_dirs: 24
    catalog_earned: 62.8
    catalog_earned_first_party: 0.0
    catalog_gap: 52.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.2
  facets:
    access_clarity: 25.5
    contract_governance: 22.0
    contract_quality: 77.3
    developer_ergonomics: 55.2
    discoverability: 73.2
    operational_transparency: 35.7
  previous_composite: 49.2
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 5
    mcp: unknown
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 19.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Lumanu Authentication
  slug: lumanu-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Lumanu Domain Security
  slug: lumanu-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 1
skills:
- name: lumanu-create-funding-and-link-payment
  slug: lumanu-create-funding-and-link-payment
  url: https://artifacts.apis.io/lumanu/skills/lumanu-create-funding-and-link-payment.md
slug: lumanu
tags:
- Company
- Payments
- Compliance
- Creator Economy
- Fintech
website: https://www.lumanu.com/
---
