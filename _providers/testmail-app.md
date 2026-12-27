---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Self-serve signup
  onboarding: self-serve
  pricing: freemium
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
    agent_skills: verified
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
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 31.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 1
  human_in_the_loop: 0
  name: Testmail Agentic Access
  operation_count: 2
  slug: testmail-app-agentic-access
  summary_line: 2 operations · 1 acting
api_count: 1
apis:
- baseURL: https://api.testmail.app/api/json
  baseurl_source: declared
  description: Retrieve test emails from programmable inboxes
  name: Testmail Inbox API
  slug: testmail-app-inbox-api
- baseURL: https://api.testmail.app/api/graphql
  baseurl_source: declared
  description: GraphQL inbox query endpoint
  name: Testmail Graph QL API
  slug: testmail-app-graph-ql-api
artifact_total: 20
collections:
- collection_type: open
  name: Testmail GraphQL API
  slug: open-testmail-app-graphql-api
- collection_type: open
  name: Testmail GraphQL Inbox API
  slug: open-testmail-app-inbox-api
common:
- group: agent
  href: https://artifacts.apis.io/testmail-app/agentic-access/testmail-app-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/testmail-app-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/testmail-app/security/testmail-app-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/testmail-app-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/testmail-app/authentication/testmail-app-authentication.yml
  title: ''
  type: Authentication
  url: authentication/testmail-app-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://testmail.app
- group: docs
  title: ''
  type: Documentation
  url: https://testmail.app/docs/
- group: build
  title: ''
  type: GitHubOrg
  url: https://github.com/testmail-app
- group: other
  title: ''
  type: X
  url: https://x.com/testmailapp
- group: company
  title: ''
  type: Blog
  url: https://testmail.app/blog/
- group: commercial
  title: ''
  type: Pricing
  url: https://testmail.app/pricing/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.testmail.app
- group: commercial
  href: https://artifacts.apis.io/testmail-app/plans/testmail-app-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/testmail-app-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/testmail-app/rate-limits/testmail-app-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/testmail-app-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/testmail-app/finops/testmail-app-finops.yml
  title: ''
  type: FinOps
  url: finops/testmail-app-finops.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/testmail-app/testmail-mcp
created: '2026-06-13'
description: Testmail is an email testing API platform for developers and QA teams that provides programmable inboxes with unlimited email addresses via a namespace.tag routing scheme. It offers both a JSON REST API and a GraphQL API for instant, programmatic retrieval of test emails, supporting automated end-to-end email testing in development workflows and CI/CD pipelines. Key capabilities include wildcard tag searches, live queries, pagination, spam score testing via SpamAssassin, and attachment handling.
examples:
- key_count: 4
  name: Graphql Inbox Query
  slug: graphql-inbox-query
- key_count: 5
  name: Graphql Livequery
  slug: graphql-livequery
- key_count: 4
  name: Json Api Get Emails
  slug: json-api-get-emails
- key_count: 4
  name: Json Api Spam Report
  slug: json-api-spam-report
finops:
- has_sources: false
  method: generated
  name: Testmail Finops
  primary_unit: ''
  service_category: ''
  slug: testmail-app-finops
  template: true
graphqls:
- description: The Testmail.app GraphQL API provides a full-featured interface for querying test emails from programmable inboxes. Emails are routed to addresses in the format `{namespace}.{tag}@inbox.testmail.app`,
  name: Testmail.app GraphQL API
  slug: testmail-app-graphql
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/testmail-app.png
json_schemas:
- name: Email
  property_count: 11
  slug: email
- name: FilterInput
  property_count: 4
  slug: filter-input
- name: InboxResponse
  property_count: 6
  slug: inbox-response
jsonld:
- class_count: 6
  name: Testmail App Context
  property_count: 38
  slug: testmail-app-context
layout: provider
modified: '2026-06-13'
name: Testmail
nav: Providers
network: true
overview: 'Testmail publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs: Inbox API and Graph QL API. Tagged areas include Email Testing, Developer Tools, API Testing, GraphQL, and REST API.


  The Testmail catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Testmail''s developer surface includes authentication, documentation, engineering blog, pricing, and 10 more developer resources.'
plans:
- name: Testmail Plans Pricing
  plan_count: 4
  slug: testmail-app-plans-pricing
random_paper: 33
rate_limits:
- limit_count: 5
  name: Testmail Rate Limits
  slug: testmail-app-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Testmail — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 4
  slug: testmail-app-jsonschema-spectral-rules
score:
  band: thin
  composite: 34.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.4
      facet: regulatory
      mean: 15.1
      score: 12.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 35.76
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 34.65
  coverage:
    artifact_dirs: 20
    catalog_earned: 57.3
    catalog_earned_first_party: 0.0
    catalog_gap: 57.8
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 14.9
    contract_governance: 9.8
    contract_quality: 66.5
    developer_ergonomics: 29.5
    discoverability: 66.1
    operational_transparency: 19.0
  previous_composite: 34.7
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 2
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 12.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/testmail-app/testmail-app-2026-06-20T195154.png
security:
- kind: authentication
  name: Testmail Authentication
  slug: testmail-app-authentication
  summary_line: apiKey/http · 2 schemes
- kind: domain-security
  name: Testmail Domain Security
  slug: testmail-app-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: testmail-app
tags:
- Email Testing
- Developer Tools
- API Testing
- GraphQL
- REST API
- CI/CD
- QA Automation
- Programmable Inboxes
website: https://testmail.app
---
