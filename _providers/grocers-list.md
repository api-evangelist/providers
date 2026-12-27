---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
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
  score: 30.2
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://lets.gro.co
  baseurl_source: declared
  description: GRO API as documented publicly. Contract generated from the documentation by API Evangelist (2026-11-30); not the provider's own document.
  name: GRO API
  slug: grocers-list-api
artifact_total: 7
common:
- group: design
  href: https://artifacts.apis.io/grocers-list/rules/grocers-list-rules.yml
  title: ''
  type: Spectral
  url: rules/grocers-list-rules.yml
- group: design
  href: https://artifacts.apis.io/grocers-list/json-ld/grocers-list-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/grocers-list-context.jsonld
- group: design
  href: https://artifacts.apis.io/grocers-list/vocabulary/grocers-list-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/grocers-list-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/grocers-list/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/grocers-list/data-model/grocers-list-data-model.yml
  title: ''
  type: DataModel
  url: data-model/grocers-list-data-model.yml
- group: design
  href: https://artifacts.apis.io/grocers-list/conformance/grocers-list-conformance.yml
  title: ''
  type: Conformance
  url: conformance/grocers-list-conformance.yml
- group: auth
  href: https://artifacts.apis.io/grocers-list/well-known/grocers-list-help-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/grocers-list-help-security.txt
- group: agent
  href: https://artifacts.apis.io/grocers-list/well-known/grocers-list-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/grocers-list-well-known.yml
- group: other
  href: https://artifacts.apis.io/grocers-list/hosts/grocers-list-hosts.yml
  title: ''
  type: Hosts
  url: hosts/grocers-list-hosts.yml
- group: other
  href: https://artifacts.apis.io/grocers-list/vendors/grocers-list-vendors.yml
  title: ''
  type: Vendors
  url: vendors/grocers-list-vendors.yml
- group: start
  title: ''
  type: GettingStarted
  url: https://help.gro.co/en/collections/18931054-getting-started
- group: docs
  title: ''
  type: APIReference
  url: https://developers.gro.co/
- group: auth
  href: https://artifacts.apis.io/grocers-list/security/grocers-list-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/grocers-list-domain-security.yml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://gro.co
- group: docs
  title: ''
  type: Documentation
  url: https://help.gro.co/en/
- group: company
  title: ''
  type: Blog
  url: https://gro.co/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://gro.co/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.grocerslist.com/creator-tos
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.grocerslist.com/privacy
- group: operate
  title: ''
  type: Status
  url: https://status.grocerslist.com
coverage:
  checked: '2026-11-30'
  detail: Documentation pages exist but no machine‑readable OpenAPI, AsyncAPI, GraphQL or other contract was found.
  evidence:
  - status: 200
    url: https://help.gro.co/en/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-29'
description: GRO provides a platform that automates Instagram DM and email marketing, offering tools for comment automation, email capture, broadcast DMs, Amazon deep links, paid memberships, and integrations with popular email services. It helps creators grow traffic, engage audiences, and monetize through ads, sponsorships, and subscription models. The service includes a help center, tutorials, and a blog for strategy and growth.
json_schemas:
- name: PostApiV1PublicContactsRequest
  property_count: 2
  slug: grocers-list-post-api-v1-public-contacts-request
- name: PostContactsEmailTagsRequest
  property_count: 1
  slug: grocers-list-post-contacts-email-tags-request
- name: PostContactsRequest
  property_count: 2
  slug: grocers-list-post-contacts-request
jsonld:
- class_count: 3
  name: Grocers List Context
  property_count: 2
  slug: grocers-list-context
layout: provider
modified: '2026-11-29'
name: GRO
nav: Providers
network: true
overview: 'GRO is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Marketing, Automation, Instagram, and Email.


  The GRO catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  GRO''s developer surface includes getting-started guide, API reference, documentation, engineering blog, pricing, status page, and 14 more developer resources.'
random_paper: 6
rules:
- authorship: generated
  effective_rule_count: 85
  extends:
  - spectral:oas
  name: GRO API Rules
  rule_count: 44
  severity_counts:
    error: 42
    hint: 0
    info: 1
    warn: 1
  slug: grocers-list-rules
score:
  band: thin
  composite: 33.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.54
      facet: regulatory
      mean: 15.1
      score: 25.4
      weight: 0.15
    base: 31.71
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 33.25
  coverage:
    artifact_dirs: 19
    catalog_earned: 54.8
    catalog_earned_first_party: 0.0
    catalog_gap: 60.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 25.5
    contract_governance: 22.0
    contract_quality: 25.0
    developer_ergonomics: 45.8
    discoverability: 73.2
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 33.3
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: derived
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 25.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/grocers-list/grocers-list-2026-12-08T213348.png
security:
- kind: domain-security
  name: GRO Domain Security
  slug: grocers-list-domain-security
  summary_line: TLSv1.3 · DMARC
slug: grocers-list
tags:
- Company
- Marketing
- Automation
- Instagram
- Email
website: https://gro.co
---
