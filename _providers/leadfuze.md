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
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: verified
    idempotency: verified
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: paginated
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: verified
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 45.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 34
  human_in_the_loop: 0
  name: LeadFuze Agentic Access
  operation_count: 69
  slug: leadfuze-agentic-access
  summary_line: 69 operations · 34 acting
api_count: 1
apis:
- baseURL: https://console.leadfuze.com/api/v1
  baseurl_source: declared
  description: 'Check whether an address will accept mail before you send to it, one at a time, 100 at once or a whole file. ### Statuses `valid` is safe to send. `risky` means the domain accepts every address (catch'
  name: LeadFuze Email verification API
  slug: leadfuze-email-verification-api
- baseURL: https://console.leadfuze.com/api/v1
  baseurl_source: declared
  description: 'Turn an email, phone number, LinkedIn URL or domain into a full person record with the company attached. One at a time, or a CSV in the background. ### Credits One credit per person returned. No match'
  name: LeadFuze Enrichment API
  slug: leadfuze-enrichment-api
- baseURL: https://console.leadfuze.com/api/v1
  baseurl_source: declared
  description: 'Create a pixel project per website, place its tracking code, and receive every identified visitor by API, webhook or a connected tool. ### Install Create a project for each website and place its `trac'
  name: LeadFuze Identity Resolution Pixel API
  slug: leadfuze-identity-resolution-pixel-api
- baseURL: https://console.leadfuze.com/api/v1
  baseurl_source: declared
  description: 'Deliver pixel leads straight to HubSpot, Pipedrive, Slack, email and the major email marketing tools. ### Destinations `{type}` is one of hubspot, pipedrive, slack, email, brevo, mailchimp, activecamp'
  name: LeadFuze Integrations API
  slug: leadfuze-integrations-api
- baseURL: https://console.leadfuze.com/api/v1
  baseurl_source: declared
  description: 'Find the people researching a topic across the internet. Search 42,000+ topics, run a scan, and download the people as a file. ### How a scan works 1. Find a topic with `GET /intent-data/search`. 2. R'
  name: LeadFuze Intent data API
  slug: leadfuze-intent-data-api
- baseURL: https://console.leadfuze.com/api/v1
  baseurl_source: declared
  description: 'Search 269M+ US profiles with the same filters as the LeadFuze app. Searching, counting and paging are free and show who matches and what contact details are on file. You spend a credit only when you '
  name: LeadFuze Lead database API
  slug: leadfuze-lead-database-api
- baseURL: https://console.leadfuze.com/api/v1
  baseurl_source: declared
  description: 'Confirm a number is real, see whether it is a mobile, and get it back in E.164 and local formats. ### Statuses `valid` numbers parse and are valid for their region. `risky` covers numbers that are onl'
  name: LeadFuze Phone validation API
  slug: leadfuze-phone-validation-api
artifact_total: 24
asyncapis:
- description: ''
  name: Leadfuze Webhooks
  slug: leadfuze-webhooks
common:
- group: other
  href: https://artifacts.apis.io/leadfuze/capabilities/leadfuze-capability-edges.yml
  title: LeadFuze Business Capability Map
  type: CapabilityMap
  url: capabilities/leadfuze-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/leadfuze/agentic-access/leadfuze-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/leadfuze-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/leadfuze/plans/leadfuze-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/leadfuze-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/leadfuze/rules/leadfuze-rules.yml
  title: ''
  type: Spectral
  url: rules/leadfuze-rules.yml
- group: design
  href: https://artifacts.apis.io/leadfuze/json-ld/leadfuze-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/leadfuze-context.jsonld
- group: design
  href: https://artifacts.apis.io/leadfuze/vocabulary/leadfuze-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/leadfuze-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/leadfuze/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/leadfuze/asyncapi/leadfuze-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/leadfuze-webhooks.yml
- group: design
  href: https://artifacts.apis.io/leadfuze/data-model/leadfuze-data-model.yml
  title: ''
  type: DataModel
  url: data-model/leadfuze-data-model.yml
- group: design
  href: https://artifacts.apis.io/leadfuze/conventions/leadfuze-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/leadfuze-conventions.yml
- group: design
  href: https://artifacts.apis.io/leadfuze/conventions/leadfuze-conventions.yml
  title: ''
  type: Conventions
  url: conventions/leadfuze-conventions.yml
- group: design
  href: https://artifacts.apis.io/leadfuze/errors/leadfuze-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/leadfuze-problem-types.yml
- group: design
  href: https://artifacts.apis.io/leadfuze/conformance/leadfuze-conformance.yml
  title: ''
  type: Conformance
  url: conformance/leadfuze-conformance.yml
- group: agent
  href: https://artifacts.apis.io/leadfuze/llms/leadfuze-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/leadfuze-llms.txt
- group: other
  href: https://artifacts.apis.io/leadfuze/hosts/leadfuze-hosts.yml
  title: ''
  type: Hosts
  url: hosts/leadfuze-hosts.yml
