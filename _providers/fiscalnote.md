---
access_model:
  confidence: medium
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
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
    auth_clarity: bearer
    cli: na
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
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 31.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: FiscalNote Agentic Access
  operation_count: 26
  slug: fiscalnote-agentic-access
  summary_line: 26 operations
api_count: 4
apis:
- baseURL: https://api.fiscalnote.com
  baseurl_source: declared
  description: Access legislation and bill data from federal, state, and international jurisdictions.
  name: FiscalNote Bills API
  slug: fiscalnote-bills-api
- baseURL: https://api.fiscalnote.com
  baseurl_source: declared
  description: Access legislative committee records including membership and jurisdiction information.
  name: FiscalNote Committees API
  slug: fiscalnote-committees-api
- baseURL: https://api.fiscalnote.com
  baseurl_source: declared
  description: Manage and retrieve organizational issues for tracking policy topics and legislative priorities.
  name: FiscalNote Issues API
  slug: fiscalnote-issues-api
- baseURL: https://api.fiscalnote.com
  baseurl_source: declared
  description: Manage and retrieve labels used to categorize and organize legislation and policy items.
  name: FiscalNote Labels API
  slug: fiscalnote-labels-api
- baseURL: https://api.fiscalnote.com
  baseurl_source: declared
  description: Access legislative data spanning Congress, all 50 U.S. states, and international jurisdictions.
  name: FiscalNote Legislation API
  slug: fiscalnote-legislation-api
- baseURL: https://api.fiscalnote.com
  baseurl_source: declared
  description: Access legislator-specific data including voting records, sponsored legislation, and committee memberships.
  name: FiscalNote Legislators API
  slug: fiscalnote-legislators-api
- baseURL: https://api.fiscalnote.com
  baseurl_source: declared
  description: Access government official profiles including legislators, executives, and appointees.
  name: FiscalNote Officials API
  slug: fiscalnote-officials-api
- baseURL: https://api.fiscalnote.com
  baseurl_source: declared
  description: Access government organization records including agencies, departments, and independent bodies.
  name: FiscalNote Organizations API
  slug: fiscalnote-organizations-api
- baseURL: https://api.fiscalnote.com
  baseurl_source: declared
  description: Access AI-powered policy analysis, impact summaries, and monitoring signals for policy changes.
  name: FiscalNote Policy Intelligence API
  slug: fiscalnote-policy-intelligence-api
- baseURL: https://api.fiscalnote.com
  baseurl_source: declared
  description: Access the real-time presidential transcript feed delivering primary-source transcripts of presidential communications.
  name: FiscalNote Presidential Transcripts API
  slug: fiscalnote-presidential-transcripts-api
- baseURL: https://api.fiscalnote.com
  baseurl_source: declared
  description: Access regulatory data including proposed and final rules across federal and state agencies.
  name: FiscalNote Regulations API
  slug: fiscalnote-regulations-api
- baseURL: https://api.fiscalnote.com
  baseurl_source: declared
  description: Access regulatory documents including proposed rules, final rules, and notices from government agencies.
  name: FiscalNote Regulatory Documents API
  slug: fiscalnote-regulatory-documents-api
- baseURL: https://api.fiscalnote.com
  baseurl_source: declared
  description: Access stakeholder intelligence including government officials and organizational relationships.
  name: FiscalNote Stakeholders API
  slug: fiscalnote-stakeholders-api
artifact_total: 41
collections:
- collection_type: open
  name: FiscalNote AppData API
  slug: open-fiscalnote-appdata
- collection_type: open
  name: FiscalNote AppData Bills API
  slug: open-fiscalnote-bills-api
- collection_type: open
  name: FiscalNote AppData Bills Committees API
  slug: open-fiscalnote-committees-api
- collection_type: open
  name: FiscalNote AppData Bills Issues API
  slug: open-fiscalnote-issues-api
- collection_type: open
  name: FiscalNote AppData Bills Labels API
  slug: open-fiscalnote-labels-api
- collection_type: open
  name: FiscalNote AppData Bills Legislation API
  slug: open-fiscalnote-legislation-api
- collection_type: open
  name: FiscalNote AppData Bills Legislators API
  slug: open-fiscalnote-legislators-api
- collection_type: open
  name: FiscalNote AppData Bills Officials API
  slug: open-fiscalnote-officials-api
- collection_type: open
  name: FiscalNote Organization API
  slug: open-fiscalnote-organization
- collection_type: open
  name: FiscalNote AppData Bills Organizations API
  slug: open-fiscalnote-organizations-api
- collection_type: open
  name: FiscalNote People API
  slug: open-fiscalnote-people
- collection_type: open
  name: FiscalNote AppData Bills Policy Intelligence API
  slug: open-fiscalnote-policy-intelligence-api
- collection_type: open
  name: FiscalNote PolicyNote API
  slug: open-fiscalnote-policynote
- collection_type: open
  name: FiscalNote AppData Bills Presidential Transcripts API
  slug: open-fiscalnote-presidential-transcripts-api
- collection_type: open
  name: FiscalNote AppData Bills Regulations API
  slug: open-fiscalnote-regulations-api
- collection_type: open
  name: FiscalNote AppData Bills Regulatory Documents API
  slug: open-fiscalnote-regulatory-documents-api
