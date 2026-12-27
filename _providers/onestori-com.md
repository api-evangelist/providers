---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Paid · Self-serve signup
  onboarding: self-serve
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
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: derived
    event_surface_described: verified
    idempotency: false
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 41.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 16
  human_in_the_loop: 0
  name: Stori Agentic Access
  operation_count: 31
  slug: onestori-com-agentic-access
  summary_line: 31 operations · 16 acting
api_count: 1
apis:
- baseURL: https://onestori.com
  baseurl_source: declared
  description: AI content generation
  name: Stori AI API
  slug: onestori-com-ai-api
- baseURL: https://onestori.com
  baseurl_source: declared
  description: Subscription and payment endpoints
  name: Stori Billing API
  slug: onestori-com-billing-api
- baseURL: https://onestori.com
  baseurl_source: declared
  description: Gmail/Outlook email integration
  name: Stori Email API
  slug: onestori-com-email-api
- baseURL: https://onestori.com
  baseurl_source: declared
  description: Job tracking and preferences
  name: Stori Jobs API
  slug: onestori-com-jobs-api
- baseURL: https://onestori.com
  baseurl_source: declared
  description: API-key authenticated, company-scoped partner endpoints. Stori gathers, organizes, and cross-validates candidate information to help employers make more informed decisions.
  name: Stori Partner API v1 API
  slug: onestori-com-partner-api-v1-api
- baseURL: https://onestori.com
  baseurl_source: declared
  description: Profile management endpoints
  name: Stori Profile API
  slug: onestori-com-profile-api
- baseURL: https://onestori.com
  baseurl_source: declared
  description: PDL sourcing and contact management
  name: Stori Recruiter API
  slug: onestori-com-recruiter-api
- baseURL: https://onestori.com
  baseurl_source: declared
  description: Behavioral trait assessment
  name: Stori Traits API
  slug: onestori-com-traits-api
- baseURL: https://onestori.com
  baseurl_source: declared
  description: Video upload and management
  name: Stori Video API
  slug: onestori-com-video-api
- baseURL: https://onestori.com
  baseurl_source: declared
  description: External webhook handlers
  name: Stori Webhooks API
  slug: onestori-com-webhooks-api
artifact_total: 18
asyncapis:
- description: ''
  name: Onestori Com Webhooks
  slug: onestori-com-webhooks
common:
- group: other
  href: https://artifacts.apis.io/onestori-com/capabilities/onestori-com-capability-edges.yml
  title: Stori Business Capability Map
  type: CapabilityMap
  url: capabilities/onestori-com-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/onestori-com/agentic-access/onestori-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/onestori-com-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/onestori-com/plans/onestori-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/onestori-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/onestori-com/rules/onestori-com-rules.yml
  title: ''
  type: Spectral
  url: rules/onestori-com-rules.yml
- group: design
  href: https://artifacts.apis.io/onestori-com/json-ld/onestori-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/onestori-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/onestori-com/vocabulary/onestori-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/onestori-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/onestori-com/asyncapi/onestori-com-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/onestori-com-webhooks.yml
- group: design
  href: https://artifacts.apis.io/onestori-com/data-model/onestori-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/onestori-com-data-model.yml
- group: auth
  href: https://artifacts.apis.io/onestori-com/authentication/onestori-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/onestori-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/onestori-com/errors/onestori-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/onestori-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/onestori-com/conformance/onestori-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/onestori-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/onestori-com/llms/onestori-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/onestori-com-llms.txt
- group: auth
  href: https://artifacts.apis.io/onestori-com/well-known/onestori-com-www-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/onestori-com-www-security.txt
- group: auth
  href: https://artifacts.apis.io/onestori-com/well-known/onestori-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/onestori-com-security.txt
- group: agent
  href: https://artifacts.apis.io/onestori-com/well-known/onestori-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/onestori-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/onestori-com/hosts/onestori-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/onestori-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/onestori-com/vendors/onestori-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/onestori-com-vendors.yml
- group: auth
  title: ''
  type: Security
  url: https://www.onestori.com/security
- group: start
  title: ''
  type: Login
  url: https://www.onestori.com/sign-in
- group: docs
  title: ''
  type: Documentation
  url: https://www.onestori.com/docs/clients/team
- group: docs
  title: ''
  type: APIReference
  url: https://www.onestori.com/llms.txt
- group: auth
  href: https://artifacts.apis.io/onestori-com/security/onestori-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/onestori-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/onestori-com/security/onestori-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/onestori-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.onestori.com/
- group: start
  title: ''
  type: GettingStarted
  url: https://www.onestori.com/app/get-started
- group: operate
  title: ''
  type: Support
  url: https://www.onestori.com/contact
- group: company
  title: ''
  type: Blog
  url: https://www.onestori.com/stories
- group: commercial
  title: ''
  type: Pricing
  url: https://www.onestori.com/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.onestori.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.onestori.com/privacy-policy
created: '2026-11-19'
description: Stori provides hiring and candidate intelligence solutions, offering a patent‑pending candidate‑owned interview platform that enhances talent discovery and assessment. Their AI‑driven stack includes job ads, sourcing, interview intelligence, and assessment tools, aiming to replace traditional resumes with richer candidate narratives. The company serves both companies and candidates with integrated workflows, pricing plans, and compliance features.
image: https://www.onestori.com/images/og-default.png
jsonld:
- class_count: 3
  name: Onestori Com Context
  property_count: 5
  slug: onestori-com-context
layout: provider
modified: '2026-11-19'
name: Stori
nav: Providers
network: true
overview: 'Stori publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 10 APIs, including AI API, Billing API, Email API, and 7 more. Tagged areas include Company, Hiring, Artificial Intelligence, Candidate Intelligence, and Recruiting.


  The Stori catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Stori''s developer surface includes authentication, documentation, API reference, getting-started guide, support, engineering blog, pricing, and 23 more developer resources.'
plans:
- name: Stori Plans Pricing
  plan_count: 1
  slug: onestori-com-plans-pricing
random_paper: 7
rules:
- authorship: generated
  effective_rule_count: 97
  extends:
  - spectral:oas
  name: Stori API Rules
  rule_count: 56
  severity_counts:
    error: 49
    hint: 0
    info: 1
    warn: 6
  slug: onestori-com-rules
score:
  band: developing
  composite: 51.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.21
      facet: regulatory
      mean: 15.1
      score: 29.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 49.5
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 51.0
  coverage:
    artifact_dirs: 23
    catalog_earned: 55.8
    catalog_earned_first_party: 8.0
    catalog_gap: 59.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 53.2
    contract_governance: 35.6
    contract_quality: 58.9
    developer_ergonomics: 46.5
    discoverability: 83.9
    operational_transparency: 16.7
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 51.0
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 10
    mcp: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    - jurisdiction: US
      standard: ccpa
    jurisdictions_satisfied: 2
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 29.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Stori Authentication
  slug: onestori-com-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Stori Domain Security
  slug: onestori-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Stori Vulnerability Disclosure
  slug: onestori-com-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: onestori-com
tags:
- Company
- Hiring
- Artificial Intelligence
- Candidate Intelligence
- Recruiting
website: https://www.onestori.com/
---
