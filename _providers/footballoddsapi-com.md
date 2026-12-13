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
  band: human-only
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: false
    cli: na
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_server: false
    mcp_tool_quality: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
    oss_agent_tooling: na
    pagination_ratio: na
    protected_resource_metadata: false
    rate_limit_signal: false
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 4.6
  scored_at: '2026-12-12'
api_count: 1
apis:
- description: Provides real‑time football odds, value bets and arbitrage data via JSON endpoints. Base URL is https://footballoddsapi.com/v1 as documented on the developer page.
  name: Football Odds API
  slug: football-odds-api
artifact_total: 4
common:
- group: design
  href: https://artifacts.apis.io/footballoddsapi-com/rules/footballoddsapi-com-rules.yml
  title: ''
  type: Spectral
  url: rules/footballoddsapi-com-rules.yml
- group: design
  href: https://artifacts.apis.io/footballoddsapi-com/json-ld/footballoddsapi-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/footballoddsapi-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/footballoddsapi-com/vocabulary/footballoddsapi-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/footballoddsapi-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/footballoddsapi-com/data-model/footballoddsapi-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/footballoddsapi-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/footballoddsapi-com/errors/footballoddsapi-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/footballoddsapi-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/footballoddsapi-com/conformance/footballoddsapi-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/footballoddsapi-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/footballoddsapi-com/llms/footballoddsapi-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/footballoddsapi-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/footballoddsapi-com/well-known/footballoddsapi-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/footballoddsapi-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/footballoddsapi-com/hosts/footballoddsapi-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/footballoddsapi-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/footballoddsapi-com/vendors/footballoddsapi-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/footballoddsapi-com-vendors.yml
- group: docs
  title: ''
  type: APIReference
  url: https://footballoddsapi.com/llms.txt
- group: auth
  href: https://artifacts.apis.io/footballoddsapi-com/security/footballoddsapi-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/footballoddsapi-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://footballoddsapi.com
- group: docs
  title: ''
  type: Documentation
  url: https://footballoddsapi.com/openapi.json
- group: commercial
  title: ''
  type: TermsOfService
  url: https://footballoddsapi.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://footballoddsapi.com/privacy
coverage:
  checked: '2026-12-08'
  detail: The provider’s documentation page lists an OpenAPI JSON link but returns 404, and no other machine‑readable spec is available.
  evidence:
  - status: 404
    url: https://footballoddsapi.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-08'
description: FootballOddsAPI provides real‑time football odds, value bets and arbitrage data via a JSON API. It aggregates feeds from over 10 bookmakers covering 125+ leagues, delivering prematch and live 1X2, Asian handicap and over/under odds. The service offers a free demo key with rate limits of 10 requests/second and 5 000 requests/hour, and paid plans with higher limits and additional data such as real‑time odds and extended value‑bet information. Documentation, terms of service, and privacy policy are available on the site.
image: https://footballoddsapi.com/opengraph-image
jsonld:
- class_count: 8
  name: Footballoddsapi Com Context
  property_count: 12
  slug: footballoddsapi-com-context
layout: provider
modified: '2026-12-08'
name: FootballOddsAPI
nav: Providers
network: true
overview: 'FootballOddsAPI publishes 1 API contract indexed on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Sports, Odds, Data, and Football.


  The FootballOddsAPI catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  FootballOddsAPI''s developer surface includes API reference, documentation, and 14 more developer resources.'
random_paper: 23
rules:
- authorship: generated
  effective_rule_count: 97
  extends:
  - spectral:oas
  name: FootballOddsAPI API Rules
  rule_count: 56
  severity_counts:
    error: 54
    hint: 0
    info: 1
    warn: 1
  slug: footballoddsapi-com-rules
score:
  band: emerging
  composite: 20.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.36
      facet: regulatory
      mean: 15.1
      score: 12.7
      weight: 0.15
    base: 21.0
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 20.64
  coverage:
    artifact_dirs: 16
    catalog_earned: 53.8
    catalog_earned_first_party: 0.0
    catalog_gap: 61.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 17.0
    contract_governance: 22.0
    contract_quality: 17.5
    developer_ergonomics: 16.3
    discoverability: 73.2
    operational_transparency: 0.0
  provenance:
    conformance: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 12.7
  schema_version: 0.35.0
  scored_at: '2026-12-12'
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
security:
- kind: domain-security
  name: FootballOddsAPI Domain Security
  slug: footballoddsapi-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: footballoddsapi-com
tags:
- Company
- Sports
- Odds
- Data
- Football
website: https://footballoddsapi.com
---
