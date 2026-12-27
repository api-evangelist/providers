---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Self-serve signup
  onboarding: self-serve
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 31.7
  scored_at: '2026-12-26'
api_count: 4
apis:
- description: Netmaker API documented at https://docs.netmaker.io
  name: Netmaker API
  slug: netmaker-api
- baseURL: https://openapi.netmaker.io
  baseurl_source: declared
  description: Netmaker client installation API as documented publicly. Contract generated from the documentation by API Evangelist (2026-12-16); not the provider's own document.
  name: Netmaker client installation API
  slug: client-installation-api
- baseURL: https://openapi.netmaker.io
  baseurl_source: declared
  description: Netmaker core API as documented publicly. Contract generated from the documentation by API Evangelist (2026-12-16); not the provider's own document.
  name: Netmaker core API
  slug: core-api
- baseURL: https://openapi.netmaker.io
  baseurl_source: declared
  description: Netmaker How To Guides API as documented publicly. Contract generated from the documentation by API Evangelist (2026-12-16); not the provider's own document.
  name: Netmaker How To Guides API
  slug: how-to-guides-api
artifact_total: 14
common:
- group: commercial
  href: https://artifacts.apis.io/netmaker/plans/netmaker-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/netmaker-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/netmaker/rules/netmaker-rules.yml
  title: ''
  type: Spectral
  url: rules/netmaker-rules.yml
- group: design
  href: https://artifacts.apis.io/netmaker/json-ld/netmaker-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/netmaker-context.jsonld
- group: design
  href: https://artifacts.apis.io/netmaker/vocabulary/netmaker-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/netmaker-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/netmaker/data-model/netmaker-data-model.yml
  title: ''
  type: DataModel
  url: data-model/netmaker-data-model.yml
- group: operate
  href: https://artifacts.apis.io/netmaker/changelog/netmaker-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/netmaker-changelog.yml
- group: auth
  title: ''
  type: Compliance
  url: https://trust.netmaker.io/
- group: auth
  href: https://artifacts.apis.io/netmaker/authentication/netmaker-authentication.yml
  title: ''
  type: Authentication
  url: authentication/netmaker-authentication.yml
- group: design
  href: https://artifacts.apis.io/netmaker/conformance/netmaker-conformance.yml
  title: ''
  type: Conformance
  url: conformance/netmaker-conformance.yml
- group: agent
  href: https://artifacts.apis.io/netmaker/llms/netmaker-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/netmaker-llms.txt
- group: auth
  href: https://artifacts.apis.io/netmaker/well-known/netmaker-help-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/netmaker-help-security.txt
- group: auth
  href: https://artifacts.apis.io/netmaker/well-known/netmaker-docs-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/netmaker-docs-security.txt
- group: agent
  href: https://artifacts.apis.io/netmaker/well-known/netmaker-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/netmaker-well-known.yml
- group: other
  href: https://artifacts.apis.io/netmaker/hosts/netmaker-hosts.yml
  title: ''
  type: Hosts
  url: hosts/netmaker-hosts.yml
- group: other
  href: https://artifacts.apis.io/netmaker/vendors/netmaker-vendors.yml
  title: ''
  type: Vendors
  url: vendors/netmaker-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.netmaker.io/terms-and-conditions
- group: operate
  title: ''
  type: Support
  url: https://help.netmaker.io/en/
- group: auth
  title: ''
  type: Security
  url: https://www.netmaker.io/resource-category/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.netmaker.io/privacy-policy
- group: commercial
  title: ''
  type: Pricing
  url: https://www.netmaker.io/pricing
- group: operate
  title: ''
  type: ChangeLog
  url: https://github.com/gravitl/netmaker/releases
- group: company
  title: ''
  type: Blog
  url: https://blog.netmaker.io/
- group: start
  title: ''
  type: GettingStarted
  url: https://help.netmaker.io/en/articles/10006591-how-to-setup-internet-gw-exit-node-with-netmaker
- group: docs
  title: ''
  type: Documentation
  url: https://docs.netmaker.io/
- group: auth
  href: https://artifacts.apis.io/netmaker/security/netmaker-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/netmaker-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/netmaker/security/netmaker-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/netmaker-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.netmaker.io/
coverage:
  checked: '2026-12-16'
  detail: Documentation at https://docs.netmaker.io is a JavaScript‑rendered SPA, providing no machine‑readable OpenAPI or other contract.
  evidence:
  - status: 200
    url: https://docs.netmaker.io
  reason: js-rendered-docs
  state: unreadable
created: '2026-12-16'
description: Netmaker provides a zero‑trust networking platform that simplifies secure connectivity across cloud, on‑premise and edge environments. Using WireGuard‑based overlays, Netmaker enables teams to create, manage and monitor distributed networks with features like egress, ingress, relays, ACLs, DNS, metrics and failover. It targets enterprises, MSPs and developers seeking automated, scalable VPN‑like networking without complex manual configuration.
image: https://cdn.prod.website-files.com/64149f8bba6c1301c5e75001/67bf20d0f8eceddc0012d168_demoapp%20(1).webp
json_schemas:
- name: PostApiExtclientsNetworkNameHostNetworkIdRequest
  property_count: 1
  slug: netmaker-post-api-extclients-network-name-host-network-id-request
- name: PostApiExtclientsNetworkRequest
  property_count: 1
  slug: netmaker-post-api-extclients-network-request
- name: PostApiUsersAdmAuthenticateRequest
  property_count: 2
  slug: netmaker-post-api-users-adm-authenticate-request
- name: PostApiUsersAdmCreatesuperadminRequest
  property_count: 2
  slug: netmaker-post-api-users-adm-createsuperadmin-request
jsonld:
- class_count: 4
  name: Netmaker Context
  property_count: 3
  slug: netmaker-context
layout: provider
modified: '2026-12-16'
name: Netmaker
nav: Providers
network: true
overview: 'Netmaker is listed with 4 APIs on the [APIs.io](https://apis.io/) network, including client installation API, core API, How To Guides API, and 1 more. Tagged areas include Company, Networking, Zero Trust, VPN, and Wire Guard.


  The Netmaker catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Netmaker''s developer surface includes changelog, authentication, support, pricing, engineering blog, getting-started guide, documentation, and 20 more developer resources.'
plans:
- name: Netmaker Plans Pricing
  plan_count: 5
  slug: netmaker-plans-pricing
random_paper: 15
rules:
- authorship: generated
  effective_rule_count: 81
  extends:
  - spectral:oas
  name: Netmaker API Rules
  rule_count: 40
  severity_counts:
    error: 38
    hint: 0
    info: 1
    warn: 1
  slug: netmaker-rules
score:
  band: developing
  composite: 42.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.33
      facet: regulatory
      mean: 15.1
      score: 30.6
      weight: 0.15
    base: 40.41
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 42.73
  coverage:
    artifact_dirs: 20
    catalog_earned: 66.8
    catalog_earned_first_party: 12.0
    catalog_gap: 48.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 63.8
    contract_governance: 22.0
    contract_quality: 23.9
    developer_ergonomics: 39.5
    discoverability: 80.4
    operational_transparency: 23.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 42.7
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 4
      marker_coverage: 100.0
      total: 4
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 30.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Netmaker Authentication
  slug: netmaker-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Netmaker Domain Security
  slug: netmaker-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Netmaker Trust Center
  slug: netmaker-trust-center
  summary_line: SOC 2, ISO 27001
slug: netmaker
tags:
- Company
- Networking
- Zero Trust
- VPN
- Wire Guard
- Cloud
website: https://www.netmaker.io/
---
