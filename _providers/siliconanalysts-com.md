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
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: na
    dynamic_client_registration: true
    error_semantics: false
    event_surface_described: false
    idempotency: na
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
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 39.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Silicon Analysts Agentic Access
  operation_count: 2
  slug: siliconanalysts-com-agentic-access
  summary_line: 2 operations
api_count: 1
apis:
- baseURL: https://siliconanalysts.com
  baseurl_source: declared
  description: API discovery, self-serve usage audit, dataset catalog, and the machine-readable data dictionary.
  name: Silicon Analysts Meta API
  slug: siliconanalysts-com-meta-api
artifact_total: 6
common:
- group: agent
  href: https://artifacts.apis.io/siliconanalysts-com/agentic-access/siliconanalysts-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/siliconanalysts-com-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/siliconanalysts-com/rules/siliconanalysts-com-rules.yml
  title: ''
  type: Spectral
  url: rules/siliconanalysts-com-rules.yml
- group: design
  href: https://artifacts.apis.io/siliconanalysts-com/json-ld/siliconanalysts-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/siliconanalysts-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/siliconanalysts-com/vocabulary/siliconanalysts-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/siliconanalysts-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/siliconanalysts-com/data-model/siliconanalysts-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/siliconanalysts-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/siliconanalysts-com/conformance/siliconanalysts-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/siliconanalysts-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/siliconanalysts-com/llms/siliconanalysts-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/siliconanalysts-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/siliconanalysts-com/well-known/siliconanalysts-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/siliconanalysts-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/siliconanalysts-com/hosts/siliconanalysts-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/siliconanalysts-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/siliconanalysts-com/vendors/siliconanalysts-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/siliconanalysts-com-vendors.yml
- group: auth
  href: https://artifacts.apis.io/siliconanalysts-com/security/siliconanalysts-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/siliconanalysts-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://siliconanalysts.com/
- group: docs
  title: ''
  type: Documentation
  url: https://siliconanalysts.com/developers
- group: commercial
  title: ''
  type: TermsOfService
  url: https://siliconanalysts.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://siliconanalysts.com/privacy
- group: company
  title: ''
  type: About
  url: https://siliconanalysts.com/about
created: '2026-11-24'
description: Silicon Analysts is an independent, personal research project offering free semiconductor cost calculators and AI chip analysis tools. It provides a provenance‑backed data platform covering wafer pricing, HBM, packaging, fabs, and foundry allocation, with datasets queryable by humans and AI agents. The site aims to educate students, hobbyists, and professionals about chip manufacturing economics through interactive tools and up‑to‑date market data.
image: https://siliconanalysts.com/og-image.png
json_schemas:
- name: Envelope
  property_count: 1
  slug: siliconanalysts-com-envelope
jsonld:
- class_count: 1
  name: Siliconanalysts Com Context
  property_count: 1
  slug: siliconanalysts-com-context
layout: provider
modified: '2026-11-24'
name: Silicon Analysts
nav: Providers
network: true
overview: 'Silicon Analysts publishes 1 API contract indexed on the [APIs.io](https://apis.io/) network: Meta API. Tagged areas include Semiconductor Cost Modeling, AI Chip Data, Market Intelligence, Supply Chain, and Packaging.


  The Silicon Analysts catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Silicon Analysts'' developer surface includes documentation and 15 more developer resources.'
random_paper: 36
rules:
- authorship: generated
  effective_rule_count: 72
  extends:
  - spectral:oas
  name: Silicon Analysts API Rules
  rule_count: 31
  severity_counts:
    error: 29
    hint: 0
    info: 1
    warn: 1
  slug: siliconanalysts-com-rules
score:
  band: thin
  composite: 30.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.54
      facet: regulatory
      mean: 15.1
      score: 18.7
      weight: 0.15
    base: 29.65
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 30.19
  coverage:
    artifact_dirs: 16
    catalog_earned: 53.2
    catalog_earned_first_party: 0.0
    catalog_gap: 61.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 22.0
    contract_quality: 57.7
    developer_ergonomics: 9.3
    discoverability: 73.2
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 30.2
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 1
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 18.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
security:
- kind: domain-security
  name: Silicon Analysts Domain Security
  slug: siliconanalysts-com-domain-security
  summary_line: TLSv1.3 · HSTS
slug: siliconanalysts-com
tags:
- Semiconductor Cost Modeling
- AI Chip Data
- Market Intelligence
- Supply Chain
- Packaging
- HBM
website: https://siliconanalysts.com/
---
