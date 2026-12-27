---
access_model:
  confidence: high
  label: Free
  onboarding: unknown
  pricing: free
  public: false
  source:
  - plans
  - probe
  trial: false
  try_now: true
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
    error_semantics: documented
    event_surface_described: verified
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 24.6
  scored_at: '2026-12-26'
api_count: 9
apis:
- description: 'Person enrichment from an email address, plus the Combined lookup that returns the person and their company in one response. Endpoints: /v2/people/find, /v2/combined/find. Verified live 2026-08-13 (HT'
  name: Clearbit Person Enrichment API
  slug: enrichment
- description: 'Company enrichment from a domain, and the Name to Domain lookup that resolves a company name to its primary domain. Endpoints: /v2/companies/find, /v1/domains/find. Verified live 2026-08-13 (HTTP 401 '
  name: Clearbit Company Enrichment API
  slug: company-enrichment
- description: The same enrichment contract served from a streaming host that holds the connection open for up to 60 seconds so a queued (202) lookup resolves in-band. The provider warns it "leads to slow Enrichment
  name: Clearbit Streaming Enrichment API
  slug: enrichment-streaming
- description: De-anonymizes website visitors by IP address, returning company firmographics for B2B traffic. Endpoint /v1/companies/find?ip=. Verified live 2026-08-13 (HTTP 401 auth_required). Explicitly excluded f
  name: Clearbit Reveal API
  slug: reveal
- description: Search for people matching firmographic and persona filters. Endpoint /v1/people/search. Verified live 2026-08-13 (HTTP 401 auth_required, x-api-version 2018-11-16, x-ratelimit-* headers present). Sup
  name: Clearbit Prospector API
  slug: prospector
- description: Search Clearbit's company database with a structured query to build target-market lists. Endpoint /v1/companies/search. Verified live 2026-08-13 (HTTP 401 auth_required). No published rate limit and n
  name: Clearbit Discovery API
  slug: discovery
- description: Scores an email address for fraud and abuse risk. Endpoint /v1/calculate?email=. Verified live 2026-08-13 (HTTP 401 auth_required, x-api-version 2016-05-03 — the oldest dated version on the estate). D
  name: Clearbit Risk API
  slug: risk
- description: 'Free, unauthenticated company autocomplete: returns candidate companies (name, domain, logo) for a name fragment. Endpoint /v1/companies/suggest?query=. The only Clearbit endpoint that answers an anon'
  name: Clearbit Autocomplete API
  slug: name-to-domain
- description: 'RETIRED 2025-12-08. The free Logo API returned a company logo image for a domain with no authentication. Announced 2025-02-13, moved to 2025-12-01, then final on 2025-12-08 after a deliberate 24-hour '
  name: Clearbit Logo API (retired)
  slug: logo
artifact_total: 17
asyncapis:
- description: ''
  name: Clearbit Webhooks
  slug: clearbit-webhooks
common:
- group: company
  title: ''
  type: Website
  url: https://clearbit.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://dashboard.clearbit.com/docs
- group: docs
  title: ''
  type: Documentation
  url: https://help.clearbit.com/
- group: docs
  title: ''
  type: APIReference
  url: https://clearbit.com/attributes
- group: operate
  title: ''
  type: Support
  url: https://help.clearbit.com/
- group: company
  title: ''
  type: Blog
  url: https://clearbit-blog.ghost.io/rss/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/clearbit
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/clearbit
- group: commercial
  title: ''
  type: Pricing
  url: https://clearbit.com/pricing
- group: start
  title: ''
  type: Login
  url: https://clearbit.com/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://clearbit.com/legal
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://clearbit.com/privacy-policy
- group: auth
  title: ''
  type: Compliance
  url: https://clearbit.com/trust#compliance
- group: auth
  href: https://artifacts.apis.io/clearbit/security/clearbit-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/clearbit-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/clearbit/security/clearbit-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/clearbit-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/clearbit/security/clearbit-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/clearbit-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/clearbit/security/clearbit-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/clearbit-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/clearbit/authentication/clearbit-authentication.yml
  title: ''
  type: Authentication
  url: authentication/clearbit-authentication.yml
- group: design
  href: https://artifacts.apis.io/clearbit/conventions/clearbit-conventions.yml
  title: ''
  type: Conventions
  url: conventions/clearbit-conventions.yml
- group: design
  href: https://artifacts.apis.io/clearbit/errors/clearbit-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/clearbit-problem-types.yml
- group: design
  href: https://artifacts.apis.io/clearbit/data-model/clearbit-data-model.yml
  title: ''
  type: DataModel
  url: data-model/clearbit-data-model.yml
- group: design
  href: https://artifacts.apis.io/clearbit/conformance/clearbit-conformance.yml
  title: ''
  type: Conformance
  url: conformance/clearbit-conformance.yml
- group: design
  href: https://artifacts.apis.io/clearbit/lifecycle/clearbit-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/clearbit-lifecycle.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.clearbit.com/
- group: operate
  title: ''
  type: Deprecation
  url: https://clearbit.com/changelog
- group: operate
  href: https://artifacts.apis.io/clearbit/changelog/clearbit-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/clearbit-changelog.yml
