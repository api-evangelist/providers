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
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: false
    cli: na
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: na
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: na
    markdown_negotiation: true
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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 35.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Tafqeet Agentic Access
  operation_count: 2
  slug: ahmed-abdelhamed-com-agentic-access
  summary_line: 2 operations
api_count: 1
apis:
- baseURL: https://ahmed-abdelhamed.com/api/v1
  baseurl_source: declared
  description: The Currencies API from Tafqeet, for currencies.
  name: Tafqeet Currencies API
  slug: ahmed-abdelhamed-com-currencies-api
- baseURL: https://ahmed-abdelhamed.com/api/v1
  baseurl_source: declared
  description: The Tafqeet API from Tafqeet, for tafqeet.
  name: Tafqeet Tafqeet API
  slug: ahmed-abdelhamed-com-tafqeet-api
artifact_total: 8
common:
- group: agent
  href: https://artifacts.apis.io/ahmed-abdelhamed-com/agentic-access/ahmed-abdelhamed-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/ahmed-abdelhamed-com-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/ahmed-abdelhamed-com/rules/ahmed-abdelhamed-com-rules.yml
  title: ''
  type: Spectral
  url: rules/ahmed-abdelhamed-com-rules.yml
- group: design
  href: https://artifacts.apis.io/ahmed-abdelhamed-com/json-ld/ahmed-abdelhamed-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/ahmed-abdelhamed-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/ahmed-abdelhamed-com/vocabulary/ahmed-abdelhamed-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/ahmed-abdelhamed-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/ahmed-abdelhamed-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/ahmed-abdelhamed-com/data-model/ahmed-abdelhamed-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/ahmed-abdelhamed-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/ahmed-abdelhamed-com/errors/ahmed-abdelhamed-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/ahmed-abdelhamed-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/ahmed-abdelhamed-com/conformance/ahmed-abdelhamed-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/ahmed-abdelhamed-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/ahmed-abdelhamed-com/llms/ahmed-abdelhamed-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/ahmed-abdelhamed-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/ahmed-abdelhamed-com/well-known/ahmed-abdelhamed-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/ahmed-abdelhamed-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/ahmed-abdelhamed-com/hosts/ahmed-abdelhamed-com-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/ahmed-abdelhamed-com-hosts.yml
- group: start
  title: ''
  type: SignUp
  url: https://ahmed-abdelhamed.com/blog/register-domain-name/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://ahmed-abdelhamed.com/privacy-policy/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/elalmy
- group: start
  title: ''
  type: DeveloperPortal
  url: https://ahmed-abdelhamed.com/developer/
- group: operate
  title: ''
  type: ChangeLog
  url: https://github.com/elalmy/yafta/releases/tag/v1.000
- group: company
  title: ''
  type: Blog
  url: https://ahmed-abdelhamed.com/blog/
- group: start
  title: ''
  type: GettingStarted
  url: https://ahmed-abdelhamed.com/tracking-setup/
- group: auth
  href: https://artifacts.apis.io/ahmed-abdelhamed-com/security/ahmed-abdelhamed-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ahmed-abdelhamed-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://ahmed-abdelhamed.com/
- group: docs
  title: ''
  type: Documentation
  url: https://ahmed-abdelhamed.com/en/tools/tafqeet-api/
- group: docs
  title: ''
  type: APIReference
  url: https://ahmed-abdelhamed.com/api/v1/openapi.json
- group: agent
  title: ''
  type: LLMs
  url: https://ahmed-abdelhamed.com/llms.txt
created: '2026-12-23'
description: Tafqeet provides a free REST API that converts numeric values and monetary amounts into their full Arabic and English word representations, supporting twenty currencies. It is designed for invoicing, cheque writing, and contract generation, offering HTTPS and CORS enabled endpoints without requiring an API key or registration. The service aims to simplify financial document creation for developers and businesses by delivering accurate linguistic conversions for numbers and money amounts.
image: https://ahmed-abdelhamed.com/wp-content/themes/ahmed-abdelhamed/assets/img/og-default.jpg
json_schemas:
- name: Currency
  property_count: 6
  slug: ahmed-abdelhamed-com-currency
- name: Words
  property_count: 6
  slug: ahmed-abdelhamed-com-words
jsonld:
- class_count: 3
  name: Ahmed Abdelhamed Com Context
  property_count: 13
  slug: ahmed-abdelhamed-com-context
layout: provider
modified: '2026-12-23'
name: Tafqeet
nav: Providers
network: true
overview: 'Tafqeet publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs: Currencies API and Tafqeet API. Tagged areas include Company, Finance, Localization, and Numbers.


  The Tafqeet catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Tafqeet''s developer surface includes signup flow, changelog, engineering blog, getting-started guide, documentation, API reference, and 17 more developer resources.'
random_paper: 15
rules:
- authorship: generated
  effective_rule_count: 82
  extends:
  - spectral:oas
  name: Tafqeet API Rules
  rule_count: 41
  severity_counts:
    error: 39
    hint: 0
    info: 1
    warn: 1
  slug: ahmed-abdelhamed-com-rules
score:
  band: thin
  composite: 38.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.68
      facet: regulatory
      mean: 15.1
      score: 10.6
      weight: 0.15
    base: 38.85
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 38.17
  coverage:
    artifact_dirs: 19
    catalog_earned: 51.2
    catalog_earned_first_party: 0.0
    catalog_gap: 63.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 19.1
    contract_governance: 22.0
    contract_quality: 57.3
    developer_ergonomics: 45.8
    discoverability: 64.3
    operational_transparency: 19.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 2
    mcp: derived
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
security:
- kind: domain-security
  name: Tafqeet Domain Security
  slug: ahmed-abdelhamed-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: ahmed-abdelhamed-com
tags:
- Company
- Finance
- Localization
- Numbers
website: https://ahmed-abdelhamed.com/
---
