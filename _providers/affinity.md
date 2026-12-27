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
  band_gated_from: agent-native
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
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: paginated
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 47.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 4
  human_in_the_loop: 0
  name: Affinity Agentic Access
  operation_count: 46
  slug: affinity-agentic-access
  summary_line: 46 operations · 4 acting
api_count: 1
apis:
- description: The legacy Affinity V1 API provides comprehensive read and write access to core CRM data including persons, organizations, opportunities, lists, notes, interactions, reminders, and webhooks. It uses H
  name: Affinity API V1
  slug: affinity-api-v1
- baseURL: https://api.affinity.co
  baseurl_source: declared
  description: Operations about auths
  name: Affinity Auth API
  slug: affinity-auth-api
- baseURL: https://api.affinity.co
  baseurl_source: declared
  description: Operations about companies
  name: Affinity Companies API
  slug: affinity-companies-api
- baseURL: https://api.affinity.co
  baseurl_source: declared
  description: Operations about company merges
  name: Affinity Company Merges API
  slug: affinity-companymerges-api
- baseURL: https://api.affinity.co
  baseurl_source: declared
  description: Operations about emails
  name: Affinity Emails API
  slug: affinity-emails-api
- baseURL: https://api.affinity.co
  baseurl_source: declared
  description: Operations about lists
  name: Affinity Lists API
  slug: affinity-lists-api
- baseURL: https://api.affinity.co
  baseurl_source: declared
  description: Operations about meetings
  name: Affinity Meetings API
  slug: affinity-meetings-api
- baseURL: https://api.affinity.co
  baseurl_source: declared
  description: Operations about notes
  name: Affinity Notes API
  slug: affinity-notes-api
- baseURL: https://api.affinity.co
  baseurl_source: declared
  description: Operations about opportunities
  name: Affinity Opportunities API
  slug: affinity-opportunities-api
- baseURL: https://api.affinity.co
  baseurl_source: declared
  description: Operations about person merges
  name: Affinity Person Merges API
  slug: affinity-personmerges-api
- baseURL: https://api.affinity.co
  baseurl_source: declared
  description: Operations about persons
  name: Affinity Persons API
  slug: affinity-persons-api
artifact_total: 46
collections:
- collection_type: open
  name: Affinity API v2 auth API
  slug: open-affinity-auth-api
- collection_type: open
  name: Affinity API v2 auth companies API
  slug: open-affinity-companies-api
- collection_type: open
  name: Affinity API v2 auth companyMerges API
  slug: open-affinity-companymerges-api
- collection_type: open
  name: Affinity API v2 auth emails API
  slug: open-affinity-emails-api
- collection_type: open
  name: Affinity API v2 auth lists API
  slug: open-affinity-lists-api
- collection_type: open
  name: Affinity API v2 auth meetings API
  slug: open-affinity-meetings-api
- collection_type: open
  name: Affinity API v2 auth notes API
  slug: open-affinity-notes-api
- collection_type: open
  name: Affinity API v2 auth opportunities API
  slug: open-affinity-opportunities-api
- collection_type: open
  name: Affinity API v2 auth personMerges API
  slug: open-affinity-personmerges-api
- collection_type: open
  name: Affinity API v2 auth persons API
  slug: open-affinity-persons-api
common:
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/affinity/overview
- group: other
  href: https://artifacts.apis.io/affinity/capabilities/affinity-capability-edges.yml
  title: Affinity Business Capability Map
  type: CapabilityMap
  url: capabilities/affinity-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/affinity/agentic-access/affinity-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/affinity-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/affinity/security/affinity-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/affinity-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/affinity/security/affinity-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/affinity-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/affinity/authentication/affinity-authentication.yml
  title: ''
  type: Authentication
  url: authentication/affinity-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://www.affinity.co/
- group: docs
  title: ''
  type: Documentation
  url: https://developer.affinity.co/
- group: build
  title: ''
  type: GitHubOrg
  url: https://github.com/affinity
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/project-affinity
- group: company
  title: ''
  type: Blog
  url: https://www.affinity.co/resources/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://www.affinity.co/product/affinity-pricing
- group: operate
  title: ''
  type: StatusPage
  url: https://status.affinity.co/
- group: other
  title: ''
  type: X
  url: https://x.com/affinity
