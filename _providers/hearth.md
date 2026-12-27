---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - security
  trial: false
  try_now: false
agent_readiness:
  band: human-only
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: false
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: false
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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 0.0
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Hearth provides a business‑management platform for residential home‑improvement contractors. Public documentation is available but no machine‑readable contract was found.
  name: Hearth API
  slug: hearth-api
artifact_total: 3
common:
- group: operate
  href: https://artifacts.apis.io/hearth/changelog/hearth-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/hearth-changelog.yml
- group: other
  href: https://artifacts.apis.io/hearth/hosts/hearth-hosts.yml
  title: ''
  type: Hosts
  url: hosts/hearth-hosts.yml
- group: other
  href: https://artifacts.apis.io/hearth/vendors/hearth-vendors.yml
  title: ''
  type: Vendors
  url: vendors/hearth-vendors.yml
- group: operate
  title: ''
  type: ChangeLog
  url: https://gethearth.com/whats-new/
- group: start
  title: ''
  type: GettingStarted
  url: https://help.gethearth.com/categories/getting-started-DMLnmidcdD
- group: docs
  title: ''
  type: Documentation
  url: https://help.gethearth.com/
- group: company
  title: ''
  type: Website
  url: https://gethearth.com
- group: commercial
  title: ''
  type: Pricing
  url: https://gethearth.com/pricing/
- group: company
  title: ''
  type: Blog
  url: https://gethearth.com/blog/
- group: operate
  title: ''
  type: Support
  url: https://help.gethearth.com
- group: commercial
  title: ''
  type: TermsOfService
  url: https://gethearth.com/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://gethearth.com/privacy-policy/
- group: start
  title: ''
  type: SignUp
  url: https://gethearth.com/signup
- group: start
  title: ''
  type: Login
  url: https://app.gethearth.com/login
- group: auth
  title: ''
  type: Security
  url: https://gethearth.com/security-disclosure/
- group: auth
  href: https://artifacts.apis.io/hearth/security/hearth-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/hearth-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/hearth/security/hearth-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/hearth-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/hearth/terms/hearth-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/hearth-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/hearth/privacy/hearth-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/hearth-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/hearth/eligibility/hearth-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/hearth-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/hearth/ai-preferences/hearth-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/hearth-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/hearth/data-license/hearth-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/hearth-data-license.yml
coverage:
  checked: '2026-12-12'
  detail: No OpenAPI, GraphQL, AsyncAPI, gRPC, or WSDL contract could be retrieved; only a GraphQL endpoint returned 404.
  evidence:
  - status: 404
    url: https://api.gethearth.com/graphql
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-07-17'
description: Hearth is a business-management platform for residential home-improvement contractors and trades professionals. It bundles customer financing (a marketplace of 18+ lenders with $0 dealer fees), quotes and estimates, digital contracts and e-signature, invoicing and payments, client management, and scheduling, together with Harper, a 24/7 AI receptionist that answers calls, handles follow-ups, and creates social content. Hearth serves 16+ residential contracting verticals including roofing, HVAC, plumbing, landscaping, fencing, and flooring, and is backed by 8vc.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/hearth.png
layout: provider
modified: '2026-07-19'
name: Hearth
nav: Providers
network: true
overview: 'Hearth is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Contractors, Home Improvement, Financing, and Payments.


  Hearth''s developer surface includes changelog, getting-started guide, documentation, pricing, engineering blog, support, signup flow, and 15 more developer resources.'
random_paper: 36
score:
  band: emerging
  composite: 25.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.0
      facet: regulatory
      mean: 19.5
      score: 19.5
      weight: 0.15
    base: 25.32
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 25.32
  coverage:
    artifact_dirs: 21
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.1
  facets:
    access_clarity: 51.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 27.9
    discoverability: 64.3
    operational_transparency: 23.8
  previous_composite: 25.2
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 19.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/hearth/hearth-2026-07-25T220903.png
security:
- kind: domain-security
  name: Hearth Domain Security
  slug: hearth-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: vulnerability-disclosure
  name: Hearth Vulnerability Disclosure
  slug: hearth-vulnerability-disclosure
  summary_line: no policy recorded
slug: hearth
tags:
- Company
- Contractors
- Home Improvement
- Financing
- Payments
- Invoicing
- Scheduling
- Field Service Management
- AI Assistant
- Software-as-a-Service
website: https://gethearth.com
---
