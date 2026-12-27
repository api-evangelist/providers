---
access_model:
  confidence: low
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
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
- description: PinSuite provides a personal library service with browser extensions and downloader tools. Documentation is available at the Guides page.
  name: PinSuite API
  slug: pinsuite-api
- description: 'PinSuite API as documented publicly: 9 operations. Contract generated from the documentation by API Evangelist (2026-11-21); not the provider''s own document.'
  name: PinSuite API
  slug: pinsuite-app-api
artifact_total: 7
common:
- group: commercial
  href: https://artifacts.apis.io/pinsuite-app/plans/pinsuite-app-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/pinsuite-app-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/pinsuite-app/rules/pinsuite-app-rules.yml
  title: ''
  type: Spectral
  url: rules/pinsuite-app-rules.yml
- group: design
  href: https://artifacts.apis.io/pinsuite-app/json-ld/pinsuite-app-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/pinsuite-app-context.jsonld
- group: design
  href: https://artifacts.apis.io/pinsuite-app/vocabulary/pinsuite-app-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/pinsuite-app-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/pinsuite-app/data-model/pinsuite-app-data-model.yml
  title: ''
  type: DataModel
  url: data-model/pinsuite-app-data-model.yml
- group: design
  href: https://artifacts.apis.io/pinsuite-app/conformance/pinsuite-app-conformance.yml
  title: ''
  type: Conformance
  url: conformance/pinsuite-app-conformance.yml
- group: agent
  href: https://artifacts.apis.io/pinsuite-app/llms/pinsuite-app-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/pinsuite-app-llms.txt
- group: agent
  href: https://artifacts.apis.io/pinsuite-app/well-known/pinsuite-app-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/pinsuite-app-well-known.yml
- group: other
  href: https://artifacts.apis.io/pinsuite-app/hosts/pinsuite-app-hosts.yml
  title: ''
  type: Hosts
  url: hosts/pinsuite-app-hosts.yml
- group: other
  href: https://artifacts.apis.io/pinsuite-app/vendors/pinsuite-app-vendors.yml
  title: ''
  type: Vendors
  url: vendors/pinsuite-app-vendors.yml
- group: start
  title: ''
  type: Login
  url: https://pinsuite.app/signin
- group: docs
  title: ''
  type: Documentation
  url: https://pinsuite.app/guides
- group: auth
  href: https://artifacts.apis.io/pinsuite-app/security/pinsuite-app-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/pinsuite-app-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://pinsuite.app/
- group: company
  title: ''
  type: Blog
  url: https://pinsuite.app/blog
- group: commercial
  title: ''
  type: TermsOfService
  url: https://pinsuite.app/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://pinsuite.app/privacy
- group: start
  title: ''
  type: GettingStarted
  url: https://pinsuite.app/about
coverage:
  checked: '2026-11-21'
  detail: Documentation pages are served as markdown via .md URLs but the main site renders via JavaScript, preventing automated spec discovery.
  evidence:
  - status: 200
    url: https://pinsuite.app/guides
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-21'
description: PinSuite is a personal library service that lets users save Pinterest boards, Instagram posts, images, and full web pages into a permanent, ad‑free archive. Built by solo developer Ashish, it offers browser extensions, downloader tools, and a web interface to keep saved content forever without algorithms or ads.
image: https://pinsuite.app/img/product-dashboard-full.png
json_schemas:
- name: PostMcpRequest
  property_count: 4
  slug: pinsuite-app-post-mcp-request
jsonld:
- class_count: 1
  name: Pinsuite App Context
  property_count: 4
  slug: pinsuite-app-context
layout: provider
modified: '2026-11-21'
name: PinSuite
nav: Providers
network: true
overview: 'PinSuite is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Personal Library, Content Saving, Social Media, No Ads, and Open Source.


  The PinSuite catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  PinSuite''s developer surface includes documentation, engineering blog, getting-started guide, and 15 more developer resources.'
plans:
- name: PinSuite Plans Pricing
  plan_count: 2
  slug: pinsuite-app-plans-pricing
random_paper: 7
rules:
- authorship: generated
  effective_rule_count: 70
  extends:
  - spectral:oas
  name: PinSuite API Rules
  rule_count: 29
  severity_counts:
    error: 27
    hint: 0
    info: 1
    warn: 1
  slug: pinsuite-app-rules
score:
  band: thin
  composite: 27.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.21
      facet: regulatory
      mean: 18.4
      score: 19.8
      weight: 0.15
    base: 27.27
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 27.48
  coverage:
    artifact_dirs: 19
    catalog_earned: 56.2
    catalog_earned_first_party: 8.0
    catalog_gap: 58.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 44.7
    contract_governance: 22.0
    contract_quality: 18.4
    developer_ergonomics: 23.3
    discoverability: 64.3
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 27.5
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
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 19.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: PinSuite Domain Security
  slug: pinsuite-app-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: pinsuite-app
tags:
- Personal Library
- Content Saving
- Social Media
- No Ads
- Open Source
website: https://pinsuite.app/
---
