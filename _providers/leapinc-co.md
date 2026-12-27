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
    event_surface_described: false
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
    pagination_ratio: paginated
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
  score: 31.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 1
  human_in_the_loop: 0
  name: Leap Inc Agentic Access
  operation_count: 7
  slug: leapinc-co-agentic-access
  summary_line: 7 operations · 1 acting
api_count: 1
apis:
- baseURL: https://api.leapinc.co
  baseurl_source: declared
  description: The Leap Public API connects your brand to the data and operations of your Powered by Leap stores.
  name: Leap Public API
  slug: leap-public-api
artifact_total: 13
common:
- group: agent
  href: https://artifacts.apis.io/leapinc-co/agentic-access/leapinc-co-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/leapinc-co-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/leapinc-co/rules/leapinc-co-rules.yml
  title: ''
  type: Spectral
  url: rules/leapinc-co-rules.yml
- group: design
  href: https://artifacts.apis.io/leapinc-co/json-ld/leapinc-co-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/leapinc-co-context.jsonld
- group: design
  href: https://artifacts.apis.io/leapinc-co/vocabulary/leapinc-co-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/leapinc-co-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/leapinc-co/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/leapinc-co/data-model/leapinc-co-data-model.yml
  title: ''
  type: DataModel
  url: data-model/leapinc-co-data-model.yml
- group: design
  href: https://artifacts.apis.io/leapinc-co/errors/leapinc-co-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/leapinc-co-problem-types.yml
- group: design
  href: https://artifacts.apis.io/leapinc-co/conformance/leapinc-co-conformance.yml
  title: ''
  type: Conformance
  url: conformance/leapinc-co-conformance.yml
- group: auth
  href: https://artifacts.apis.io/leapinc-co/well-known/leapinc-co-help-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/leapinc-co-help-security.txt
- group: agent
  href: https://artifacts.apis.io/leapinc-co/well-known/leapinc-co-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/leapinc-co-well-known.yml
- group: other
  href: https://artifacts.apis.io/leapinc-co/hosts/leapinc-co-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/leapinc-co-hosts.yml
- group: other
  href: https://artifacts.apis.io/leapinc-co/vendors/leapinc-co-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/leapinc-co-vendors.yml
- group: auth
  title: ''
  type: TrustCenter
  url: https://trust.leapinc.com/
- group: operate
  title: ''
  type: Support
  url: https://help.leapinc.co/en/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.leapinc.co/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.leapinc.com/legal/privacy-policy
- group: company
  title: ''
  type: Blog
  url: https://www.leapinc.com/blog
- group: docs
  title: ''
  type: Documentation
  url: https://docs.leapinc.co/
- group: auth
  href: https://artifacts.apis.io/leapinc-co/authentication/leapinc-co-authentication.yml
  title: ''
  type: Authentication
  url: authentication/leapinc-co-authentication.yml
- group: auth
  href: https://artifacts.apis.io/leapinc-co/security/leapinc-co-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/leapinc-co-domain-security.yml
- group: company
  title: ''
  type: Website
  url: http://leapinc.co
created: '2026-12-20'
description: Leap Inc provides a scalable, turnkey platform for modern brands to manage omnichannel retail operations. Their solution enables brick‑and‑mortar and online stores to grow together, offering tools for inventory, order fulfillment, and customer experience across channels. The company positions itself as a retail platform that helps brands expand their physical footprint while integrating digital commerce, emphasizing flexibility and rapid deployment for retailers seeking unified experiences.
image: https://cdn.prod.website-files.com/6117cf5ab86b167431a3c726/613a6ff5a27960219e27471e_SOMETHING_NAVY_BLECKER%20new%20site.jpg
json_schemas:
- name: InventoryReceiving
  property_count: 13
  slug: leapinc-co-inventory-receiving
- name: Page[DailyBrandSummary]
  property_count: 2
  slug: leapinc-co-page-daily-brand-summary
- name: Page[DailyStoreSummary]
  property_count: 2
  slug: leapinc-co-page-daily-store-summary
- name: Page[InventoryReceivingLite]
  property_count: 2
  slug: leapinc-co-page-inventory-receiving-lite
- name: Page[Transaction]
  property_count: 2
  slug: leapinc-co-page-transaction
- name: Page[Visits]
  property_count: 2
  slug: leapinc-co-page-visits
jsonld:
- class_count: 18
  name: Leapinc Co Context
  property_count: 53
  slug: leapinc-co-context
layout: provider
modified: '2026-12-20'
name: Leap Inc
nav: Providers
network: true
overview: 'Leap Inc is listed with 1 API on the [APIs.io](https://apis.io/) network: Leap Public API. Tagged areas include Company, Retail, Platform, Omnichannel, and Inventory.


  The Leap Inc catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Leap Inc''s developer surface includes support, engineering blog, documentation, authentication, and 17 more developer resources.'
random_paper: 27
rules:
- authorship: generated
  effective_rule_count: 95
  extends:
  - spectral:oas
  name: Leap Inc API Rules
  rule_count: 54
  severity_counts:
    error: 47
    hint: 0
    info: 2
    warn: 5
  slug: leapinc-co-rules
score:
  band: developing
  composite: 39.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.68
      facet: regulatory
      mean: 15.1
      score: 26.3
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 38.71
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 39.68
  coverage:
    artifact_dirs: 19
    catalog_earned: 62.8
    catalog_earned_first_party: 0.0
    catalog_gap: 52.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 14.9
    contract_governance: 22.0
    contract_quality: 65.5
    developer_ergonomics: 29.7
    discoverability: 76.8
    operational_transparency: 23.8
  provenance:
    agentic_access: derived
    conformance: derived
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 26.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Leap Inc Authentication
  slug: leapinc-co-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Leap Inc Domain Security
  slug: leapinc-co-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 1
skills:
- name: leapinc-co-upload-inventory-receiving
  slug: leapinc-co-upload-inventory-receiving
  url: https://artifacts.apis.io/leapinc-co/skills/leapinc-co-upload-inventory-receiving.md
slug: leapinc-co
tags:
- Company
- Retail
- Platform
- Omnichannel
- Inventory
website: http://leapinc.co
---
