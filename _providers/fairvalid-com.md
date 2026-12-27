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
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: verified
    idempotency: verified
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
    pagination_ratio: paginated
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 52.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 5
  human_in_the_loop: 0
  name: FairValid Agentic Access
  operation_count: 12
  slug: fairvalid-com-agentic-access
  summary_line: 12 operations · 5 acting
api_count: 1
apis:
- baseURL: https://fairvalid.com/help/api
  baseurl_source: declared
  description: Read-only workspace credits for live keys
  name: FairValid Balance API
  slug: fairvalid-com-balance-api
- baseURL: https://fairvalid.com/help/api
  baseurl_source: declared
  description: Scoped lead previews, confirmed acquisitions and saved verified work emails.
  name: FairValid Fair Match API
  slug: fairvalid-com-fairmatch-api
- baseURL: https://fairvalid.com/help/api
  baseurl_source: declared
  description: Asynchronous bulk and single-email verification
  name: FairValid Jobs API
  slug: fairvalid-com-jobs-api
- baseURL: https://fairvalid.com/help/api
  baseurl_source: declared
  description: Free deterministic test-key responses. Bulk sandbox jobs and replay records are retained for 30 days; use a new idempotency key after that window.
  name: FairValid Simulator API
  slug: fairvalid-com-simulator-api
artifact_total: 19
asyncapis:
- description: ''
  name: Fairvalid Com Webhooks
  slug: fairvalid-com-webhooks
common:
- group: other
  href: https://artifacts.apis.io/fairvalid-com/capabilities/fairvalid-com-capability-edges.yml
  title: FairValid Business Capability Map
  type: CapabilityMap
  url: capabilities/fairvalid-com-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/fairvalid-com/agentic-access/fairvalid-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/fairvalid-com-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/fairvalid-com/plans/fairvalid-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/fairvalid-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/fairvalid-com/rules/fairvalid-com-rules.yml
  title: ''
  type: Spectral
  url: rules/fairvalid-com-rules.yml
- group: design
  href: https://artifacts.apis.io/fairvalid-com/json-ld/fairvalid-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/fairvalid-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/fairvalid-com/vocabulary/fairvalid-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/fairvalid-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/fairvalid-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/fairvalid-com/asyncapi/fairvalid-com-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/fairvalid-com-webhooks.yml
- group: design
  href: https://artifacts.apis.io/fairvalid-com/data-model/fairvalid-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/fairvalid-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/fairvalid-com/conventions/fairvalid-com-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/fairvalid-com-conventions.yml
- group: design
  href: https://artifacts.apis.io/fairvalid-com/conventions/fairvalid-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/fairvalid-com-conventions.yml
- group: design
  href: https://artifacts.apis.io/fairvalid-com/errors/fairvalid-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/fairvalid-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/fairvalid-com/conformance/fairvalid-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/fairvalid-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/fairvalid-com/well-known/fairvalid-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/fairvalid-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/fairvalid-com/hosts/fairvalid-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/fairvalid-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/fairvalid-com/vendors/fairvalid-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/fairvalid-com-vendors.yml
- group: design
  title: ''
  type: Webhooks
  url: https://fairvalid.com/help/webhooks
- group: auth
  title: ''
  type: TrustCenter
  url: https://fairvalid.com/trust
- group: operate
  title: ''
  type: StatusPage
  url: https://status.fairvalid.com/
- group: start
  title: ''
  type: Login
  url: https://fairvalid.com/auth/sign-in
- group: auth
  href: https://artifacts.apis.io/fairvalid-com/authentication/fairvalid-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/fairvalid-com-authentication.yml
- group: auth
  href: https://artifacts.apis.io/fairvalid-com/security/fairvalid-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/fairvalid-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://fairvalid.com
- group: docs
  title: ''
  type: Documentation
  url: https://fairvalid.com/help/api
- group: docs
  title: ''
  type: APIReference
  url: https://fairvalid.com/help/api
- group: start
  title: ''
  type: GettingStarted
  url: https://fairvalid.com/how-it-works
- group: commercial
  title: ''
  type: Pricing
  url: https://fairvalid.com/pricing
- group: company
  title: ''
  type: Blog
  url: https://fairvalid.com/blog
- group: operate
  title: ''
  type: Support
  url: https://fairvalid.com/contact
- group: commercial
  title: ''
  type: TermsOfService
  url: https://fairvalid.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://fairvalid.com/privacy
created: '2026-11-13'
description: FairValid provides email verification and FairMatch contact search services, allowing users to validate email addresses, discover new contacts, and manage email verification credits. The platform offers a free tier with 300 credits per month, detailed API documentation, and integrations with tools like Google Sheets, HubSpot, and Mailchimp. It emphasizes data privacy, transparent pricing, and robust API features for developers to automate email validation workflows.
image: https://fairvalid.com/brand/social-preview.png
json_schemas:
- name: Balance
  property_count: 10
  slug: fairvalid-com-balance
- name: FairMatchBatch
  property_count: 11
  slug: fairvalid-com-fair-match-batch
- name: FairMatchFilters
  property_count: 11
  slug: fairvalid-com-fair-match-filters
- name: FairMatchSearchInput
  property_count: 6
  slug: fairvalid-com-fair-match-search-input
- name: JobAccepted
  property_count: 9
  slug: fairvalid-com-job-accepted
- name: Results
  property_count: 7
  slug: fairvalid-com-results
jsonld:
- class_count: 18
  name: Fairvalid Com Context
  property_count: 65
  slug: fairvalid-com-context
layout: provider
modified: '2026-11-13'
name: FairValid
nav: Providers
network: true
overview: 'FairValid publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 4 APIs, including Balance API, Fair Match API, Jobs API, and 1 more. Tagged areas include Email Verification, Contact Search, Sales, and Marketing.


  The FairValid catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  FairValid''s developer surface includes authentication, documentation, API reference, getting-started guide, pricing, engineering blog, support, and 24 more developer resources.'
plans:
- name: FairValid Plans Pricing
  plan_count: 6
  slug: fairvalid-com-plans-pricing
random_paper: 30
rules:
- authorship: generated
  effective_rule_count: 93
  extends:
  - spectral:oas
  name: FairValid API Rules
  rule_count: 52
  severity_counts:
    error: 50
    hint: 0
    info: 1
    warn: 1
  slug: fairvalid-com-rules
score:
  band: developing
  composite: 52.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.23
      facet: regulatory
      mean: 15.1
      score: 23.3
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 52.39
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 52.91
  coverage:
    artifact_dirs: 25
    catalog_earned: 69.8
    catalog_earned_first_party: 12.0
    catalog_gap: 45.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 68.1
    contract_governance: 22.0
    contract_quality: 71.9
    developer_ergonomics: 48.3
    discoverability: 57.1
    operational_transparency: 21.4
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 52.9
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 4
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 23.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: FairValid Authentication
  slug: fairvalid-com-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: FairValid Domain Security
  slug: fairvalid-com-domain-security
  summary_line: TLSv1.3
skill_count: 2
skills:
- name: fairvalid-com-acquire-leads
  slug: fairvalid-com-acquire-leads
  url: https://artifacts.apis.io/fairvalid-com/skills/fairvalid-com-acquire-leads.md
- name: fairvalid-com-submit-job-and-fetch-results
  slug: fairvalid-com-submit-job-and-fetch-results
  url: https://artifacts.apis.io/fairvalid-com/skills/fairvalid-com-submit-job-and-fetch-results.md
slug: fairvalid-com
tags:
- Email Verification
- Contact Search
- Sales
- Marketing
website: https://fairvalid.com
---
