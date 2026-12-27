---
access_model:
  confidence: low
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
    error_semantics: verified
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
  score: 36.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 13
  human_in_the_loop: 0
  name: Credit Key Agentic Access
  operation_count: 22
  slug: credit-key-agentic-access
  summary_line: 22 operations · 13 acting
api_count: 1
apis:
- description: The Authentication API from Credit Key, for authentication.
  name: Credit Key Authentication API
  slug: credit-key-authentication-api
- description: The Companies API from Credit Key, for companies.
  name: Credit Key Companies API
  slug: credit-key-companies-api
- description: The Hosted API from Credit Key, for hosted.
  name: Credit Key Hosted API
  slug: credit-key-hosted-api
- description: The Orders API from Credit Key, for orders.
  name: Credit Key Orders API
  slug: credit-key-orders-api
- description: The Webhooks API from Credit Key, for webhooks.
  name: Credit Key Webhooks API
  slug: credit-key-webhooks-api
artifact_total: 13
asyncapis:
- description: ''
  name: Credit Key Webhooks
  slug: credit-key-webhooks
common:
- group: agent
  href: https://artifacts.apis.io/credit-key/agentic-access/credit-key-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/credit-key-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/credit-key/rules/credit-key-rules.yml
  title: ''
  type: Spectral
  url: rules/credit-key-rules.yml
- group: design
  href: https://artifacts.apis.io/credit-key/json-ld/credit-key-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/credit-key-context.jsonld
- group: design
  href: https://artifacts.apis.io/credit-key/vocabulary/credit-key-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/credit-key-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/credit-key/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/credit-key/asyncapi/credit-key-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/credit-key-webhooks.yml
- group: design
  href: https://artifacts.apis.io/credit-key/data-model/credit-key-data-model.yml
  title: ''
  type: DataModel
  url: data-model/credit-key-data-model.yml
- group: auth
  href: https://artifacts.apis.io/credit-key/authentication/credit-key-authentication.yml
  title: ''
  type: Authentication
  url: authentication/credit-key-authentication.yml
- group: design
  href: https://artifacts.apis.io/credit-key/errors/credit-key-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/credit-key-problem-types.yml
- group: design
  href: https://artifacts.apis.io/credit-key/conformance/credit-key-conformance.yml
  title: ''
  type: Conformance
  url: conformance/credit-key-conformance.yml
- group: agent
  href: https://artifacts.apis.io/credit-key/llms/credit-key-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/credit-key-llms.txt
- group: agent
  href: https://artifacts.apis.io/credit-key/well-known/credit-key-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/credit-key-well-known.yml
- group: build
  href: https://artifacts.apis.io/credit-key/packages/credit-key-packages.yml
  title: ''
  type: SDKs
  url: packages/credit-key-packages.yml
- group: build
  href: https://artifacts.apis.io/credit-key/packages/credit-key-packages.yml
  title: ''
  type: Packages
  url: packages/credit-key-packages.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.creditkey.com/legal/terms-of-service-and-electronic-disclosures
- group: operate
  title: ''
  type: Support
  url: https://www.creditkey.com/support
- group: start
  title: ''
  type: SignUp
  url: https://www.creditkey.com/borrowers/create-account
- group: auth
  title: ''
  type: Security
  url: https://www.creditkey.com/legal/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.creditkey.com/legal/privacy-policy
- group: company
  title: ''
  type: Newsroom
  url: https://www.creditkey.com/press
- group: company
  title: ''
  type: Blog
  url: https://blog.creditkey.com
- group: docs
  title: ''
  type: APIReference
  url: https://docs.creditkey.com/reference
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.creditkey.com/docs/getting-started
- group: docs
  title: ''
  type: Documentation
  url: https://docs.creditkey.com/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/creditkey
- group: other
  href: https://artifacts.apis.io/credit-key/hosts/credit-key-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/credit-key-hosts.yml
- group: other
  href: https://artifacts.apis.io/credit-key/vendors/credit-key-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/credit-key-vendors.yml
- group: auth
  href: https://artifacts.apis.io/credit-key/security/credit-key-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/credit-key-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.creditkey.com
coverage:
  checked: '2026-12-18'
  detail: Root site returns HTML with no API spec and /developers page is missing (404).
  evidence:
  - status: 200
    url: https://www.creditkey.com
  - status: error
    url: https://www.creditkey.com/developers
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-10-11'
description: Credit Key provides a B2B payment platform that offers buy‑now‑pay‑later financing, net‑30 terms, and installment options for wholesale distributors, technology vendors, and restaurant equipment suppliers. By underwriting credit at the point of sale, Credit Key enables merchants to increase conversions, average order value, and cash‑flow efficiency while assuming the risk of repayment. The platform includes a merchant portal, a consumer‑facing Credit Key Card, and an API for integrating financing into e‑commerce and in‑store checkout flows.
image: https://www.creditkey.com/site-images/e637fc251e422f190d41c6ba.png
jsonld:
- class_count: 37
  name: Credit Key Context
  property_count: 81
  slug: credit-key-context
layout: provider
modified: '2026-10-11'
name: Credit Key
nav: Providers
network: true
overview: 'Credit Key publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 5 APIs, including Authentication API, Companies API, Hosted API, and 2 more. Tagged areas include B2B Payments, Financing, Buy Now Pay Later, Credit, and Wholesale.


  The Credit Key catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Credit Key''s developer surface includes authentication, support, signup flow, engineering blog, API reference, getting-started guide, documentation, and 22 more developer resources.'
random_paper: 9
rules:
- authorship: generated
  effective_rule_count: 90
  extends:
  - spectral:oas
  name: Credit Key API Rules
  rule_count: 49
  severity_counts:
    error: 46
    hint: 0
    info: 1
    warn: 2
  slug: credit-key-rules
score:
  band: developing
  composite: 45.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.7
      facet: regulatory
      mean: 19.5
      score: 24.2
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 45.34
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 45.34
  coverage:
    artifact_dirs: 23
    catalog_earned: 43.8
    catalog_earned_first_party: 0.0
    catalog_gap: 71.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 22.0
    contract_quality: 70.5
    developer_ergonomics: 55.2
    discoverability: 57.1
    operational_transparency: 21.4
  previous_composite: 45.3
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 100.0
      total: 5
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 24.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/credit-key/credit-key-2026-11-03T125549.png
security:
- kind: authentication
  name: Credit Key Authentication
  slug: credit-key-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Credit Key Domain Security
  slug: credit-key-domain-security
  summary_line: TLSv1.2 · HSTS · DMARC
skill_count: 2
skills:
- name: credit-key-authentication-login-get-profile
  slug: credit-key-authentication-login-get-profile
  url: https://artifacts.apis.io/credit-key/skills/credit-key-authentication-login-get-profile.md
- name: credit-key-webhook-crud
  slug: credit-key-webhook-crud
  url: https://artifacts.apis.io/credit-key/skills/credit-key-webhook-crud.md
slug: credit-key
tags:
- B2B Payments
- Financing
- Buy Now Pay Later
- Credit
- Wholesale
website: https://www.creditkey.com
---