- group: other
  href: https://artifacts.apis.io/leadfuze/vendors/leadfuze-vendors.yml
  title: ''
  type: Vendors
  url: vendors/leadfuze-vendors.yml
- group: operate
  title: ''
  type: Support
  url: https://help.leadfuze.com/
- group: start
  title: ''
  type: Login
  url: https://console.leadfuze.com/login
- group: operate
  title: ''
  type: ChangeLog
  url: https://help.leadfuze.com/changelog
- group: start
  title: ''
  type: GettingStarted
  url: https://help.leadfuze.com/getting-started/create-a-leadfuze-account
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/leadfuze
- group: auth
  href: https://artifacts.apis.io/leadfuze/authentication/leadfuze-authentication.yml
  title: ''
  type: Authentication
  url: authentication/leadfuze-authentication.yml
- group: auth
  href: https://artifacts.apis.io/leadfuze/security/leadfuze-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/leadfuze-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://leadfuze.com/
- group: docs
  title: ''
  type: Documentation
  url: https://www.leadfuze.com/api-docs/
- group: docs
  title: ''
  type: APIReference
  url: https://www.leadfuze.com/api-docs/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.leadfuze.com/pricing/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.leadfuze.com/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.leadfuze.com/privacy/
- group: company
  title: ''
  type: Blog
  url: https://www.leadfuze.com/blog/
created: '2026-11-15'
description: LeadFuze provides a prospecting platform that offers access to a large database of business leads and intent data. Founded in 2014, it enables users to search millions of U.S. profiles, enrich leads, and identify companies researching specific topics. The service includes APIs for lead data, intent signals, and enrichment, targeting sales, marketing, and recruitment professionals.
image: https://www.leadfuze.com/wp-content/themes/leadfuze/assets/img/og/default.png
json_schemas:
- name: BulkJobStatus
  property_count: 3
  slug: leadfuze-bulk-job-status
- name: Criteria
  property_count: 5
  slug: leadfuze-criteria
- name: EmailVerification
  property_count: 3
  slug: leadfuze-email-verification
- name: EnrichmentResult
  property_count: 5
  slug: leadfuze-enrichment-result
- name: Export
  property_count: 9
  slug: leadfuze-export
- name: PhoneValidation
  property_count: 3
  slug: leadfuze-phone-validation
jsonld:
- class_count: 24
  name: Leadfuze Context
  property_count: 144
  slug: leadfuze-context
layout: provider
modified: '2026-11-15'
name: LeadFuze
nav: Providers
network: true
overview: 'LeadFuze publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 7 APIs, including Email verification API, Enrichment API, Identity Resolution Pixel API, and 4 more. Tagged areas include Lead Generation, Sales, Marketing, Data Enrichment, and B2B.


  The LeadFuze catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  LeadFuze''s developer surface includes support, changelog, getting-started guide, authentication, documentation, API reference, pricing, and 23 more developer resources.'
plans:
- name: LeadFuze Plans Pricing
  plan_count: 3
  slug: leadfuze-plans-pricing
random_paper: 8
rules:
- authorship: generated
  effective_rule_count: 103
  extends:
  - spectral:oas
  name: LeadFuze API Rules
  rule_count: 62
  severity_counts:
    error: 55
    hint: 0
    info: 2
    warn: 5
  slug: leadfuze-rules
score:
  band: developing
  composite: 53.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.54
      facet: regulatory
      mean: 15.1
      score: 18.7
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 53.79
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 53.63
  coverage:
    artifact_dirs: 28
    catalog_earned: 74.8
    catalog_earned_first_party: 12.0
    catalog_gap: 40.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 73.7
    developer_ergonomics: 48.3
    discoverability: 73.2
    operational_transparency: 26.2
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 53.6
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 7
    mcp: derived
    skills: derived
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
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/leadfuze/leadfuze-2026-12-08T224122.png
security:
- kind: authentication
  name: LeadFuze Authentication
  slug: leadfuze-authentication
  summary_line: apiKey/http · 2 schemes
- kind: domain-security
  name: LeadFuze Domain Security
  slug: leadfuze-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 4
skills:
- name: leadfuze-connect-and-push
  slug: leadfuze-connect-and-push
  url: https://artifacts.apis.io/leadfuze/skills/leadfuze-connect-and-push.md
- name: leadfuze-run-intent-scan-and-download
  slug: leadfuze-run-intent-scan-and-download
  url: https://artifacts.apis.io/leadfuze/skills/leadfuze-run-intent-scan-and-download.md
- name: leadfuze-search-and-export
  slug: leadfuze-search-and-export
  url: https://artifacts.apis.io/leadfuze/skills/leadfuze-search-and-export.md
- name: leadfuze-setup-identity-resolution-pixel-webhook
  slug: leadfuze-setup-identity-resolution-pixel-webhook
  url: https://artifacts.apis.io/leadfuze/skills/leadfuze-setup-identity-resolution-pixel-webhook.md
slug: leadfuze
tags:
- Lead Generation
- Sales
- Marketing
- Data Enrichment
- B2B
website: https://leadfuze.com/
---
