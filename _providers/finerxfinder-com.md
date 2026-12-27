---
access_model:
  confidence: low
  label: Open access
  onboarding: open
  pricing: unknown
  public: true
  source:
  - security
  trial: false
  try_now: false
agent_readiness:
  band: human-only
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: false
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: derived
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
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 1.1
  scored_at: '2026-12-26'
api_count: 1
artifact_total: 4
common:
- group: design
  href: https://artifacts.apis.io/finerxfinder-com/rules/finerxfinder-com-rules.yml
  title: ''
  type: Spectral
  url: rules/finerxfinder-com-rules.yml
- group: design
  href: https://artifacts.apis.io/finerxfinder-com/json-ld/finerxfinder-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/finerxfinder-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/finerxfinder-com/vocabulary/finerxfinder-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/finerxfinder-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/finerxfinder-com/conformance/finerxfinder-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/finerxfinder-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/finerxfinder-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/finerxfinder-com/data-model/finerxfinder-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/finerxfinder-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/finerxfinder-com/errors/finerxfinder-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/finerxfinder-com-problem-types.yml
- group: agent
  href: https://artifacts.apis.io/finerxfinder-com/llms/finerxfinder-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/finerxfinder-com-llms.txt
- group: other
  href: https://artifacts.apis.io/finerxfinder-com/hosts/finerxfinder-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/finerxfinder-com-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.finerxfinder.com/en/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.finerxfinder.com/en/privacy
- group: start
  title: ''
  type: DeveloperPortal
  url: https://www.finerxfinder.com/en/developers
- group: docs
  title: ''
  type: APIReference
  url: https://www.finerxfinder.com/api/public/v1/docs
- group: auth
  href: https://artifacts.apis.io/finerxfinder-com/security/finerxfinder-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/finerxfinder-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.finerxfinder.com/
created: '2026-11-08'
description: FineRx compares recently observed, dated cash and discount-card prescription prices across US pharmacies — no account, no insurance, and no third-party trackers. One free discount card gives access to pricing at 34+ pharmacy chains including Walmart, CVS, Walgreens, Kroger, and Costco. Users can quickly see prescription costs before filling them, improving transparency and saving money.
image: https://www.finerxfinder.com/opengraph-image
jsonld:
- class_count: 69
  name: Finerxfinder Com Context
  property_count: 201
  slug: finerxfinder-com-context
layout: provider
modified: '2026-11-08'
name: FineRx
nav: Providers
network: true
overview: 'FineRx publishes 1 API contract indexed on the [APIs.io](https://apis.io/) network. Tagged areas include Healthcare, Pharmacy, Pricing, Consumer, and Transparency.


  The FineRx catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  FineRx''s developer surface includes API reference and 14 more developer resources.'
random_paper: 8
rules:
- authorship: generated
  effective_rule_count: 92
  extends:
  - spectral:oas
  name: FineRx API Rules
  rule_count: 51
  severity_counts:
    error: 46
    hint: 0
    info: 1
    warn: 4
  slug: finerxfinder-com-rules
score:
  band: emerging
  composite: 18.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.09
      facet: regulatory
      mean: 12.1
      score: 11.5
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 19.56
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 18.76
  coverage:
    artifact_dirs: 17
    catalog_earned: 43.8
    catalog_earned_first_party: 0.0
    catalog_gap: 71.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 22.0
    contract_quality: 17.5
    developer_ergonomics: 18.0
    discoverability: 55.4
    operational_transparency: 0.0
  previous_composite: 18.8
  provenance:
    conformance: derived
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 11.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: domain-security
  name: FineRx Domain Security
  slug: finerxfinder-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 1
skills:
- name: finerxfinder-com-get-and-email-card
  slug: finerxfinder-com-get-and-email-card
  url: https://artifacts.apis.io/finerxfinder-com/skills/finerxfinder-com-get-and-email-card.md
slug: finerxfinder-com
tags:
- Healthcare
- Pharmacy
- Pricing
- Consumer
- Transparency
website: https://www.finerxfinder.com/
---
