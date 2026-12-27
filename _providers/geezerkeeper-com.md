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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: verified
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
    openapi_examples: false
    operation_distinctiveness: distinct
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
    well_known_catalog: false
  schema_version: '0.2'
  score: 23.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: GeezerKeeper Agentic Access
  operation_count: 8
  slug: geezerkeeper-com-agentic-access
  summary_line: 8 operations
api_count: 1
apis:
- baseURL: https://geezerkeeper.com
  baseurl_source: declared
  description: Maintained, privacy-safe facts and unfilled templates.
  name: GeezerKeeper Reference data API
  slug: geezerkeeper-com-reference-data-api
- baseURL: https://geezerkeeper.com
  baseurl_source: declared
  description: The Reported Numbers.json API from GeezerKeeper — 1 operation(s) for reported numbers.json.
  name: GeezerKeeper Reported Numbers.json API
  slug: geezerkeeper-com-reported-numbers-json-api
artifact_total: 9
common:
- group: agent
  href: https://artifacts.apis.io/geezerkeeper-com/agentic-access/geezerkeeper-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/geezerkeeper-com-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/geezerkeeper-com/rules/geezerkeeper-com-rules.yml
  title: ''
  type: Spectral
  url: rules/geezerkeeper-com-rules.yml
- group: design
  href: https://artifacts.apis.io/geezerkeeper-com/json-ld/geezerkeeper-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/geezerkeeper-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/geezerkeeper-com/vocabulary/geezerkeeper-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/geezerkeeper-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/geezerkeeper-com/data-model/geezerkeeper-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/geezerkeeper-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/geezerkeeper-com/errors/geezerkeeper-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/geezerkeeper-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/geezerkeeper-com/conformance/geezerkeeper-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/geezerkeeper-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/geezerkeeper-com/llms/geezerkeeper-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/geezerkeeper-com-llms.txt
- group: other
  href: https://artifacts.apis.io/geezerkeeper-com/hosts/geezerkeeper-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/geezerkeeper-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/geezerkeeper-com/vendors/geezerkeeper-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/geezerkeeper-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://geezerkeeper.com/Terms
- group: operate
  title: ''
  type: Support
  url: https://geezerkeeper.com/support/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://geezerkeeper.com/Privacy
- group: docs
  title: ''
  type: Documentation
  url: https://geezerkeeper.com/guides/stop-seniorly-calls.html
- group: docs
  title: ''
  type: APIReference
  url: https://geezerkeeper.com/llms.txt
- group: auth
  href: https://artifacts.apis.io/geezerkeeper-com/security/geezerkeeper-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/geezerkeeper-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://geezerkeeper.com/
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://geezerkeeper.com/.well-known/agent-skills/index.json
created: '2026-11-09'
description: GeezerKeeper provides independent self‑service software that lets seniors or their advocates stop unwanted senior‑care referral calls. Users can map each exit job without sharing personal details, generate a free request, or purchase a command‑center tool for $19 to organize clean‑up across multiple providers. The platform emphasizes privacy, browser‑only data handling, and a simple web form to halt contact cascades.
image: https://geezerkeeper.com/assets/social-card.png
json_schemas:
- name: ReferralDeadlineRegistry
  property_count: 5
  slug: geezerkeeper-com-referral-deadline-registry
- name: RequestTemplateRegistry
  property_count: 5
  slug: geezerkeeper-com-request-template-registry
- name: RouteRegistry
  property_count: 4
  slug: geezerkeeper-com-route-registry
jsonld:
- class_count: 4
  name: Geezerkeeper Com Context
  property_count: 20
  slug: geezerkeeper-com-context
layout: provider
modified: '2026-11-09'
name: GeezerKeeper
nav: Providers
network: true
overview: 'GeezerKeeper publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs: Reference data API and Reported Numbers.json API. Tagged areas include Company, Senior Care, Privacy, Software, and Automation.


  The GeezerKeeper catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  GeezerKeeper''s developer surface includes support, documentation, API reference, and 15 more developer resources.'
random_paper: 2
rules:
- authorship: generated
  effective_rule_count: 87
  extends:
  - spectral:oas
  name: GeezerKeeper API Rules
  rule_count: 46
  severity_counts:
    error: 44
    hint: 0
    info: 1
    warn: 1
  slug: geezerkeeper-com-rules
score:
  band: thin
  composite: 37.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.12
      facet: regulatory
      mean: 15.1
      score: 14.3
      weight: 0.15
    base: 37.51
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 37.39
  coverage:
    artifact_dirs: 19
    catalog_earned: 59.8
    catalog_earned_first_party: 0.0
    catalog_gap: 40.3
    catalog_max: 100.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 34.8
    contract_governance: 22.0
    contract_quality: 60.6
    developer_ergonomics: 27.2
    discoverability: 73.2
    operational_transparency: 0.0
  previous_composite: 37.4
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 2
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
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/geezerkeeper-com/geezerkeeper-com-2026-12-08T211517.png
security:
- kind: domain-security
  name: GeezerKeeper Domain Security
  slug: geezerkeeper-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: geezerkeeper-com
tags:
- Company
- Senior Care
- Privacy
- Software
- Automation
website: https://geezerkeeper.com/
---
