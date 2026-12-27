---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Paid (free trial) · Self-serve signup
  onboarding: self-serve
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - security
  trial: true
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
    operation_distinctiveness: false
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 33.1
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: LinkedIn outreach for AI agents via SalesTouch platform
  name: SalesTouch API
  slug: salestouch-api
- description: 'SalesTouch API as documented publicly: 3 operations. Contract generated from the documentation by API Evangelist (2026-11-23); not the provider''s own document.'
  name: SalesTouch API
  slug: salestouch-io-api
artifact_total: 12
common:
- group: commercial
  href: https://artifacts.apis.io/salestouch-io/plans/salestouch-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/salestouch-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/salestouch-io/rules/salestouch-io-rules.yml
  title: ''
  type: Spectral
  url: rules/salestouch-io-rules.yml
- group: design
  href: https://artifacts.apis.io/salestouch-io/json-ld/salestouch-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/salestouch-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/salestouch-io/vocabulary/salestouch-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/salestouch-io-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/salestouch-io/data-model/salestouch-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/salestouch-io-data-model.yml
- group: auth
  href: https://artifacts.apis.io/salestouch-io/authentication/salestouch-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/salestouch-io-authentication.yml
- group: design
  href: https://artifacts.apis.io/salestouch-io/conformance/salestouch-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/salestouch-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/salestouch-io/well-known/salestouch-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/salestouch-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/salestouch-io/hosts/salestouch-io-hosts.yml
  title: ''
  type: Hosts
  url: hosts/salestouch-io-hosts.yml
- group: other
  href: https://artifacts.apis.io/salestouch-io/vendors/salestouch-io-vendors.yml
  title: ''
  type: Vendors
  url: vendors/salestouch-io-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.salestouch.io/terms
- group: operate
  title: ''
  type: Support
  url: https://www.salestouch.io/support
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.salestouch.io/privacy
- group: operate
  title: ''
  type: ChangeLog
  url: https://www.salestouch.io/release-notes
- group: auth
  href: https://artifacts.apis.io/salestouch-io/security/salestouch-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/salestouch-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://salestouch.io/
- group: docs
  title: ''
  type: Documentation
  url: https://www.salestouch.io/how-it-works
- group: start
  title: ''
  type: GettingStarted
  url: https://www.salestouch.io/how-to-connect-linkedin-to-claude
- group: commercial
  title: ''
  type: Pricing
  url: https://www.salestouch.io/pricing
- group: start
  title: ''
  type: SignUp
  url: https://www.salestouch.io/signup?redirectTo=%2Fconnect-linkedin
coverage:
  checked: '2026-11-23'
  detail: No OpenAPI or other machine-readable contract found on the provider's site.
  evidence:
  - status: 404
    url: https://www.salestouch.io/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-23'
description: SalesTouch provides a LinkedIn MCP (Machine-Callable-Profile) enabling AI agents like Claude, Codex, and ChatGPT to search, read, message, follow up, and publish on LinkedIn through a controlled endpoint. The platform offers tools for AI-driven outreach, messaging automation, and content publishing, positioning itself as a bridge between professional networking and generative AI workflows.
image: https://www.salestouch.io/images/social/home-hero.png
json_schemas:
- name: GetApiLinkedinAttachmentDeliveriesIdResponse
  property_count: 3
  slug: salestouch-io-get-api-linkedin-attachment-deliveries-id-response
- name: PostApiLinkedinAttachmentsIdRequest
  property_count: 2
  slug: salestouch-io-post-api-linkedin-attachments-id-request
- name: PostApiLinkedinAttachmentsIdResponse
  property_count: 2
  slug: salestouch-io-post-api-linkedin-attachments-id-response
- name: PostApiLinkedinAttachmentsRequest
  property_count: 4
  slug: salestouch-io-post-api-linkedin-attachments-request
- name: PostApiLinkedinAttachmentsResponse
  property_count: 1
  slug: salestouch-io-post-api-linkedin-attachments-response
jsonld:
- class_count: 5
  name: Salestouch Io Context
  property_count: 11
  slug: salestouch-io-context
layout: provider
modified: '2026-11-23'
name: SalesTouch
nav: Providers
network: true
overview: 'SalesTouch is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, LinkedIn, MCP, and Automation.


  The SalesTouch catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  SalesTouch''s developer surface includes authentication, support, changelog, documentation, getting-started guide, pricing, signup flow, and 13 more developer resources.'
plans:
- name: SalesTouch Plans Pricing
  plan_count: 1
  slug: salestouch-io-plans-pricing
random_paper: 24
rules:
- authorship: generated
  effective_rule_count: 77
  extends:
  - spectral:oas
  name: SalesTouch API Rules
  rule_count: 36
  severity_counts:
    error: 34
    hint: 0
    info: 1
    warn: 1
  slug: salestouch-io-rules
score:
  band: thin
  composite: 35.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.59
      facet: regulatory
      mean: 15.1
      score: 19.0
      weight: 0.15
    base: 34.81
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 35.4
  coverage:
    artifact_dirs: 16
    catalog_earned: 65.8
    catalog_earned_first_party: 8.0
    catalog_gap: 49.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 53.2
    contract_governance: 22.0
    contract_quality: 26.1
    developer_ergonomics: 37.2
    discoverability: 57.1
    operational_transparency: 14.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 35.4
  provenance:
    conformance: derived
    contracts:
      callable: 0.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 19.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: SalesTouch Authentication
  slug: salestouch-io-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: SalesTouch Domain Security
  slug: salestouch-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: salestouch-io
tags:
- Company
- Artificial Intelligence
- LinkedIn
- MCP
- Automation
website: https://salestouch.io/
---
