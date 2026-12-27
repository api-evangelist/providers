---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: documented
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
    well_known_catalog: false
  schema_version: '0.2'
  score: 34.7
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: Public API for Grazzy digital tipping platform
  name: Grazzy API
  slug: grazzy-api-2
- description: Grazzy API as documented publicly. Contract generated from the documentation by API Evangelist (2026-12-03); not the provider's own document.
  name: Grazzy API
  slug: grazzy-api
artifact_total: 13
common:
- group: agent
  href: https://artifacts.apis.io/grazzy/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: operate
  href: https://artifacts.apis.io/grazzy/rate-limits/grazzy-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/grazzy-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/grazzy/rules/grazzy-rules.yml
  title: ''
  type: Spectral
  url: rules/grazzy-rules.yml
- group: design
  href: https://artifacts.apis.io/grazzy/json-ld/grazzy-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/grazzy-context.jsonld
- group: design
  href: https://artifacts.apis.io/grazzy/vocabulary/grazzy-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/grazzy-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/grazzy/data-model/grazzy-data-model.yml
  title: ''
  type: DataModel
  url: data-model/grazzy-data-model.yml
- group: design
  href: https://artifacts.apis.io/grazzy/conventions/grazzy-conventions.yml
  title: ''
  type: Conventions
  url: conventions/grazzy-conventions.yml
- group: auth
  href: https://artifacts.apis.io/grazzy/authentication/grazzy-authentication.yml
  title: ''
  type: Authentication
  url: authentication/grazzy-authentication.yml
- group: design
  href: https://artifacts.apis.io/grazzy/conformance/grazzy-conformance.yml
  title: ''
  type: Conformance
  url: conformance/grazzy-conformance.yml
- group: agent
  href: https://artifacts.apis.io/grazzy/well-known/grazzy-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/grazzy-well-known.yml
- group: other
  href: https://artifacts.apis.io/grazzy/hosts/grazzy-hosts.yml
  title: ''
  type: Hosts
  url: hosts/grazzy-hosts.yml
- group: other
  href: https://artifacts.apis.io/grazzy/vendors/grazzy-vendors.yml
  title: ''
  type: Vendors
  url: vendors/grazzy-vendors.yml
- group: start
  title: ''
  type: Login
  url: https://app.grazzy.com/signin
- group: start
  title: ''
  type: GettingStarted
  url: https://developer.zendesk.com/documentation/conversations/getting-started/key-concepts
- group: docs
  title: ''
  type: Documentation
  url: https://developers.grazzy.com/
- group: auth
  href: https://artifacts.apis.io/grazzy/security/grazzy-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/grazzy-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.grazzy.com/
- group: operate
  title: ''
  type: Support
  url: https://grazzyhelp.zendesk.com/hc/en-us
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.grazzy.com/policies/privacy.html
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.grazzy.com/policies/terms_and_conditions/enterprise.html
coverage:
  checked: '2026-12-03'
  detail: No public OpenAPI or other machine‑readable contract was found on Grazly's developer portal.
  evidence:
  - status: 404
    url: https://api.grazzy.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-02'
description: Grazzy provides digital tipping and feedback solutions for hotels, bars, restaurants, salons, and other service businesses. Their platform enables cashless tip collection via QR codes or kiosks, instant payouts to employee debit cards, ACH transfers, or payroll, and includes tax reporting, compliance, and analytics. Grazzy aims to improve employee retention and reduce recruitment costs by offering faster earnings and flexible distribution options, while supporting enterprise-level security and PCI compliance.
json_schemas:
- name: GetApiV2ChatRolesResponse
  property_count: 6
  slug: grazzy-get-api-v2-chat-roles-response
- name: GetV2TagsResponse
  property_count: 2
  slug: grazzy-get-v2-tags-response
- name: PostApiV2ChatChatsRequest
  property_count: 5
  slug: grazzy-post-api-v2-chat-chats-request
- name: PostApiV2ChatChatsResponse
  property_count: 12
  slug: grazzy-post-api-v2-chat-chats-response
- name: PostApiV2ChatRolesResponse
  property_count: 6
  slug: grazzy-post-api-v2-chat-roles-response
- name: PutApiV2ChatGoalsGoalidResponse
  property_count: 7
  slug: grazzy-put-api-v2-chat-goals-goalid-response
jsonld:
- class_count: 28
  name: Grazzy Context
  property_count: 44
  slug: grazzy-context
layout: provider
modified: '2026-12-02'
name: Grazzy
nav: Providers
network: true
overview: 'Grazzy is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Fintech, Digital Payments, Employee Benefits, and Hospitality.


  The Grazzy catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Grazzy''s developer surface includes authentication, getting-started guide, documentation, support, and 16 more developer resources.'
random_paper: 39
rate_limits:
- limit_count: 15
  name: Grazzy Rate Limits
  slug: grazzy-rate-limits
rules:
- authorship: generated
  effective_rule_count: 84
  extends:
  - spectral:oas
  name: Grazzy API Rules
  rule_count: 43
  severity_counts:
    error: 39
    hint: 0
    info: 3
    warn: 1
  slug: grazzy-rules
score:
  band: thin
  composite: 31.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.05
      facet: regulatory
      mean: 19.5
      score: 19.2
      weight: 0.15
    base: 31.32
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 31.28
  coverage:
    artifact_dirs: 21
    catalog_earned: 67.8
    catalog_earned_first_party: 12.0
    catalog_gap: 47.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 22.0
    contract_quality: 28.9
    developer_ergonomics: 34.2
    discoverability: 53.6
    operational_transparency: 28.6
  previous_composite: 31.3
  provenance:
    conformance: derived
    contracts:
      callable: 0.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: derived
    skills: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 19.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/grazzy/grazzy-2026-12-08T213156.png
security:
- kind: authentication
  name: Grazzy Authentication
  slug: grazzy-authentication
  summary_line: 5 schemes
- kind: domain-security
  name: Grazzy Domain Security
  slug: grazzy-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: grazzy
tags:
- Company
- Fintech
- Digital Payments
- Employee Benefits
- Hospitality
website: https://www.grazzy.com/
---
