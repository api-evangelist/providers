---
access_model:
  confidence: low
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: false
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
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
    well_known_catalog: false
  schema_version: '0.2'
  score: 14.5
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: Integration guide for API and SDK as documented on the developer portal.
  name: Parakey API
  slug: parakey-api
- baseURL: https://api.parakey.co
  baseurl_source: declared
  description: Parakey API as documented publicly. Contract generated from the documentation by API Evangelist (2026-12-18); not the provider's own document.
  name: Parakey API
  slug: parakey2-api
artifact_total: 9
common:
- group: commercial
  href: https://artifacts.apis.io/parakey2/plans/parakey2-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/parakey2-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/parakey2/rules/parakey2-rules.yml
  title: ''
  type: Spectral
  url: rules/parakey2-rules.yml
- group: design
  href: https://artifacts.apis.io/parakey2/json-ld/parakey2-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/parakey2-context.jsonld
- group: design
  href: https://artifacts.apis.io/parakey2/vocabulary/parakey2-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/parakey2-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/parakey2/data-model/parakey2-data-model.yml
  title: ''
  type: DataModel
  url: data-model/parakey2-data-model.yml
- group: design
  href: https://artifacts.apis.io/parakey2/conformance/parakey2-conformance.yml
  title: ''
  type: Conformance
  url: conformance/parakey2-conformance.yml
- group: agent
  href: https://artifacts.apis.io/parakey2/llms/parakey2-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/parakey2-llms.txt
- group: auth
  href: https://artifacts.apis.io/parakey2/well-known/parakey2-help-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/parakey2-help-security.txt
- group: agent
  href: https://artifacts.apis.io/parakey2/well-known/parakey2-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/parakey2-well-known.yml
- group: other
  href: https://artifacts.apis.io/parakey2/hosts/parakey2-hosts.yml
  title: ''
  type: Hosts
  url: hosts/parakey2-hosts.yml
- group: other
  href: https://artifacts.apis.io/parakey2/vendors/parakey2-vendors.yml
  title: ''
  type: Vendors
  url: vendors/parakey2-vendors.yml
- group: build
  href: https://artifacts.apis.io/parakey2/packages/parakey2-packages.yml
  title: ''
  type: SDKs
  url: packages/parakey2-packages.yml
- group: build
  href: https://artifacts.apis.io/parakey2/packages/parakey2-packages.yml
  title: ''
  type: Packages
  url: packages/parakey2-packages.yml
- group: operate
  title: ''
  type: Support
  url: https://help.parakey.co
- group: operate
  title: ''
  type: StatusPage
  url: https://status.parakey.co
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://en.parakey.co/policy/integritetspolicy
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.parakey.co
- group: company
  title: ''
  type: Blog
  url: https://en.parakey.co/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://en.parakey.co/pricing
- group: start
  title: ''
  type: GettingStarted
  url: https://help.parakey.co/en/articles/119-getting-started-with-parakey-web-portal
- group: docs
  title: ''
  type: Documentation
  url: https://api-doc.parakey.co/
- group: auth
  href: https://artifacts.apis.io/parakey2/security/parakey2-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/parakey2-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://en.parakey.co
coverage:
  checked: '2026-12-18'
  detail: Developer portal provides integration guide but no machine-readable API spec.
  evidence:
  - status: 200
    url: https://developer.parakey.co
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-18'
description: Parakey offers a cloud‑based and smartphone‑based access control system that lets businesses manage mobile keys for doors and other locked spaces. The solution includes smart hardware such as door‑handle locks, cylinders and the Parakey Slim device, which operate offline via encrypted Bluetooth. Administrators can create, distribute and revoke keys through a web portal or API, enabling remote and automated access management for single premises or large property portfolios.
image: https://cdn.prod.website-files.com/64367cd9c15bb65fde2edc0a/65449c328371403aa7d19833_parakey.co%20%233%401x.webp
json_schemas:
- name: DeletePartnerWebhooksWebhookidResponse
  property_count: 2
  slug: parakey2-delete-partner-webhooks-webhookid-response
- name: PostPartnerWebhooksRequest
  property_count: 6
  slug: parakey2-post-partner-webhooks-request
- name: PostPartnerWebhooksResponse
  property_count: 5
  slug: parakey2-post-partner-webhooks-response
jsonld:
- class_count: 3
  name: Parakey2 Context
  property_count: 8
  slug: parakey2-context
layout: provider
modified: '2026-12-18'
name: Parakey
nav: Providers
network: true
overview: 'Parakey is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Access, Mobile, Security, and IoT.


  The Parakey catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Parakey''s developer surface includes support, engineering blog, pricing, getting-started guide, documentation, and 18 more developer resources.'
plans:
- name: Parakey Plans Pricing
  plan_count: 5
  slug: parakey2-plans-pricing
random_paper: 39
rules:
- authorship: generated
  effective_rule_count: 80
  extends:
  - spectral:oas
  name: Parakey API Rules
  rule_count: 39
  severity_counts:
    error: 37
    hint: 0
    info: 1
    warn: 1
  slug: parakey2-rules
score:
  band: thin
  composite: 38.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.15
      facet: regulatory
      mean: 15.1
      score: 16.1
      weight: 0.15
    base: 37.88
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 38.03
  coverage:
    artifact_dirs: 18
    catalog_earned: 63.8
    catalog_earned_first_party: 12.0
    catalog_gap: 51.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 35.6
    contract_quality: 22.6
    developer_ergonomics: 44.2
    discoverability: 75.0
    operational_transparency: 23.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 38.0
  provenance:
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 16.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Parakey Domain Security
  slug: parakey2-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: parakey2
tags:
- Company
- Access
- Mobile
- Security
- IoT
website: https://en.parakey.co
---
