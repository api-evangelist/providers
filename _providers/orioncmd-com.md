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
    well_known_catalog: true
  schema_version: '0.2'
  score: 17.2
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: 'OrionCmd API as documented publicly: 13 operations. Contract generated from the documentation by API Evangelist (2026-11-20); not the provider''s own document.'
  name: OrionCmd API
  slug: orioncmd-com-api
artifact_total: 6
common:
- group: commercial
  href: https://artifacts.apis.io/orioncmd-com/plans/orioncmd-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/orioncmd-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/orioncmd-com/rules/orioncmd-com-rules.yml
  title: ''
  type: Spectral
  url: rules/orioncmd-com-rules.yml
- group: design
  href: https://artifacts.apis.io/orioncmd-com/json-ld/orioncmd-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/orioncmd-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/orioncmd-com/vocabulary/orioncmd-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/orioncmd-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/orioncmd-com/data-model/orioncmd-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/orioncmd-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/orioncmd-com/conformance/orioncmd-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/orioncmd-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/orioncmd-com/llms/orioncmd-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/orioncmd-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/orioncmd-com/well-known/orioncmd-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/orioncmd-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/orioncmd-com/hosts/orioncmd-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/orioncmd-com-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://orioncmd.com/terms
- group: operate
  title: ''
  type: StatusPage
  url: https://orioncmd.com/status
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://orioncmd.com/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://orioncmd.com/pricing
- group: company
  title: ''
  type: Blog
  url: https://orioncmd.com/blog
- group: auth
  href: https://artifacts.apis.io/orioncmd-com/security/orioncmd-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/orioncmd-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://orioncmd.com/
created: '2026-11-20'
description: OrionCmd provides website monitoring and threat intelligence services, offering uptime checks, SSL certificate health monitoring, DNS change detection, email authentication verification, breach exposure alerts, and optional authorized scans. Users can monitor websites and firewall endpoints, receive plain‑English alerts, and access free and paid plans with varying feature sets.
image: https://orioncmd.com/opengraph.jpg
json_schemas:
- name: PostV1WatchRequest
  property_count: 2
  slug: orioncmd-com-post-v1-watch-request
jsonld:
- class_count: 1
  name: Orioncmd Com Context
  property_count: 2
  slug: orioncmd-com-context
layout: provider
modified: '2026-11-20'
name: OrionCmd
nav: Providers
network: true
overview: 'OrionCmd is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Monitoring, Threat Intelligence, Uptime, SSL, and DNS.


  The OrionCmd catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  OrionCmd''s developer surface includes pricing, engineering blog, and 14 more developer resources.'
plans:
- name: OrionCmd Plans Pricing
  plan_count: 3
  slug: orioncmd-com-plans-pricing
random_paper: 23
rules:
- authorship: generated
  effective_rule_count: 80
  extends:
  - spectral:oas
  name: OrionCmd API Rules
  rule_count: 39
  severity_counts:
    error: 35
    hint: 0
    info: 1
    warn: 3
  slug: orioncmd-com-rules
score:
  band: thin
  composite: 27.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.12
      facet: regulatory
      mean: 15.1
      score: 14.3
      weight: 0.15
    base: 27.28
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 27.16
  coverage:
    artifact_dirs: 19
    catalog_earned: 60.2
    catalog_earned_first_party: 12.0
    catalog_gap: 54.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 22.0
    contract_quality: 18.4
    developer_ergonomics: 2.3
    discoverability: 75.0
    operational_transparency: 14.3
  previous_composite: 27.2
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
    score: 14.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: OrionCmd Domain Security
  slug: orioncmd-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: orioncmd-com
tags:
- Monitoring
- Threat Intelligence
- Uptime
- SSL
- DNS
website: https://orioncmd.com/
---