- group: design
  href: https://artifacts.apis.io/clearbit/asyncapi/clearbit-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/clearbit-webhooks.yml
- group: build
  href: https://artifacts.apis.io/clearbit/packages/clearbit-packages.yml
  title: ''
  type: Packages
  url: packages/clearbit-packages.yml
- group: build
  href: https://artifacts.apis.io/clearbit/packages/clearbit-packages.yml
  title: ''
  type: SDKs
  url: packages/clearbit-packages.yml
- group: design
  href: https://artifacts.apis.io/clearbit/components/clearbit-components.yml
  title: ''
  type: Components
  url: components/clearbit-components.yml
- group: agent
  href: https://artifacts.apis.io/clearbit/llms/clearbit-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/clearbit-llms.txt
- group: commercial
  href: https://artifacts.apis.io/clearbit/plans/clearbit-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/clearbit-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/clearbit/rate-limits/clearbit-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/clearbit-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/clearbit/finops/clearbit-finops.yml
  title: ''
  type: FinOps
  url: finops/clearbit-finops.yml
- group: commercial
  href: https://artifacts.apis.io/clearbit/terms/clearbit-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/clearbit-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/clearbit/privacy/clearbit-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/clearbit-privacy-policy.yml
- group: operate
  href: https://artifacts.apis.io/clearbit/deprecation/clearbit-deprecation-policy.yml
  title: ''
  type: DeprecationSchedule
  url: deprecation/clearbit-deprecation-policy.yml
- group: other
  href: https://artifacts.apis.io/clearbit/compliance/clearbit-compliance.yml
  title: ''
  type: Attestations
  url: compliance/clearbit-compliance.yml
- group: other
  href: https://artifacts.apis.io/clearbit/eligibility/clearbit-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/clearbit-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/clearbit/data-license/clearbit-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/clearbit-data-license.yml
created: '2026-05-08'
description: Clearbit is a B2B marketing and sales intelligence platform whose REST APIs resolve an email address to a person, a domain to a company, and an IP address to the business behind it, returning firmographic, technographic and persona data across a documented 100+ company and 60+ person attributes classified against GICS, SIC and NAICS. HubSpot acquired Clearbit in December 2023 and sells the capability as HubSpot Breeze Intelligence. The legacy Clearbit APIs (Enrichment, Streaming, Reveal, Prospector, Discovery, Risk, Name-to-Domain, Autocomplete) remain live and answer on their production hosts, but the provider is in publicly dated wind-down — new API keys have not been issued since 2023, free accounts were sunset 2025-04-30, and the free Logo API was sunset 2025-12-08 and its host no longer resolves. Only the free Autocomplete API is callable without a credential.
finops:
- has_sources: true
  method: derived
  name: Clearbit (HubSpot Breeze Intelligence) Finops
  primary_unit: ''
  service_category: ''
  slug: clearbit-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/clearbit.png
layout: provider
modified: '2026-08-13'
name: Clearbit (HubSpot Breeze Intelligence)
nav: Providers
network: true
overview: 'Clearbit (HubSpot Breeze Intelligence) is listed with 9 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Sales Intelligence, B2B, Data Enrichment, Reveal, and HubSpot.


  The Clearbit (HubSpot Breeze Intelligence) catalog on APIs.io includes 1 event-driven AsyncAPI specification.


  Clearbit (HubSpot Breeze Intelligence)''s developer surface includes documentation, API reference, support, engineering blog, pricing, authentication, changelog, and 33 more developer resources.'
plans:
- name: Clearbit (HubSpot Breeze Intelligence) Plans Pricing
  plan_count: 1
  slug: clearbit-plans-pricing
random_paper: 38
rate_limits:
- limit_count: 9
  name: Clearbit (HubSpot Breeze Intelligence) Rate Limits
  slug: clearbit-rate-limits
score:
  band: strong
  composite: 59.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.4
      facet: regulatory
      mean: 15.1
      score: 37.8
      weight: 0.15
    base: 56.04
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 59.44
  coverage:
    artifact_dirs: 31
    catalog_earned: 60.0
    catalog_earned_first_party: 20.0
    catalog_gap: 55.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 83.0
    contract_governance: 4.5
    contract_quality: 39.0
    developer_ergonomics: 51.2
    discoverability: 71.4
    operational_transparency: 90.5
  previous_composite: 59.4
  provenance:
    conformance: derived
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 37.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/clearbit/clearbit-2026-06-20T174455.png
security:
- kind: authentication
  name: Clearbit (HubSpot Breeze Intelligence) Authentication
  slug: clearbit-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Clearbit (HubSpot Breeze Intelligence) Domain Security
  slug: clearbit-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Clearbit (HubSpot Breeze Intelligence) Vulnerability Disclosure
  slug: clearbit-vulnerability-disclosure
  summary_line: Hackerone
- kind: trust-center
  name: Clearbit (HubSpot Breeze Intelligence) Trust Center
  slug: clearbit-trust-center
  summary_line: trust center published
slug: clearbit
tags:
- Sales Intelligence
- B2B
- Data Enrichment
- Reveal
- HubSpot
- Marketing
- Data
- Firmographics
- Lead Enrichment
- Company Data
website: https://clearbit.com/
---
