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
  band: agent-ready
  band_gated_from: agent-native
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
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: false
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
  score: 42.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 89
  human_in_the_loop: 0
  name: Koddi Agentic Access
  operation_count: 132
  slug: koddi-agentic-access
  summary_line: 132 operations · 89 acting
api_count: 2
apis:
- baseURL: https://koddi.io/console
  baseurl_source: declared
  description: The Ad Groups API from Koddi, for ad groups.
  name: Koddi Ad Groups API
  slug: koddi-ad-groups-api
- baseURL: https://koddi.io/console
  baseurl_source: declared
  description: The Auction Engine API from Koddi, for auction engine.
  name: Koddi Auction Engine API
  slug: koddi-auction-engine-api
- baseURL: https://koddi.io/console
  baseurl_source: declared
  description: The Creative Associations API from Koddi, for creative associations.
  name: Koddi Creative Associations API
  slug: koddi-creative-associations-api
- baseURL: https://koddi.io/console
  baseurl_source: declared
  description: The Creatives API from Koddi, for creatives.
  name: Koddi Creatives API
  slug: koddi-creatives-api
- baseURL: https://koddi.io/console
  baseurl_source: declared
  description: The Event Collection API from Koddi, for event collection.
  name: Koddi Event Collection API
  slug: koddi-event-collection-api
- baseURL: https://koddi.io/console
  baseurl_source: declared
  description: The Events API from Koddi, for events.
  name: Koddi Events API
  slug: koddi-events-api
- baseURL: https://koddi.io/console
  baseurl_source: declared
  description: The Funds API from Koddi, for funds.
  name: Koddi Funds API
  slug: koddi-funds-api
- baseURL: https://koddi.io/console
  baseurl_source: declared
  description: The Member Groups API from Koddi, for member groups.
  name: Koddi Member Groups API
  slug: koddi-member-groups-api
- baseURL: https://koddi.io/console
  baseurl_source: declared
  description: The Report API from Koddi, for report.
  name: Koddi Report API
  slug: koddi-report-api
- baseURL: https://koddi.io/console
  baseurl_source: declared
  description: The Session API from Koddi, for session.
  name: Koddi Session API
  slug: koddi-session-api
- baseURL: https://koddi.io/console
  baseurl_source: declared
  description: The Targetings API from Koddi, for targetings.
  name: Koddi Targetings API
  slug: koddi-targetings-api
artifact_total: 20
common:
- group: agent
  href: https://artifacts.apis.io/koddi/agentic-access/koddi-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/koddi-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/koddi/rules/koddi-rules.yml
  title: ''
  type: Spectral
  url: rules/koddi-rules.yml
- group: design
  href: https://artifacts.apis.io/koddi/json-ld/koddi-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/koddi-context.jsonld
- group: design
  href: https://artifacts.apis.io/koddi/vocabulary/koddi-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/koddi-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/koddi/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/koddi/data-model/koddi-data-model.yml
  title: ''
  type: DataModel
  url: data-model/koddi-data-model.yml
- group: auth
  href: https://artifacts.apis.io/koddi/authentication/koddi-authentication.yml
  title: ''
  type: Authentication
  url: authentication/koddi-authentication.yml
- group: design
  href: https://artifacts.apis.io/koddi/errors/koddi-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/koddi-problem-types.yml
- group: design
  href: https://artifacts.apis.io/koddi/conformance/koddi-conformance.yml
  title: ''
  type: Conformance
  url: conformance/koddi-conformance.yml
- group: agent
  href: https://artifacts.apis.io/koddi/llms/koddi-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/koddi-llms.txt
- group: agent
  href: https://artifacts.apis.io/koddi/well-known/koddi-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/koddi-well-known.yml
- group: other
  href: https://artifacts.apis.io/koddi/hosts/koddi-hosts.yml
  title: ''
  type: Hosts
  url: hosts/koddi-hosts.yml
- group: other
  href: https://artifacts.apis.io/koddi/vendors/koddi-vendors.yml
  title: ''
  type: Vendors
  url: vendors/koddi-vendors.yml
- group: operate
  title: ''
  type: StatusPage
  url: http://status.koddi.com/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://koddi.com/privacy-policy/
- group: company
  title: ''
  type: Newsroom
  url: https://koddi.com/news/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developers.koddi.com/recipes
- group: company
  title: ''
  type: Blog
  url: https://koddi.com/blog/
- group: docs
  title: ''
  type: APIReference
  url: https://developers.koddi.com/reference
- group: start
  title: ''
  type: GettingStarted
  url: https://developers.koddi.com/docs/getting-started-with-koddi-ads/llms.txt
- group: docs
  title: ''
  type: Documentation
  url: https://developers.koddi.com/
- group: auth
  href: https://artifacts.apis.io/koddi/security/koddi-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/koddi-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://koddi.com/
created: '2026-12-05'
description: Koddi is a global technology company specializing in commerce media solutions. It offers a suite of software and services that empower commerce monetization across retail, travel, home services, financial services, automotive, and quick‑service restaurants. Koddi provides platforms for ad creation, targeting, management, and execution, leveraging AI and first‑party data to optimize advertising throughout the purchase journey. The company serves leading retailers, marketplaces, and hotels, delivering tools, support, and flexibility to scale commerce media programs.
image: https://koddi.com/wp-content/uploads/2025/02/home-featured.jpg?wsr
json_schemas:
- name: CreativeListItem
  property_count: 27
  slug: koddi-creative-list-item
- name: Creative
  property_count: 29
  slug: koddi-creative
jsonld:
- class_count: 4
  name: Koddi Context
  property_count: 35
  slug: koddi-context
layout: provider
modified: '2026-12-05'
name: Koddi
nav: Providers
network: true
overview: 'Koddi publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 11 APIs, including Ad Groups API, Auction Engine API, Creative Associations API, and 8 more. Tagged areas include Commerce Media, Advertising, Artificial Intelligence, Retail, and Marketing.


  The Koddi catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Koddi''s developer surface includes authentication, engineering blog, API reference, getting-started guide, documentation, and 18 more developer resources.'
random_paper: 3
rules:
- authorship: generated
  effective_rule_count: 87
  extends:
  - spectral:oas
  name: Koddi API Rules
  rule_count: 46
  severity_counts:
    error: 34
    hint: 0
    info: 3
    warn: 9
  slug: koddi-rules
score:
  band: developing
  composite: 43.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.16
      facet: regulatory
      mean: 15.1
      score: 14.0
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 44.46
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 43.59
  coverage:
    artifact_dirs: 23
    catalog_earned: 59.8
    catalog_earned_first_party: 0.0
    catalog_gap: 55.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 35.6
    contract_quality: 74.2
    developer_ergonomics: 52.9
    discoverability: 75.0
    operational_transparency: 14.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 43.6
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 11
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    - jurisdiction: US
      standard: ccpa
    jurisdictions_satisfied: 2
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 14.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Koddi Authentication
  slug: koddi-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Koddi Domain Security
  slug: koddi-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
skill_count: 2
skills:
- name: koddi-associate-creative-with-ad-group
  slug: koddi-associate-creative-with-ad-group
  url: https://artifacts.apis.io/koddi/skills/koddi-associate-creative-with-ad-group.md
- name: koddi-create-and-approve-creative
  slug: koddi-create-and-approve-creative
  url: https://artifacts.apis.io/koddi/skills/koddi-create-and-approve-creative.md
slug: koddi
tags:
- Commerce Media
- Advertising
- Artificial Intelligence
- Retail
- Marketing
website: https://koddi.com/
---
