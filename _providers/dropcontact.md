---
access_model:
  confidence: high
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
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
    idempotency: false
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
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: true
    well_known_catalog: true
  schema_version: '0.2'
  score: 39.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 3
  human_in_the_loop: 0
  name: Dropcontact Agentic Access
  operation_count: 6
  slug: dropcontact-agentic-access
  summary_line: 6 operations · 3 acting
api_count: 1
apis:
- baseURL: https://api.dropcontact.com
  baseurl_source: declared
  description: The account API from Dropcontact — 1 operation(s) for account.
  name: Dropcontact Account API
  slug: dropcontact-account-api
- baseURL: https://api.dropcontact.com
  baseurl_source: declared
  description: The Enrich API from Dropcontact — 2 operation(s) for enrich.
  name: Dropcontact Enrich API
  slug: dropcontact-enrich-api
- baseURL: https://api.dropcontact.com
  baseurl_source: declared
  description: The Webhook API from Dropcontact — 1 operation(s) for webhook.
  name: Dropcontact Webhook API
  slug: dropcontact-webhook-api
artifact_total: 19
asyncapis:
- description: ''
  name: Dropcontact Webhooks
  slug: dropcontact-webhooks
common:
- group: other
  href: https://artifacts.apis.io/dropcontact/capabilities/dropcontact-capability-edges.yml
  title: Dropcontact Business Capability Map
  type: CapabilityMap
  url: capabilities/dropcontact-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/dropcontact/agentic-access/dropcontact-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/dropcontact-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/dropcontact/rate-limits/dropcontact-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/dropcontact-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/dropcontact/plans/dropcontact-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/dropcontact-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/dropcontact/rules/dropcontact-rules.yml
  title: ''
  type: Spectral
  url: rules/dropcontact-rules.yml
- group: design
  href: https://artifacts.apis.io/dropcontact/json-ld/dropcontact-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/dropcontact-context.jsonld
- group: design
  href: https://artifacts.apis.io/dropcontact/vocabulary/dropcontact-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/dropcontact-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/dropcontact/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/dropcontact/asyncapi/dropcontact-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/dropcontact-webhooks.yml
- group: design
  href: https://artifacts.apis.io/dropcontact/data-model/dropcontact-data-model.yml
  title: ''
  type: DataModel
  url: data-model/dropcontact-data-model.yml
- group: auth
  title: ''
  type: Security
  url: https://hackerone.com/dropcontact
- group: auth
  href: https://artifacts.apis.io/dropcontact/authentication/dropcontact-authentication.yml
  title: ''
  type: Authentication
  url: authentication/dropcontact-authentication.yml
- group: design
  href: https://artifacts.apis.io/dropcontact/errors/dropcontact-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/dropcontact-problem-types.yml
- group: design
  href: https://artifacts.apis.io/dropcontact/conformance/dropcontact-conformance.yml
  title: ''
  type: Conformance
  url: conformance/dropcontact-conformance.yml
- group: agent
  href: https://artifacts.apis.io/dropcontact/llms/dropcontact-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/dropcontact-llms.txt
- group: auth
  href: https://artifacts.apis.io/dropcontact/well-known/dropcontact-support-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/dropcontact-support-security.txt
- group: auth
  href: https://artifacts.apis.io/dropcontact/well-known/dropcontact-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/dropcontact-security.txt
- group: auth
  href: https://artifacts.apis.io/dropcontact/well-known/dropcontact-dropcontact-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/dropcontact-dropcontact-security.txt
- group: agent
  href: https://artifacts.apis.io/dropcontact/well-known/dropcontact-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/dropcontact-well-known.yml
- group: other
  href: https://artifacts.apis.io/dropcontact/hosts/dropcontact-hosts.yml
  title: ''
  type: Hosts
  url: hosts/dropcontact-hosts.yml
- group: other
  href: https://artifacts.apis.io/dropcontact/vendors/dropcontact-vendors.yml
  title: ''
  type: Vendors
  url: vendors/dropcontact-vendors.yml
- group: operate
  title: ''
  type: Roadmap
  url: https://www.dropcontact.com/roadmap
- group: start
  title: ''
  type: Login
  url: https://app.dropcontact.com/signin
- group: start
  title: ''
  type: DeveloperPortal
  url: https://api.dropcontact.com</code
