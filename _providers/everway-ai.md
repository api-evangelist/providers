---
access_model:
  confidence: low
  gated: none
  gated_source:
  - onboarding
  label: Open access
  onboarding: open
  pricing: unknown
  public: true
  source:
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: false
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 17.3
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Programmatic access to Everway's travel itinerary management API. Allows retrieval and management of forwarded booking data, itinerary generation, and AI assistance features.
  name: Everway API
  slug: everway-api
artifact_total: 4
common:
- group: agent
  href: https://artifacts.apis.io/everway-ai/llms/everway-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/everway-ai-llms.txt
- group: agent
  href: https://artifacts.apis.io/everway-ai/well-known/everway-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/everway-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/everway-ai/hosts/everway-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/everway-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/everway-ai/vendors/everway-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/everway-ai-vendors.yml
- group: auth
  title: ''
  type: Security
  url: https://everway.ai/security
- group: auth
  href: https://artifacts.apis.io/everway-ai/security/everway-ai-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/everway-ai-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/everway-ai/security/everway-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/everway-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://everway.ai/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://everway.ai/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://everway.ai/terms
- group: commercial
  title: ''
  type: Pricing
  url: https://everway.ai/pricing
- group: start
  title: ''
  type: GettingStarted
  url: https://everway.ai/how-it-works
- group: start
  title: ''
  type: SignUp
  url: https://everway.ai/sign-in
- group: commercial
  href: https://artifacts.apis.io/everway-ai/terms/everway-ai-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/everway-ai-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/everway-ai/privacy/everway-ai-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/everway-ai-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/everway-ai/eligibility/everway-ai-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/everway-ai-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/everway-ai/ai-preferences/everway-ai-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/everway-ai-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/everway-ai/data-license/everway-ai-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/everway-ai-data-license.yml
coverage:
  checked: '2026-11-07'
  detail: GraphQL endpoint https://everway.ai/api/graphql returns 401 Unauthorized, indicating API access requires authentication.
  evidence:
  - status: 401
    url: https://everway.ai/api/graphql
  reason: auth-required
  state: gated
created: '2026-11-07'
description: Everway consolidates all your travel bookings into a single, clear itinerary. By forwarding confirmation emails, PDFs, or screenshots to a private Everway address, users receive day‑by‑day itineraries with maps, checklists, group sharing, offline access, and cost calculations. Everway Pro adds unlimited trips, price‑watch alerts, and AI assistants for smarter travel planning.
image: https://everway.ai/icon.svg
layout: provider
modified: '2026-11-07'
name: Everway
nav: Providers
network: true
overview: 'Everway is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Travel, Trip Management, Email Forwarding, Itinerary, and AI Assistant.


  Everway''s developer surface includes pricing, getting-started guide, signup flow, and 15 more developer resources.'
random_paper: 18
score:
  band: emerging
  composite: 22.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.26
      facet: regulatory
      mean: 17.9
      score: 26.3
      weight: 0.15
    base: 21.1
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 22.36
  coverage:
    artifact_dirs: 23
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 11.6
    discoverability: 73.2
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 22.4
  provenance:
    conformance: unknown
    mcp: derived
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 26.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Everway Authentication
  slug: everway-ai-authentication
  summary_line: 0 schemes
- kind: domain-security
  name: Everway Domain Security
  slug: everway-ai-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Everway Vulnerability Disclosure
  slug: everway-ai-vulnerability-disclosure
  summary_line: no policy recorded
slug: everway-ai
tags:
- Travel
- Trip Management
- Email Forwarding
- Itinerary
- AI Assistant
website: https://everway.ai/
---
