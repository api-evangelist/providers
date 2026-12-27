---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: na
    dynamic_client_registration: false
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
    pagination_ratio: paginated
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
  score: 27.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Sliq Agentic Access
  operation_count: 5
  slug: getsliq-com-agentic-access
  summary_line: 5 operations
api_count: 1
apis:
- description: Read‑only public API providing access to GTM data, prospects and agents.
  name: Sliq Public API
  slug: sliq-public-api
- baseURL: https://api.getsliq.com/v1
  baseurl_source: declared
  description: The Agents API from Sliq — 1 operation(s) for agents.
  name: Sliq Agents API
  slug: getsliq-com-agents-api
- baseURL: https://api.getsliq.com/v1
  baseurl_source: declared
  description: The People API from Sliq — 3 operation(s) for people.
  name: Sliq People API
  slug: getsliq-com-people-api
artifact_total: 12
common:
- group: agent
  href: https://artifacts.apis.io/getsliq-com/agentic-access/getsliq-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/getsliq-com-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/getsliq-com/rules/getsliq-com-rules.yml
  title: ''
  type: Spectral
  url: rules/getsliq-com-rules.yml
- group: design
  href: https://artifacts.apis.io/getsliq-com/json-ld/getsliq-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/getsliq-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/getsliq-com/vocabulary/getsliq-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/getsliq-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/getsliq-com/data-model/getsliq-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/getsliq-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/getsliq-com/conformance/getsliq-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/getsliq-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/getsliq-com/llms/getsliq-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/getsliq-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/getsliq-com/well-known/getsliq-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/getsliq-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/getsliq-com/hosts/getsliq-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/getsliq-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/getsliq-com/vendors/getsliq-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/getsliq-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://getsliq.com/terms-of-use
- group: operate
  title: ''
  type: Support
  url: https://getsliq.com/support
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://getsliq.com/privacy-policy
- group: company
  title: ''
  type: Blog
  url: https://getsliq.com/blog
- group: docs
  title: ''
  type: APIReference
  url: https://api.getsliq.com/v1/docs
- group: auth
  href: https://artifacts.apis.io/getsliq-com/authentication/getsliq-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/getsliq-com-authentication.yml
- group: auth
  href: https://artifacts.apis.io/getsliq-com/security/getsliq-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/getsliq-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://getsliq.com/
created: '2026-11-10'
description: Sliq is an AI‑powered outbound automation platform that lets users describe sales motions in plain English. It automates prospect finding, personalized LinkedIn and email outreach, follow‑up, and pipeline tracking across tools like LinkedIn, Gmail, Slack, Notion, HubSpot and Salesforce. Plans start free with 200 credits, with paid tiers up to $89 per month for higher credit limits.
image: https://getsliq.com/blog/images/og-home-v2.png
json_schemas:
- name: InteractionsOut
  property_count: 2
  slug: getsliq-com-interactions-out
- name: PagedAgentOut
  property_count: 3
  slug: getsliq-com-paged-agent-out
- name: PagedPersonOut
  property_count: 3
  slug: getsliq-com-paged-person-out
- name: PersonOut
  property_count: 12
  slug: getsliq-com-person-out
jsonld:
- class_count: 8
  name: Getsliq Com Context
  property_count: 24
  slug: getsliq-com-context
layout: provider
modified: '2026-11-10'
name: Sliq
nav: Providers
network: true
overview: 'Sliq publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 3 APIs, including Agents API, People API, and 1 more. Tagged areas include Outbound Sales and Sales Outreach.


  The Sliq catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Sliq''s developer surface includes support, engineering blog, API reference, authentication, and 14 more developer resources.'
random_paper: 5
rules:
- authorship: generated
  effective_rule_count: 88
  extends:
  - spectral:oas
  name: Sliq API Rules
  rule_count: 47
  severity_counts:
    error: 44
    hint: 0
    info: 2
    warn: 1
  slug: getsliq-com-rules
score:
  band: thin
  composite: 35.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.54
      facet: regulatory
      mean: 15.1
      score: 18.7
      weight: 0.15
    base: 34.72
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 35.26
  coverage:
    artifact_dirs: 20
    catalog_earned: 57.8
    catalog_earned_first_party: 0.0
    catalog_gap: 57.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 22.0
    contract_quality: 68.5
    developer_ergonomics: 25.6
    discoverability: 64.3
    operational_transparency: 0.0
  previous_composite: 35.3
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 100.0
      total: 2
    mcp: derived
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
screenshot: https://apis.io/screenshots/getsliq-com/getsliq-com-2026-12-08T212212.png
security:
- kind: authentication
  name: Sliq Authentication
  slug: getsliq-com-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Sliq Domain Security
  slug: getsliq-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: getsliq-com
tags:
- Outbound Sales
- Sales Outreach
website: https://getsliq.com/
---
