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
    auth_clarity: bearer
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
    mcp_registry_listing: hosted
    mcp_server: documented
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
  score: 21.3
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: API reference for ShadowPhone phone‑farm and Instagram automation platform.
  name: ShadowPhone API
  slug: shadowphone-api
- description: 'ShadowPhone API as documented publicly: 9 operations. Contract generated from the documentation by API Evangelist (2026-11-24); not the provider''s own document.'
  name: ShadowPhone API
  slug: shadowphone-io-api
artifact_total: 10
common:
- group: commercial
  href: https://artifacts.apis.io/shadowphone-io/plans/shadowphone-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/shadowphone-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/shadowphone-io/rules/shadowphone-io-rules.yml
  title: ''
  type: Spectral
  url: rules/shadowphone-io-rules.yml
- group: design
  href: https://artifacts.apis.io/shadowphone-io/json-ld/shadowphone-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/shadowphone-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/shadowphone-io/vocabulary/shadowphone-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/shadowphone-io-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/shadowphone-io/data-model/shadowphone-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/shadowphone-io-data-model.yml
- group: design
  href: https://artifacts.apis.io/shadowphone-io/conformance/shadowphone-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/shadowphone-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/shadowphone-io/llms/shadowphone-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/shadowphone-io-llms.txt
- group: agent
  href: https://artifacts.apis.io/shadowphone-io/mcp/shadowphone-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/shadowphone-io-mcp.yml
- group: auth
  href: https://artifacts.apis.io/shadowphone-io/well-known/shadowphone-io-shadowphone-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/shadowphone-io-shadowphone-security.txt
- group: auth
  href: https://artifacts.apis.io/shadowphone-io/well-known/shadowphone-io-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/shadowphone-io-security.txt
- group: agent
  href: https://artifacts.apis.io/shadowphone-io/well-known/shadowphone-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/shadowphone-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/shadowphone-io/hosts/shadowphone-io-hosts.yml
  title: ''
  type: Hosts
  url: hosts/shadowphone-io-hosts.yml
- group: other
  href: https://artifacts.apis.io/shadowphone-io/vendors/shadowphone-io-vendors.yml
  title: ''
  type: Vendors
  url: vendors/shadowphone-io-vendors.yml
- group: auth
  title: ''
  type: TrustCenter
  url: https://www.shadowphone.io/trust
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.shadowphone.io/terms
- group: operate
  title: ''
  type: Support
  url: https://www.shadowphone.io/support
- group: operate
  title: ''
  type: StatusPage
  url: https://www.shadowphone.io/status
- group: start
  title: ''
  type: SignUp
  url: https://www.shadowphone.io/signup
- group: auth
  title: ''
  type: Security
  url: https://www.shadowphone.io/security
- group: operate
  title: ''
  type: Roadmap
  url: https://www.shadowphone.io/roadmap
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.shadowphone.io/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://www.shadowphone.io/pricing
- group: company
  title: ''
  type: Newsroom
  url: https://www.shadowphone.io/press
- group: operate
  title: ''
  type: ChangeLog
  url: https://www.shadowphone.io/changelog
- group: company
  title: ''
  type: Blog
  url: https://www.shadowphone.io/blog
- group: start
  title: ''
  type: GettingStarted
  url: https://www.shadowphone.io/docs
- group: auth
  href: https://artifacts.apis.io/shadowphone-io/security/shadowphone-io-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/shadowphone-io-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/shadowphone-io/security/shadowphone-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/shadowphone-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://shadowphone.io/
coverage:
  checked: '2026-11-24'
  detail: API documentation is HTML rendered without a machine‑readable OpenAPI/AsyncAPI/GraphQL spec.
  evidence:
  - status: 200
    url: https://www.shadowphone.io/docs/api
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-24'
description: ShadowPhone provides phone‑farm software and Instagram automation tools for real Pixel phones running GrapheneOS. Their platform enables automated posting, engagement, direct messages, stories, and content creation, offering a free 7‑day trial. It targets users who need scalable mobile device management and social media automation on secure, privacy‑focused devices.
image: https://www.shadowphone.io/og-image.png
json_schemas:
- name: PostApiContentApiJobsRequest
  property_count: 3
  slug: shadowphone-io-post-api-content-api-jobs-request
- name: PostApiContentApiUploadsRequest
  property_count: 2
  slug: shadowphone-io-post-api-content-api-uploads-request
jsonld:
- class_count: 2
  name: Shadowphone Io Context
  property_count: 5
  slug: shadowphone-io-context
layout: provider
mcp_servers:
- description: Remote MCP server at www.shadowphone.io.
  name: ShadowPhone MCP Server
  slug: shadowphone-io-mcp-yml
modified: '2026-11-24'
name: ShadowPhone
nav: Providers
network: true
overview: 'ShadowPhone is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Phone Farm, Instagram Automation, GrapheneOS, Mobile Automation, and Software-as-a-Service.


  The ShadowPhone catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  ShadowPhone''s developer surface includes support, signup flow, pricing, changelog, engineering blog, getting-started guide, and 23 more developer resources.'
plans:
- name: ShadowPhone Plans Pricing
  plan_count: 3
  slug: shadowphone-io-plans-pricing
random_paper: 5
rules:
- authorship: generated
  effective_rule_count: 79
  extends:
  - spectral:oas
  name: ShadowPhone API Rules
  rule_count: 38
  severity_counts:
    error: 36
    hint: 0
    info: 1
    warn: 1
  slug: shadowphone-io-rules
score:
  band: developing
  composite: 41.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.07
      facet: regulatory
      mean: 15.1
      score: 28.9
      weight: 0.15
    base: 38.99
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 41.06
  coverage:
    artifact_dirs: 19
    catalog_earned: 63.8
    catalog_earned_first_party: 12.0
    catalog_gap: 51.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 68.1
    contract_governance: 22.0
    contract_quality: 22.4
    developer_ergonomics: 18.6
    discoverability: 78.3
    operational_transparency: 42.9
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 41.1
  provenance:
    conformance: derived
    contracts:
      callable: 0.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 28.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: ShadowPhone Domain Security
  slug: shadowphone-io-domain-security
  summary_line: TLSv1.3 · HSTS
- kind: vulnerability-disclosure
  name: ShadowPhone Vulnerability Disclosure
  slug: shadowphone-io-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: shadowphone-io
tags:
- Phone Farm
- Instagram Automation
- GrapheneOS
- Mobile Automation
- Software-as-a-Service
website: https://shadowphone.io/
---
