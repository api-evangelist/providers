---
access_model:
  confidence: high
  label: Self-serve signup with 14-day free trial; API access is sales-gated
  onboarding: self-serve
  pricing: paid
  public: false
  source:
  - https://www.evercontact.com/pricing.html
  - https://www.evercontact.com/api.html
  - authentication
  trial: true
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: verified
    idempotency: documented
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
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
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 25.0
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: REST API that extracts structured contact data from email signature text (parse), completes a known contact with verified details (enrich), retrieves canonical deduplicated person records, registers w
  name: Evercontact API
  slug: evercontact-api
artifact_total: 8
asyncapis:
- description: ''
  name: Evercontact Webhooks
  slug: evercontact-webhooks
common:
- group: company
  title: ''
  type: BlogRSS
  url: https://blog.evercontact.com/feed/
- group: company
  title: ''
  type: Website
  url: https://www.evercontact.com
- group: start
  title: ''
  type: DeveloperPortal
  url: https://www.evercontact.com/api.html
- group: docs
  title: ''
  type: Documentation
  url: https://www.evercontact.com/api.html
- group: docs
  title: ''
  type: APIReference
  url: https://www.evercontact.com/api.html
- group: other
  title: ''
  type: HowItWorks
  url: https://www.evercontact.com/how-it-works.html
- group: commercial
  title: ''
  type: Pricing
  url: https://www.evercontact.com/pricing.html
- group: start
  title: ''
  type: SignUp
  url: https://www.evercontact.com/pricing.html
- group: company
  title: ''
  type: Blog
  url: https://blog.evercontact.com
- group: operate
  title: ''
  type: Support
  url: https://www.evercontact.com/contact.html
- group: operate
  title: ''
  type: StatusPage
  url: https://status.evercontact.com
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.evercontact.com/terms.html
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.evercontact.com/privacy.html
- group: auth
  title: ''
  type: Security
  url: https://www.evercontact.com/security.html
- group: auth
  title: ''
  type: Compliance
  url: https://www.evercontact.com/dpa-compliance.html
- group: auth
  href: https://artifacts.apis.io/evercontact/authentication/evercontact-authentication.yml
  title: ''
  type: Authentication
  url: authentication/evercontact-authentication.yml
- group: design
  href: https://artifacts.apis.io/evercontact/conventions/evercontact-conventions.yml
  title: ''
  type: Conventions
  url: conventions/evercontact-conventions.yml
- group: design
  href: https://artifacts.apis.io/evercontact/conventions/evercontact-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/evercontact-conventions.yml
- group: design
  href: https://artifacts.apis.io/evercontact/asyncapi/evercontact-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/evercontact-webhooks.yml
- group: agent
  href: https://artifacts.apis.io/evercontact/mcp/evercontact-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/evercontact-mcp.yml
- group: design
  href: https://artifacts.apis.io/evercontact/lifecycle/evercontact-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/evercontact-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/evercontact/conformance/evercontact-conformance.yml
  title: ''
  type: Conformance
  url: conformance/evercontact-conformance.yml
- group: auth
  href: https://artifacts.apis.io/evercontact/security/evercontact-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/evercontact-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/evercontact/llms/evercontact-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/evercontact-llms.txt
- group: start
  href: https://artifacts.apis.io/evercontact/sandbox/evercontact-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/evercontact-sandbox.yml
- group: commercial
  href: https://artifacts.apis.io/evercontact/plans/evercontact-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/evercontact-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/evercontact/rate-limits/evercontact-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/evercontact-rate-limits.yml
- group: build
  href: https://artifacts.apis.io/evercontact/packages/evercontact-packages.yml
  title: ''
  type: Packages
  url: packages/evercontact-packages.yml
- group: design
  href: https://artifacts.apis.io/evercontact/data-model/evercontact-data-model.yml
  title: ''
  type: DataModel
  url: data-model/evercontact-data-model.yml
- group: commercial
  href: https://artifacts.apis.io/evercontact/terms/evercontact-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/evercontact-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/evercontact/privacy/evercontact-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/evercontact-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/evercontact/compliance/evercontact-compliance.yml
  title: ''
  type: Attestations
  url: compliance/evercontact-compliance.yml
- group: other
  href: https://artifacts.apis.io/evercontact/eligibility/evercontact-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/evercontact-eligibility.yml
created: '2026-07-17'
description: Evercontact is an AI-powered contact intelligence platform that automatically extracts, enriches, and syncs contact data from email signatures across Google Workspace and Microsoft 365. A multilingual model parses names, titles, phone numbers, and postal addresses from the signature block of every email in 30+ languages, deduplicates and enriches the resulting person records, and continuously syndicates clean contacts to CRMs (Salesforce, HubSpot, Pipedrive, Zoho, Microsoft Dynamics, Attio) and address books. Evercontact also exposes a REST API (parse, enrich, contacts, webhooks, events) and a webhook event stream for custom integrations, with SOC 2 Type II, Google CASA Tier 2, and GDPR compliance.
finops:
- has_sources: true
  method: derived
  name: Evercontact Finops
  primary_unit: subscription
  service_category: ''
  slug: evercontact-finops
  template: false
image: https://www.evercontact.com/assets/favicon-32x32.png
layout: provider
modified: '2026-10-06'
name: Evercontact
nav: Providers
network: true
overview: 'Evercontact is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Contact Management, Contact Data, Data Enrichment, and Email.


  The Evercontact catalog on APIs.io includes 1 event-driven AsyncAPI specification.


  Evercontact''s developer surface includes documentation, API reference, pricing, signup flow, engineering blog, support, authentication, and 26 more developer resources.'
plans:
- name: Evercontact Plans Pricing
  plan_count: 6
  slug: evercontact-plans-pricing
- name: Evercontact Price Estimates
  plan_count: 0
  slug: evercontact-price-estimates
random_paper: 22
rate_limits:
- limit_count: 3
  name: Evercontact Rate Limits
  slug: evercontact-rate-limits
score:
  band: strong
  composite: 58.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.24
      facet: regulatory
      mean: 15.1
      score: 30.0
      weight: 0.15
    base: 56.41
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 58.64
  coverage:
    artifact_dirs: 27
    catalog_earned: 64.0
    catalog_earned_first_party: 24.0
    catalog_gap: 51.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 89.4
    contract_governance: 18.2
    contract_quality: 44.2
    developer_ergonomics: 51.2
    discoverability: 73.2
    operational_transparency: 59.5
  previous_composite: 58.6
  provenance:
    conformance: first-party
    mcp: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 30.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/evercontact/evercontact-2026-07-25T213720.png
security:
- kind: authentication
  name: Evercontact Authentication
  slug: evercontact-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Evercontact Domain Security
  slug: evercontact-domain-security
  summary_line: TLSv1.3 · DMARC
slug: evercontact
tags:
- Company
- Contact Management
- Contact Data
- Data Enrichment
- Email
- Signature Parsing
- Data Extraction
- CRM
website: https://www.evercontact.com
---