- group: commercial
  href: https://artifacts.apis.io/affinity/plans/affinity-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/affinity-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/affinity/rate-limits/affinity-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/affinity-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/affinity/finops/affinity-finops.yml
  title: ''
  type: FinOps
  url: finops/affinity-finops.yml
- group: design
  href: https://artifacts.apis.io/affinity/vocabulary/affinity-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/affinity-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/affinity/json-ld/affinity-context.jsonld
  title: ''
  type: JSONLDContext
  url: json-ld/affinity-context.jsonld
created: '2026-06-12'
description: 'Affinity is a relationship intelligence CRM built for private equity, venture capital, and investment banking teams. It provides a REST API that enables developers to manage contacts, organizations, opportunities, lists, notes, and relationship timelines derived from email and calendar activity. The API is available in two versions: a legacy V1 with full read/write capabilities for persons, companies, opportunities, notes, interactions, reminders, and webhooks, and a modern V2 RESTful interface designed for internal apps, automated workflows, and third-party integrations. API access is included in the Scale, Advanced, and Enterprise subscription tiers, with monthly call limits ranging from 100,000 to unlimited depending on the plan.'
examples:
- key_count: 24
  name: Affinity V2 Examples
  slug: affinity-v2-examples
finops:
- has_sources: false
  method: generated
  name: Affinity Finops
  primary_unit: ''
  service_category: ''
  slug: affinity-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/affinity.png
json_schemas:
- name: Attendee
  property_count: 2
  slug: affinity-attendee
- name: CompanyData
  property_count: 3
  slug: affinity-companydata
- name: Field
  property_count: 5
  slug: affinity-field
- name: FieldValue
  property_count: 0
  slug: affinity-fieldvalue
- name: Grant
  property_count: 3
  slug: affinity-grant
- name: ListEntry
  property_count: 5
  slug: affinity-listentry
- name: Meeting
  property_count: 7
  slug: affinity-meeting
- name: notes.Note
  property_count: 0
  slug: affinity-note
- name: Opportunity
  property_count: 3
  slug: affinity-opportunity
- name: Pagination
  property_count: 2
  slug: affinity-pagination
- name: PersonData
  property_count: 5
  slug: affinity-persondata
- name: Tenant
  property_count: 3
  slug: affinity-tenant
- name: User
  property_count: 4
  slug: affinity-user
- name: WhoAmI
  property_count: 3
  slug: affinity-whoami
jsonld:
- class_count: 50
  name: Affinity Context
  property_count: 14
  slug: affinity-context
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.affinity.co over HTTP.
  name: Affinity MCP Server
  slug: affinity
modified: '2026-06-12'
name: Affinity
nav: Providers
network: true
overview: 'Affinity publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 11 APIs, including Auth API, Companies API, Company Merges API, and 8 more. Tagged areas include CRM, Relationship Intelligence, Private Equity, Venture Capital, and Contacts.


  The Affinity catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Affinity''s developer surface includes authentication, documentation, engineering blog, pricing, and 15 more developer resources.'
plans:
- name: Affinity Plans Pricing
  plan_count: 4
  slug: affinity-plans-pricing
random_paper: 18
rate_limits:
- limit_count: 5
  name: Affinity Rate Limits
  slug: affinity-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Affinity — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: affinity-jsonschema-spectral-rules
score:
  band: thin
  composite: 38.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.45
      facet: regulatory
      mean: 15.1
      score: 18.1
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 39.07
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 38.81
  coverage:
    artifact_dirs: 21
    catalog_earned: 61.8
    catalog_earned_first_party: 0.0
    catalog_gap: 53.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 21.3
    contract_governance: 23.5
    contract_quality: 64.8
    developer_ergonomics: 24.4
    discoverability: 75.0
    operational_transparency: 26.2
  previous_composite: 38.8
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 10
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 18.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/affinity/affinity-2026-06-20T165626.png
security:
- kind: authentication
  name: Affinity Authentication
  slug: affinity-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Affinity Domain Security
  slug: affinity-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Affinity Trust Center
  slug: affinity-trust-center
  summary_line: SOC 2, ISO 27001, ISO 27017, ISO 27018
slug: affinity
tags:
- CRM
- Relationship Intelligence
- Private Equity
- Venture Capital
- Contacts
- Organization
- Opportunities
- Deal Management
website: https://www.affinity.co/
---