- group: auth
  href: https://artifacts.apis.io/dropcontact/security/dropcontact-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/dropcontact-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/dropcontact/security/dropcontact-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/dropcontact-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://dropcontact.com/
- group: docs
  title: ''
  type: Documentation
  url: https://developer.dropcontact.com/
- group: docs
  title: ''
  type: APIReference
  url: https://developer.dropcontact.com/en/reference/
- group: start
  title: ''
  type: GettingStarted
  url: https://developer.dropcontact.com/en/quickstart/
- group: operate
  title: ''
  type: Support
  url: https://support.dropcontact.com/
- group: company
  title: ''
  type: Blog
  url: https://www.dropcontact.com/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://www.dropcontact.com/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.dropcontact.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.dropcontact.com/personal-data-charter
- group: operate
  title: ''
  type: StatusPage
  url: https://status.dropcontact.com/
created: '2026-11-15'
description: Dropcontact provides a GDPR‑compliant B2B email finder and enrichment platform. It automatically discovers, verifies, deduplicates and updates contact information, integrating with major CRMs and tools such as Salesforce, HubSpot, Pipedrive, Google Sheets, and Zapier. Users can upload CSV/XLS files or use the API to enrich large contact lists, benefiting from real‑time email verification and duplicate detection to improve outreach efficiency.
image: https://cdn.prod.website-files.com/63073e9401a9ddfe5147918e/63079162b9ad4474d2874a09_DropcontactOpenGraph.jpeg
json_schemas:
- name: EnrichRequest
  property_count: 4
  slug: dropcontact-enrich-request
- name: EnrichResultResponse
  property_count: 5
  slug: dropcontact-enrich-result-response
- name: ErrorResponse
  property_count: 3
  slug: dropcontact-error-response
- name: GetWebhookResponse
  property_count: 3
  slug: dropcontact-get-webhook-response
- name: PostAllResponse
  property_count: 6
  slug: dropcontact-post-all-response
- name: SetWebhookResponse
  property_count: 3
  slug: dropcontact-set-webhook-response
jsonld:
- class_count: 21
  name: Dropcontact Context
  property_count: 56
  slug: dropcontact-context
layout: provider
modified: '2026-11-15'
name: Dropcontact
nav: Providers
network: true
overview: 'Dropcontact publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 3 APIs: Account API, Enrich API, and Webhook API. Tagged areas include B2B, Email Finder, Data Enrichment, GDPR, and CRM Integration.


  The Dropcontact catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Dropcontact''s developer surface includes authentication, documentation, API reference, getting-started guide, support, engineering blog, pricing, and 29 more developer resources.'
plans:
- name: Dropcontact Plans Pricing
  plan_count: 3
  slug: dropcontact-plans-pricing
random_paper: 25
rate_limits:
- limit_count: 1
  name: Dropcontact Rate Limits
  slug: dropcontact-rate-limits
rules:
- authorship: generated
  effective_rule_count: 92
  extends:
  - spectral:oas
  name: Dropcontact API Rules
  rule_count: 51
  severity_counts:
    error: 48
    hint: 0
    info: 1
    warn: 2
  slug: dropcontact-rules
score:
  band: strong
  composite: 61.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.7
      facet: regulatory
      mean: 15.1
      score: 33.1
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 59.67
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 61.67
  coverage:
    artifact_dirs: 25
    catalog_earned: 82.8
    catalog_earned_first_party: 20.0
    catalog_gap: 32.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 74.4
    developer_ergonomics: 52.9
    discoverability: 83.9
    operational_transparency: 54.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 61.7
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 3
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 33.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Dropcontact Authentication
  slug: dropcontact-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Dropcontact Domain Security
  slug: dropcontact-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Dropcontact Vulnerability Disclosure
  slug: dropcontact-vulnerability-disclosure
  summary_line: Hackerone · security.txt · contact published
skill_count: 1
skills:
- name: dropcontact-enrich-batch
  slug: dropcontact-enrich-batch
  url: https://artifacts.apis.io/dropcontact/skills/dropcontact-enrich-batch.md
slug: dropcontact
tags:
- B2B
- Email Finder
- Data Enrichment
- GDPR
- CRM Integration
website: https://dropcontact.com/
---
