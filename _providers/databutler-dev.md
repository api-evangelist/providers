---
access_model:
  confidence: low
  gated: none
  gated_source:
  - onboarding
  label: Open access
  onboarding: open
  pricing: unknown
  public: true
  source:
  - authentication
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
    cli: false
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: na
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: na
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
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
  score: 33.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: databutler-dev Agentic Access
  operation_count: 2
  slug: databutler-dev-agentic-access
  summary_line: 2 operations
api_count: 1
apis:
- description: Official facts and rates API providing verified data across multiple jurisdictions. No authentication required.
  name: Data Butler API
  slug: data-butler-api
- description: 'databutler-dev API as documented publicly: 58 operations. Contract generated from the documentation by API Evangelist (2026-10-29); not the provider''s own document.'
  name: databutler-dev API
  slug: databutler-dev-api
- baseURL: https://databutler.dev
  baseurl_source: declared
  conformant_ops: 0
  description: The F API from databutler-dev, for f.
  name: databutler-dev F API
  slug: databutler-dev-f-api
artifact_total: 14
common:
- group: design
  href: https://artifacts.apis.io/databutler-dev/rules/databutler-dev-rules.yml
  title: ''
  type: Spectral
  url: rules/databutler-dev-rules.yml
- group: design
  href: https://artifacts.apis.io/databutler-dev/json-ld/databutler-dev-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/databutler-dev-context.jsonld
- group: design
  href: https://artifacts.apis.io/databutler-dev/vocabulary/databutler-dev-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/databutler-dev-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/databutler-dev/data-model/databutler-dev-data-model.yml
  title: ''
  type: DataModel
  url: data-model/databutler-dev-data-model.yml
- group: design
  href: https://artifacts.apis.io/databutler-dev/conformance/databutler-dev-conformance.yml
  title: ''
  type: Conformance
  url: conformance/databutler-dev-conformance.yml
- group: agent
  href: https://artifacts.apis.io/databutler-dev/llms/databutler-dev-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/databutler-dev-llms.txt
- group: agent
  href: https://artifacts.apis.io/databutler-dev/mcp/databutler-dev-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/databutler-dev-mcp.yml
- group: other
  href: https://artifacts.apis.io/databutler-dev/hosts/databutler-dev-hosts.yml
  title: ''
  type: Hosts
  url: hosts/databutler-dev-hosts.yml
- group: other
  href: https://artifacts.apis.io/databutler-dev/vendors/databutler-dev-vendors.yml
  title: ''
  type: Vendors
  url: vendors/databutler-dev-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://databutler.dev/terms
- group: start
  title: ''
  type: SignUp
  url: https://databutler.dev/f/uk/gov/register-birth/where
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://databutler.dev/privacy
- group: auth
  href: https://artifacts.apis.io/databutler-dev/security/databutler-dev-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/databutler-dev-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://databutler.dev/
- group: commercial
  href: https://artifacts.apis.io/databutler-dev/terms/databutler-dev-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/databutler-dev-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/databutler-dev/privacy/databutler-dev-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/databutler-dev-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/databutler-dev/eligibility/databutler-dev-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/databutler-dev-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/databutler-dev/ai-preferences/databutler-dev-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/databutler-dev-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/databutler-dev/data-license/databutler-dev-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/databutler-dev-data-license.yml
created: '2026-10-29'
description: Data Butler provides official rates, thresholds, and reference data for AI agents across multiple jurisdictions such as the UK, US, Germany, and the EU. The service offers a REST API and an MCP endpoint for querying tax, social‑insurance, vehicle, and other official figures, each with source URLs, verified dates, and digital signatures. No accounts, cookies, or IP logging are used; only anonymous event counts are recorded. The site includes a changelog of verified facts, RSS/Atom feeds, and documentation at /api and llms.txt.
json_schemas:
- name: PostApiStatsRequest
  property_count: 1
  slug: databutler-dev-post-api-stats-request
jsonld:
- class_count: 1
  name: Databutler Dev Context
  property_count: 1
  slug: databutler-dev-context
layout: provider
mcp_servers:
- description: Remote MCP server at databutler.dev.
  name: databutler-dev MCP Server
  slug: databutler-dev-mcp-yml
modified: '2026-10-29'
name: databutler-dev
nav: Providers
network: true
overview: 'databutler-dev publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 3 APIs, including F API, and 2 more. Tagged areas include Company, Data, Tax, and Reference.


  The databutler-dev catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  databutler-dev''s developer surface includes signup flow and 18 more developer resources.'
random_paper: 28
rules:
- authorship: generated
  effective_rule_count: 51
  extends:
  - spectral:oas
  name: databutler-dev API Rules
  rule_count: 10
  severity_counts:
    error: 8
    hint: 0
    info: 1
    warn: 1
  slug: databutler-dev-rules
score:
  band: thin
  composite: 26.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.12
      facet: regulatory
      mean: 15.1
      score: 14.3
      weight: 0.15
    base: 26.69
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 26.57
  coverage:
    artifact_dirs: 33
    catalog_earned: 41.2
    catalog_earned_first_party: 0.0
    catalog_gap: 73.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 22.0
    contract_quality: 40.1
    developer_ergonomics: 0.0
    discoverability: 55.0
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 26.6
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 50.0
      derived: 1
      marker_coverage: 50.0
      total: 2
    mcp: first-party
    skills: unknown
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
screenshot: https://apis.io/screenshots/databutler-dev/databutler-dev-2026-11-03T130133.png
security:
- kind: authentication
  name: databutler-dev Authentication
  slug: databutler-dev-authentication
  summary_line: 0 schemes
- kind: domain-security
  name: databutler-dev Domain Security
  slug: databutler-dev-domain-security
  summary_line: TLSv1.3 · HSTS
skill_count: 4
skills:
- name: get-fact
  slug: databutler-dev-getFact
  url: https://artifacts.apis.io/databutler-dev/skills/databutler-dev-getFact.md
- name: get-facts
  slug: databutler-dev-getFacts
  url: https://artifacts.apis.io/databutler-dev/skills/databutler-dev-getFacts.md
- name: resolve-fact
  slug: databutler-dev-resolveFact
  url: https://artifacts.apis.io/databutler-dev/skills/databutler-dev-resolveFact.md
- name: what-changed-since
  slug: databutler-dev-whatChangedSince
  url: https://artifacts.apis.io/databutler-dev/skills/databutler-dev-whatChangedSince.md
slug: databutler-dev
tags:
- Company
- Data
- Tax
- Reference
website: https://databutler.dev/
---
