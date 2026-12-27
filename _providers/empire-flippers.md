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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 32.4
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: API for Empire Flippers marketplace, providing access to listings, financials, and transaction data.
  name: Empire Flippers API
  slug: empire-flippers-api-2
- baseURL: https://api.empireflippers.com
  baseurl_source: declared
  description: 'Empire Flippers API as documented publicly: 4 operations. Contract generated from the documentation by API Evangelist (2026-11-09); not the provider''s own document.'
  name: Empire Flippers API
  slug: empire-flippers-api
artifact_total: 6
common:
- group: other
  href: https://artifacts.apis.io/empire-flippers/capabilities/empire-flippers-capability-edges.yml
  title: Empire Flippers Business Capability Map
  type: CapabilityMap
  url: capabilities/empire-flippers-capability-edges.yml
- group: design
  href: https://artifacts.apis.io/empire-flippers/rules/empire-flippers-rules.yml
  title: ''
  type: Spectral
  url: rules/empire-flippers-rules.yml
- group: design
  href: https://artifacts.apis.io/empire-flippers/json-ld/empire-flippers-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/empire-flippers-context.jsonld
- group: design
  href: https://artifacts.apis.io/empire-flippers/vocabulary/empire-flippers-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/empire-flippers-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/empire-flippers/data-model/empire-flippers-data-model.yml
  title: ''
  type: DataModel
  url: data-model/empire-flippers-data-model.yml
- group: operate
  href: https://artifacts.apis.io/empire-flippers/changelog/empire-flippers-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/empire-flippers-changelog.yml
- group: design
  href: https://artifacts.apis.io/empire-flippers/conformance/empire-flippers-conformance.yml
  title: ''
  type: Conformance
  url: conformance/empire-flippers-conformance.yml
- group: agent
  href: https://artifacts.apis.io/empire-flippers/well-known/empire-flippers-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/empire-flippers-well-known.yml
- group: other
  href: https://artifacts.apis.io/empire-flippers/hosts/empire-flippers-hosts.yml
  title: ''
  type: Hosts
  url: hosts/empire-flippers-hosts.yml
- group: other
  href: https://artifacts.apis.io/empire-flippers/vendors/empire-flippers-vendors.yml
  title: ''
  type: Vendors
  url: vendors/empire-flippers-vendors.yml
- group: operate
  title: ''
  type: Support
  url: https://support.empireflippers.com/hc/en-us
- group: auth
  title: ''
  type: Security
  url: https://empireflippers.com/security/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://empireflippers.com/privacy-policy/
- group: company
  title: ''
  type: Newsroom
  url: https://empireflippers.com/press/
- group: start
  title: ''
  type: Login
  url: https://app.empireflippers.com/login
- group: start
  title: ''
  type: DeveloperPortal
  url: https://empireflippers.com/developers/
- group: operate
  title: ''
  type: ChangeLog
  url: https://empireflippers.com/changelog/
- group: company
  title: ''
  type: Blog
  url: https://empireflippers.com/blog/
- group: auth
  href: https://artifacts.apis.io/empire-flippers/security/empire-flippers-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/empire-flippers-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://empireflippers.com
coverage:
  checked: '2026-11-10'
  detail: Developer portal page is rendered with JavaScript and provides no machine‑readable OpenAPI or other contract.
  evidence:
  - status: 200
    url: https://empireflippers.com/developers/
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-09'
description: Empire Flippers is a marketplace that helps entrepreneurs buy and sell online businesses and websites. The platform thoroughly vets listings, providing detailed financials, traffic data, and growth potential, enabling buyers to make informed decisions while offering sellers a trusted channel to reach qualified buyers. Founded in 2011, Empire Flippers has facilitated hundreds of transactions across various industries, emphasizing transparency, support, and a curated selection of high-quality online assets.
image: https://d1u4v6449fgzem.cloudfront.net/wp-content/uploads/2020/04/28201237/empire-flippers-marketplace.png
json_schemas:
- name: GetApiV1PartnerToolkitValuationToolValuationResponse
  property_count: 18
  slug: empire-flippers-get-api-v1-partner-toolkit-valuation-tool-valuation-response
jsonld:
- class_count: 1
  name: Empire Flippers Context
  property_count: 18
  slug: empire-flippers-context
layout: provider
modified: '2026-11-09'
name: Empire Flippers
nav: Providers
network: true
overview: 'Empire Flippers is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Marketplace, Mergers and Acquisitions, Online Business, and Software-as-a-Service.


  The Empire Flippers catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Empire Flippers'' developer surface includes changelog, support, engineering blog, and 17 more developer resources.'
random_paper: 36
rules:
- authorship: generated
  effective_rule_count: 78
  extends:
  - spectral:oas
  name: Empire Flippers API Rules
  rule_count: 37
  severity_counts:
    error: 34
    hint: 0
    info: 1
    warn: 2
  slug: empire-flippers-rules
score:
  band: thin
  composite: 26.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.49
      facet: regulatory
      mean: 15.1
      score: 25.0
      weight: 0.15
    base: 25.13
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 26.61
  coverage:
    artifact_dirs: 18
    catalog_earned: 56.2
    catalog_earned_first_party: 0.0
    catalog_gap: 58.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 19.1
    contract_governance: 22.0
    contract_quality: 22.1
    developer_ergonomics: 16.3
    discoverability: 67.9
    operational_transparency: 23.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 26.6
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 25.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Empire Flippers Domain Security
  slug: empire-flippers-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: empire-flippers
tags:
- Company
- Marketplace
- Mergers and Acquisitions
- Online Business
- Software-as-a-Service
website: https://empireflippers.com
---
