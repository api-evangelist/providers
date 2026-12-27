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
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: false
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: na
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: false
    idempotency: na
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 28.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Sentiscale Fear & Greed Index API Agentic Access
  operation_count: 1
  slug: sentiscale-app-agentic-access
  summary_line: 1 operation
api_count: 1
apis:
- baseURL: https://api.sentiscale.app
  baseurl_source: declared
  description: Market sentiment readings, 0 (extreme fear) to 100 (extreme greed).
  name: Sentiscale Fear & Greed Index API Fear & Greed API
  slug: sentiscale-app-fear-greed-api
artifact_total: 6
common:
- group: other
  href: https://artifacts.apis.io/sentiscale-app/capabilities/sentiscale-app-capability-edges.yml
  title: Sentiscale Fear & Greed Index API Business Capability Map
  type: CapabilityMap
  url: capabilities/sentiscale-app-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/sentiscale-app/agentic-access/sentiscale-app-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/sentiscale-app-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/sentiscale-app/rules/sentiscale-app-rules.yml
  title: ''
  type: Spectral
  url: rules/sentiscale-app-rules.yml
- group: design
  href: https://artifacts.apis.io/sentiscale-app/json-ld/sentiscale-app-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/sentiscale-app-context.jsonld
- group: design
  href: https://artifacts.apis.io/sentiscale-app/vocabulary/sentiscale-app-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/sentiscale-app-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/sentiscale-app/data-model/sentiscale-app-data-model.yml
  title: ''
  type: DataModel
  url: data-model/sentiscale-app-data-model.yml
- group: design
  href: https://artifacts.apis.io/sentiscale-app/errors/sentiscale-app-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/sentiscale-app-problem-types.yml
- group: design
  href: https://artifacts.apis.io/sentiscale-app/conformance/sentiscale-app-conformance.yml
  title: ''
  type: Conformance
  url: conformance/sentiscale-app-conformance.yml
- group: agent
  href: https://artifacts.apis.io/sentiscale-app/llms/sentiscale-app-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/sentiscale-app-llms.txt
- group: other
  href: https://artifacts.apis.io/sentiscale-app/hosts/sentiscale-app-hosts.yml
  title: ''
  type: Hosts
  url: hosts/sentiscale-app-hosts.yml
- group: auth
  href: https://artifacts.apis.io/sentiscale-app/security/sentiscale-app-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/sentiscale-app-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://sentiscale.app
- group: docs
  title: ''
  type: Documentation
  url: https://sentiscale.app/api.html
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://sentiscale.app/privacy.html
- group: commercial
  title: ''
  type: TermsOfService
  url: https://sentiscale.app/terms.html
- group: operate
  title: ''
  type: Support
  url: https://sentiscale.app/help.html
created: '2026-11-22'
description: Sentiscale provides a free Fear & Greed Index API that delivers sentiment scores for US, Europe, and Asia markets. The API returns JSON with scores ranging 0‑100, band classifications, and attribution requirements. It is open for commercial and non‑commercial use without keys or signup, but requires a visible link back to sentiscale.app when displaying the data. Responses are cached for five minutes and updated roughly every half hour, supporting browsers and any origin.
json_schemas:
- name: FearGreedResponse
  property_count: 3
  slug: sentiscale-app-fear-greed-response
jsonld:
- class_count: 4
  name: Sentiscale App Context
  property_count: 10
  slug: sentiscale-app-context
layout: provider
modified: '2026-11-22'
name: Sentiscale Fear & Greed Index API
nav: Providers
network: true
overview: 'Sentiscale Fear & Greed Index API publishes 1 API contract indexed on the [APIs.io](https://apis.io/) network: Fear & Greed API. Tagged areas include Company, Sentiment, Finance, and Free.


  The Sentiscale Fear & Greed Index API catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Sentiscale Fear & Greed Index API''s developer surface includes documentation, support, and 14 more developer resources.'
random_paper: 33
rules:
- authorship: generated
  effective_rule_count: 94
  extends:
  - spectral:oas
  name: Sentiscale Fear & Greed Index API API Rules
  rule_count: 53
  severity_counts:
    error: 51
    hint: 0
    info: 1
    warn: 1
  slug: sentiscale-app-rules
score:
  band: thin
  composite: 35.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.12
      facet: regulatory
      mean: 15.1
      score: 14.3
      weight: 0.15
    base: 35.75
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 35.63
  coverage:
    artifact_dirs: 19
    catalog_earned: 49.2
    catalog_earned_first_party: 0.0
    catalog_gap: 50.9
    catalog_max: 100.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 34.8
    contract_governance: 35.6
    contract_quality: 62.6
    developer_ergonomics: 14.0
    discoverability: 60.7
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 35.6
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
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
    score: 14.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
security:
- kind: domain-security
  name: Sentiscale Fear & Greed Index API Domain Security
  slug: sentiscale-app-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: sentiscale-app
tags:
- Company
- Sentiment
- Finance
- Free
website: https://sentiscale.app
---
