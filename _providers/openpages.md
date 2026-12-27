---
access_model:
  confidence: medium
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: quarter
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: false
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 39.7
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Data-centric GRC REST API for IBM OpenPages, specified in terms of resources, their URIs, and the actions that can be performed on those URIs. Available as v1 and v2. The API is hosted per service ins
  name: IBM OpenPages GRC REST API
  slug: ibm-openpages-grc-rest-api
artifact_total: 8
asyncapis:
- description: ''
  name: Openpages Events Webhooks
  slug: openpages-events-webhooks
common:
- group: commercial
  href: https://artifacts.apis.io/openpages/plans/openpages-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/openpages-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/openpages/llms/openpages-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/openpages-llms.txt
- group: auth
  href: https://artifacts.apis.io/openpages/well-known/openpages-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/openpages-security.txt
- group: agent
  href: https://artifacts.apis.io/openpages/well-known/openpages-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/openpages-well-known.yml
- group: other
  href: https://artifacts.apis.io/openpages/hosts/openpages-hosts.yml
  title: ''
  type: Hosts
  url: hosts/openpages-hosts.yml
- group: other
  href: https://artifacts.apis.io/openpages/vendors/openpages-vendors.yml
  title: ''
  type: Vendors
  url: vendors/openpages-vendors.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/IBM
- group: other
  title: Ibm
  type: ParentCompany
  url: https://apis.io/providers/ibm/
- group: auth
  href: https://artifacts.apis.io/openpages/security/openpages-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/openpages-vulnerability-disclosure.yml
- group: auth
  title: ''
  type: Security
  url: https://www.ibm.com/trust/security-psirt
- group: start
  title: ''
  type: DeveloperPortal
  url: https://cloud.ibm.com/docs/openpages
- group: docs
  title: ''
  type: Documentation
  url: https://cloud.ibm.com/docs/openpages
- group: docs
  title: ''
  type: APIReference
  url: https://cloud.ibm.com/apidocs/openpages
- group: start
  title: ''
  type: GettingStarted
  url: https://cloud.ibm.com/docs/openpages?topic=openpages-gettingstartedtutorial
- group: company
  title: ''
  type: Website
  url: https://www.ibm.com/products/openpages
- group: commercial
  title: ''
  type: Pricing
  url: https://cloud.ibm.com/docs/openpages?topic=openpages-openpages-choose-plan
- group: commercial
  title: ''
  type: Pricing
  url: https://www.ibm.com/products/openpages/pricing
- group: start
  title: ''
  type: SignUp
  url: https://cloud.ibm.com/registration
- group: start
  title: ''
  type: Login
  url: https://cloud.ibm.com/login
- group: operate
  title: ''
  type: Support
  url: https://cloud.ibm.com/docs/openpages?topic=openpages-help-and-support
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.ibm.com/legal
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.ibm.com/privacy
- group: operate
  title: ''
  type: StatusPage
  url: https://cloud.ibm.com/status
- group: operate
  title: ''
  type: ChangeLog
  url: https://cloud.ibm.com/docs/openpages?topic=openpages-openpages-relnotes
- group: operate
  href: https://artifacts.apis.io/openpages/changelog/openpages-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/openpages-changelog.yml
- group: build
  href: https://artifacts.apis.io/openpages/cli/openpages-cli.yml
  title: ''
  type: CLI
  url: cli/openpages-cli.yml
- group: auth
  href: https://artifacts.apis.io/openpages/authentication/openpages-authentication.yml
  title: ''
  type: Authentication
  url: authentication/openpages-authentication.yml
- group: design
  href: https://artifacts.apis.io/openpages/asyncapi/openpages-events-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/openpages-events-webhooks.yml
- group: design
  href: https://artifacts.apis.io/openpages/lifecycle/openpages-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/openpages-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/openpages/conformance/openpages-conformance.yml
  title: ''
  type: Conformance
  url: conformance/openpages-conformance.yml
- group: auth
  href: https://artifacts.apis.io/openpages/security/openpages-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/openpages-domain-security.yml
coverage:
  detail: the company publishes developer documentation but serves no machine-readable contract from it
  evidence:
  - status: 401
    url: https://cloud.ibm.com/mcp
  - status: 200
    url: https://www.ibm.com/products/openpages
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-07-17'
description: IBM OpenPages is an AI-driven, unified governance, risk, and compliance (GRC) platform delivered as a managed service on IBM Cloud. Originally founded as OpenPages Inc. (a Matrix Partners portfolio company) and acquired by IBM in 2010, it consolidates operational risk, regulatory compliance, financial controls, policy, IT governance, third-party risk, and model/AI governance (watsonx.governance) into one system of record. OpenPages exposes a data-centric GRC REST API (v1 and v2), an ObjectManager CLI (ibmcloud openpages), IBM Cloud IAM authentication, and event notifications (CloudEvents v1.0) so teams can automate configuration, integrate risk data, and drive event-driven workflows.
finops:
- has_sources: true
  method: derived
  name: OpenPages Finops
  primary_unit: ''
  service_category: ''
  slug: openpages-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/openpages.png
layout: provider
modified: '2026-08-21'
name: OpenPages
nav: Providers
network: true
overview: 'OpenPages is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, B2B, Governance, Risk Management, and Compliance.


  The OpenPages catalog on APIs.io includes 1 event-driven AsyncAPI specification.


  OpenPages'' developer surface includes documentation, API reference, getting-started guide, pricing, signup flow, support, changelog, and 24 more developer resources.'
plans:
- name: OpenPages Plans Pricing
  plan_count: 5
  slug: openpages-plans-pricing
random_paper: 2
rate_limits:
- limit_count: 0
  name: OpenPages Rate Limits
  slug: openpages-rate-limits
score:
  band: developing
  composite: 53.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.53
      facet: regulatory
      mean: 15.1
      score: 32.0
      weight: 0.15
    base: 50.83
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 53.37
  coverage:
    artifact_dirs: 23
    catalog_earned: 44.0
    catalog_earned_first_party: 12.0
    catalog_gap: 71.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 18.2
    contract_quality: 39.0
    developer_ergonomics: 62.8
    discoverability: 75.0
    operational_transparency: 50.0
  previous_composite: 53.4
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 32.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/openpages/openpages-2026-08-07T190623.png
security:
- kind: authentication
  name: OpenPages Authentication
  slug: openpages-authentication
  summary_line: oauth2/http · 1 scheme
- kind: domain-security
  name: OpenPages Domain Security
  slug: openpages-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: OpenPages Vulnerability Disclosure
  slug: openpages-vulnerability-disclosure
  summary_line: Hackerone · security.txt · contact published
slug: openpages
tags:
- Company
- B2B
- Governance
- Risk Management
- Compliance
- GRC
- Regulatory Compliance
- Enterprise Software
- Watsonx
- Audit
website: https://www.ibm.com/products/openpages
---