- collection_type: open
  name: FiscalNote AppData Bills Stakeholders API
  slug: open-fiscalnote-stakeholders-api
common:
- group: other
  href: https://artifacts.apis.io/fiscalnote/capabilities/fiscalnote-capability-edges.yml
  title: FiscalNote Business Capability Map
  type: CapabilityMap
  url: capabilities/fiscalnote-capability-edges.yml
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/fiscalnote/overview
- group: commercial
  href: https://artifacts.apis.io/fiscalnote/plans/fiscalnote-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/fiscalnote-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/fiscalnote/rate-limits/fiscalnote-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/fiscalnote-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/fiscalnote/finops/fiscalnote-finops.yml
  title: ''
  type: FinOps
  url: finops/fiscalnote-finops.yml
- group: agent
  href: https://artifacts.apis.io/fiscalnote/agentic-access/fiscalnote-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/fiscalnote-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/fiscalnote/security/fiscalnote-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/fiscalnote-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/fiscalnote/authentication/fiscalnote-authentication.yml
  title: ''
  type: Authentication
  url: authentication/fiscalnote-authentication.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/FiscalNote
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/fiscalnote
- group: company
  title: ''
  type: Website
  url: https://fiscalnote.com/
- group: start
  title: ''
  type: Portal
  url: https://apidocs.fiscalnote.com/
- group: docs
  title: ''
  type: Documentation
  url: https://apidocs.fiscalnote.com/apis
- group: company
  title: ''
  type: Blog
  url: https://fiscalnote.com/blog
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://fiscalnote.com/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://fiscalnote.com/terms
- group: start
  title: ''
  type: Login
  url: https://app.fiscalnote.com/
- group: design
  href: https://artifacts.apis.io/fiscalnote/json-ld/fiscalnote-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/fiscalnote-context.jsonld
- group: docs
  href: https://artifacts.apis.io/fiscalnote/json-schema/fiscalnote-legislation-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/fiscalnote-legislation-schema.json
- group: docs
  href: https://artifacts.apis.io/fiscalnote/json-schema/fiscalnote-official-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/fiscalnote-official-schema.json
- group: docs
  href: https://artifacts.apis.io/fiscalnote/json-schema/fiscalnote-transcript-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/fiscalnote-transcript-schema.json
created: '2026-03-24'
description: FiscalNote is a policy intelligence platform that provides legislative, regulatory, and stakeholder data spanning Congress, all 50 U.S. states, and more than 100 countries. FiscalNote expanded its PolicyNote API to eliminate AI hallucinations in compliance workflows by providing primary-source verified policy data.
finops:
- has_sources: true
  method: generated
  name: FiscalNote Finops
  primary_unit: ''
  service_category: Government / Policy Intelligence
  slug: fiscalnote-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/fiscalnote.png
json_schemas:
- name: FiscalNote Legislation
  property_count: 19
  slug: fiscalnote-legislation
- name: FiscalNote Government Official
  property_count: 23
  slug: fiscalnote-official
- name: FiscalNote Presidential Transcript
  property_count: 14
  slug: fiscalnote-transcript
jsonld:
- class_count: 0
  name: Fiscalnote Context
  property_count: 5
  slug: fiscalnote-context
layout: provider
modified: '2026-05-19'
name: FiscalNote
nav: Providers
network: true
overview: 'FiscalNote publishes 4 API contracts, indexed on the [APIs.io](https://apis.io/) network as 13 APIs, including Bills API, Committees API, Issues API, and 10 more. Tagged areas include Government, Legislation, Policy, Political Intelligence, and Regulations.


  The FiscalNote catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  FiscalNote''s developer surface includes authentication, developer portal, documentation, engineering blog, and 17 more developer resources.'
plans:
- name: FiscalNote Plans Pricing
  plan_count: 4
  slug: fiscalnote-plans-pricing
random_paper: 24
rate_limits:
- limit_count: 1
  name: FiscalNote Rate Limits
  slug: fiscalnote-rate-limits
rules:
- authorship: generated
  effective_rule_count: 6
  extends: []
  name: FiscalNote — jsonschema rules
  rule_count: 6
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 4
  slug: fiscalnote-jsonschema-spectral-rules
score:
  band: developing
  composite: 39.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.98
      facet: regulatory
      mean: 13.3
      score: 19.8
      weight: 0.15
    base: 38.66
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 39.64
  coverage:
    artifact_dirs: 18
    catalog_earned: 53.3
    catalog_earned_first_party: 0.0
    catalog_gap: 61.8
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 34.0
    contract_governance: 9.8
    contract_quality: 59.4
    developer_ergonomics: 33.7
    discoverability: 78.6
    operational_transparency: 9.5
  previous_composite: 39.6
  provenance:
    agentic_access: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 13
  regulatory:
    applies: true
    matched_via: tags
    regime: Government & Public Sector
    regime_id: government
    score: 19.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/fiscalnote/fiscalnote-2026-06-20T181249.png
security:
- kind: authentication
  name: FiscalNote Authentication
  slug: fiscalnote-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: FiscalNote Domain Security
  slug: fiscalnote-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: fiscalnote
tags:
- Government
- Legislation
- Policy
- Political Intelligence
- Regulations
website: https://fiscalnote.com/
---
