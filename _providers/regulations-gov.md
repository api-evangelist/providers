---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Free · Self-serve signup
  onboarding: self-serve
  pricing: free
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: true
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
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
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
  score: 30.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Regulations.gov Agentic Access
  operation_count: 7
  slug: regulations-gov-agentic-access
  summary_line: 7 operations
api_count: 1
apis:
- baseURL: https://api.regulations.gov
  baseurl_source: declared
  description: Utilities to support submitting public comments
  name: Regulations.gov comment submission utilities API
  slug: regulations-gov-comment-submission-utilities-api
- baseURL: https://api.regulations.gov
  baseurl_source: declared
  description: Public comments submitted on regulatory documents
  name: Regulations.gov Comments API
  slug: regulations-gov-comments-api
- baseURL: https://api.regulations.gov
  baseurl_source: declared
  description: Regulatory dockets grouping related documents
  name: Regulations.gov Dockets API
  slug: regulations-gov-dockets-api
- baseURL: https://api.regulations.gov
  baseurl_source: declared
  description: Federal regulatory documents including notices, rules, and proposed rules
  name: Regulations.gov Documents API
  slug: regulations-gov-documents-api
artifact_total: 23
collections:
- collection_type: open
  name: Regulations.gov comment submission utilities API
  slug: open-regulations-gov-comment-submission-utilities-api
- collection_type: open
  name: Regulations.gov comment submission utilities comments API
  slug: open-regulations-gov-comments-api
- collection_type: open
  name: Regulations.gov comment submission utilities dockets API
  slug: open-regulations-gov-dockets-api
- collection_type: open
  name: Regulations.gov comment submission utilities documents API
  slug: open-regulations-gov-documents-api
common:
- group: other
  href: https://artifacts.apis.io/regulations-gov/capabilities/regulations-gov-capability-edges.yml
  title: Regulations.gov Business Capability Map
  type: CapabilityMap
  url: capabilities/regulations-gov-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/regulations-gov/agentic-access/regulations-gov-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/regulations-gov-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/regulations-gov/security/regulations-gov-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/regulations-gov-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/regulations-gov/authentication/regulations-gov-authentication.yml
  title: ''
  type: Authentication
  url: authentication/regulations-gov-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://www.regulations.gov/
- group: docs
  title: ''
  type: Documentation
  url: https://open.gsa.gov/api/regulationsgov/
- group: build
  title: ''
  type: GitHubOrg
  url: https://github.com/GSA
- group: company
  title: ''
  type: Blog
  url: https://www.gsa.gov/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://api.data.gov/docs/rate-limits/
- group: commercial
  href: https://artifacts.apis.io/regulations-gov/plans/regulations-gov-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/regulations-gov-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/regulations-gov/rate-limits/regulations-gov-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/regulations-gov-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/regulations-gov/finops/regulations-gov-finops.yml
  title: ''
  type: FinOps
  url: finops/regulations-gov-finops.yml
- group: operate
  title: ''
  type: Support
  url: https://www.regulations.gov/support
created: '2026-06-13'
description: Regulations.gov is the US federal government's central portal for public participation in the rulemaking process, operated by the General Services Administration. Its REST API enables programmatic access to regulatory dockets, proposed rules, final rules, supporting documents, and public comments submitted to federal agencies. Developers can search and filter content across all federal agencies, retrieve full document and comment details with attachments, and submit public comments programmatically. The API is managed through api.data.gov and uses API key authentication.
examples:
- key_count: 2
  name: Comment List Response
  slug: comment-list-response
- key_count: 1
  name: Comment Submission Request
  slug: comment-submission-request
- key_count: 1
  name: Docket Detail Response
  slug: docket-detail-response
- key_count: 2
  name: Document List Response
  slug: document-list-response
finops:
- has_sources: false
  method: generated
  name: Regulations.gov Finops
  primary_unit: ''
  service_category: ''
  slug: regulations-gov-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/regulations-gov.png
json_schemas:
- name: Comment
  property_count: 3
  slug: comment
- name: Docket
  property_count: 3
  slug: docket
- name: Document
  property_count: 3
  slug: document
jsonld:
- class_count: 5
  name: Regulations Gov Context
  property_count: 99
  slug: regulations-gov-context
layout: provider
modified: '2026-06-13'
name: Regulations.gov
nav: Providers
network: true
overview: 'Regulations.gov publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 4 APIs, including comment submission utilities API, Comments API, Dockets API, and 1 more. Tagged areas include Government, Federal Rulemaking, Public Comments, Regulatory, and Dockets.


  The Regulations.gov catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Regulations.gov''s developer surface includes authentication, documentation, engineering blog, pricing, support, and 8 more developer resources.'
plans:
- name: Regulations.gov Plans Pricing
  plan_count: 2
  slug: regulations-gov-plans-pricing
random_paper: 14
rate_limits:
- limit_count: 0
  name: Regulations.gov Rate Limits
  slug: regulations-gov-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Regulations.gov — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: regulations-gov-jsonschema-spectral-rules
score:
  band: thin
  composite: 32.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.03
      facet: regulatory
      mean: 13.3
      score: 13.5
      weight: 0.15
    base: 31.94
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 31.97
  coverage:
    artifact_dirs: 19
    catalog_earned: 53.3
    catalog_earned_first_party: 0.0
    catalog_gap: 61.8
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 9.8
    contract_quality: 65.0
    developer_ergonomics: 27.9
    discoverability: 66.1
    operational_transparency: 4.8
  previous_composite: 32.0
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 4
  regulatory:
    applies: true
    matched_via: tags
    regime: Government & Public Sector
    regime_id: government
    score: 13.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/regulations-gov/regulations-gov-2026-06-20T192801.png
security:
- kind: authentication
  name: Regulations.gov Authentication
  slug: regulations-gov-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Regulations.gov Domain Security
  slug: regulations-gov-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: regulations-gov
tags:
- Government
- Federal Rulemaking
- Public Comments
- Regulatory
- Dockets
- GSA
- Open Data
- Government Data
website: https://www.regulations.gov/
---
