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
  score: 19.7
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: 'klyo API as documented publicly: 4 operations. Contract generated from the documentation by API Evangelist (2026-11-13); not the provider''s own document.'
  name: klyo API
  slug: klyo-pl-api
artifact_total: 6
common:
- group: commercial
  href: https://artifacts.apis.io/klyo-pl/plans/klyo-pl-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/klyo-pl-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/klyo-pl/rules/klyo-pl-rules.yml
  title: ''
  type: Spectral
  url: rules/klyo-pl-rules.yml
- group: design
  href: https://artifacts.apis.io/klyo-pl/json-ld/klyo-pl-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/klyo-pl-context.jsonld
- group: design
  href: https://artifacts.apis.io/klyo-pl/vocabulary/klyo-pl-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/klyo-pl-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/klyo-pl/data-model/klyo-pl-data-model.yml
  title: ''
  type: DataModel
  url: data-model/klyo-pl-data-model.yml
- group: design
  href: https://artifacts.apis.io/klyo-pl/conformance/klyo-pl-conformance.yml
  title: ''
  type: Conformance
  url: conformance/klyo-pl-conformance.yml
- group: agent
  href: https://artifacts.apis.io/klyo-pl/llms/klyo-pl-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/klyo-pl-llms.txt
- group: agent
  href: https://artifacts.apis.io/klyo-pl/well-known/klyo-pl-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/klyo-pl-well-known.yml
- group: other
  href: https://artifacts.apis.io/klyo-pl/hosts/klyo-pl-hosts.yml
  title: ''
  type: Hosts
  url: hosts/klyo-pl-hosts.yml
- group: other
  href: https://artifacts.apis.io/klyo-pl/vendors/klyo-pl-vendors.yml
  title: ''
  type: Vendors
  url: vendors/klyo-pl-vendors.yml
- group: company
  title: ''
  type: Blog
  url: https://klyo.pl/blog/
- group: docs
  title: ''
  type: Documentation
  url: https://dev.klyo.pl/
- group: auth
  href: https://artifacts.apis.io/klyo-pl/security/klyo-pl-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/klyo-pl-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://klyo.pl/
coverage:
  detail: Documentation pages are rendered via JavaScript, preventing machine‑readable contract discovery.
  evidence:
  - status: 200
    url: https://klyo.pl/
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-13'
description: Klyo is a Łódź‑based software house offering web development, e‑commerce, SEO, hosting, and custom AI automation solutions. They build responsive websites, online stores, and bespoke applications for businesses, emphasizing fast performance, direct client contact, and transparent pricing. Their portfolio includes web projects, game portals, and system integrations, showcasing a focus on SEO rankings and modern web technologies.
image: https://klyo.pl/logo/klyo-og.png
json_schemas:
- name: PostApiPrzeswietlV1BadajRequest
  property_count: 2
  slug: klyo-pl-post-api-przeswietl-v1-badaj-request
jsonld:
- class_count: 1
  name: Klyo Pl Context
  property_count: 2
  slug: klyo-pl-context
layout: provider
modified: '2026-11-13'
name: klyo
nav: Providers
network: true
overview: 'klyo is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Software, Web Development, SEO, Hosting, and AI Automation.


  The klyo catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  klyo''s developer surface includes engineering blog, documentation, and 12 more developer resources.'
plans:
- name: klyo Plans Pricing
  plan_count: 3
  slug: klyo-pl-plans-pricing
random_paper: 32
rules:
- authorship: generated
  effective_rule_count: 71
  extends:
  - spectral:oas
  name: klyo API Rules
  rule_count: 30
  severity_counts:
    error: 28
    hint: 0
    info: 1
    warn: 1
  slug: klyo-pl-rules
score:
  band: emerging
  composite: 22.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.74
      facet: regulatory
      mean: 15.1
      score: 10.2
      weight: 0.15
    base: 23.05
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 22.31
  coverage:
    artifact_dirs: 19
    catalog_earned: 60.2
    catalog_earned_first_party: 12.0
    catalog_gap: 54.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 25.5
    contract_governance: 35.6
    contract_quality: 19.7
    developer_ergonomics: 11.6
    discoverability: 64.3
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 22.3
  provenance:
    conformance: first-party
    contracts:
      callable: 0.0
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
    score: 10.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/klyo-pl/klyo-pl-2026-12-08T223059.png
security:
- kind: domain-security
  name: klyo Domain Security
  slug: klyo-pl-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: klyo-pl
tags:
- Software
- Web Development
- SEO
- Hosting
- AI Automation
website: https://klyo.pl/
---
