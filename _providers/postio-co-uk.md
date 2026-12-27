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
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 36.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Postio Agentic Access
  operation_count: 6
  slug: postio-co-uk-agentic-access
  summary_line: 6 operations
api_count: 1
apis:
- baseURL: https://api.postio.co.uk/v1
  baseurl_source: declared
  description: Postio are an official UK Royal Mail Address Data Provider. Lookups search against Royal Mail's Postcode Address File (PAF) and the British Forces Post Office (BFPO) database. Search drives single-lin
  name: Postio Address API
  slug: postio-co-uk-address-api
- baseURL: https://api.postio.co.uk/v1
  baseurl_source: declared
  description: 'Layered checks on an email address: RFC-compliant syntax parsing, typo correction against common domains, disposable / role / free-provider classification, and a live MX lookup with mailbox-level prob'
  name: Postio Email API
  slug: postio-co-uk-email-api
- baseURL: https://api.postio.co.uk/v1
  baseurl_source: declared
  description: Utilities that sit alongside the three validation groups — connection priming, health probes, and anything else that doesn't fit cleanly under address / email / phone.
  name: Postio Other API
  slug: postio-co-uk-other-api
- baseURL: https://api.postio.co.uk/v1
  baseurl_source: declared
  description: Validates and enriches international phone numbers. Numbers are parsed with libphonenumber inside the Worker (so invalid input is rejected in around a millisecond, before any external lookup), then va
  name: Postio Phone API
  slug: postio-co-uk-phone-api
artifact_total: 11
common:
- group: other
  href: https://artifacts.apis.io/postio-co-uk/capabilities/postio-co-uk-capability-edges.yml
  title: Postio Business Capability Map
  type: CapabilityMap
  url: capabilities/postio-co-uk-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/postio-co-uk/agentic-access/postio-co-uk-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/postio-co-uk-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/postio-co-uk/rate-limits/postio-co-uk-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/postio-co-uk-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/postio-co-uk/plans/postio-co-uk-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/postio-co-uk-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/postio-co-uk/rules/postio-co-uk-rules.yml
  title: ''
  type: Spectral
  url: rules/postio-co-uk-rules.yml
- group: design
  href: https://artifacts.apis.io/postio-co-uk/json-ld/postio-co-uk-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/postio-co-uk-context.jsonld
- group: design
  href: https://artifacts.apis.io/postio-co-uk/vocabulary/postio-co-uk-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/postio-co-uk-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/postio-co-uk/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/postio-co-uk/data-model/postio-co-uk-data-model.yml
  title: ''
  type: DataModel
  url: data-model/postio-co-uk-data-model.yml
- group: auth
  href: https://artifacts.apis.io/postio-co-uk/authentication/postio-co-uk-authentication.yml
  title: ''
  type: Authentication
  url: authentication/postio-co-uk-authentication.yml
- group: design
  href: https://artifacts.apis.io/postio-co-uk/errors/postio-co-uk-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/postio-co-uk-problem-types.yml
- group: design
  href: https://artifacts.apis.io/postio-co-uk/conformance/postio-co-uk-conformance.yml
  title: ''
  type: Conformance
  url: conformance/postio-co-uk-conformance.yml
- group: agent
  href: https://artifacts.apis.io/postio-co-uk/llms/postio-co-uk-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/postio-co-uk-llms.txt
- group: agent
  href: https://artifacts.apis.io/postio-co-uk/well-known/postio-co-uk-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/postio-co-uk-well-known.yml
- group: other
  href: https://artifacts.apis.io/postio-co-uk/hosts/postio-co-uk-hosts.yml
  title: ''
  type: Hosts
  url: hosts/postio-co-uk-hosts.yml
- group: other
  href: https://artifacts.apis.io/postio-co-uk/vendors/postio-co-uk-vendors.yml
  title: ''
  type: Vendors
  url: vendors/postio-co-uk-vendors.yml
- group: build
  href: https://artifacts.apis.io/postio-co-uk/packages/postio-co-uk-packages.yml
  title: ''
  type: SDKs
  url: packages/postio-co-uk-packages.yml
- group: build
  href: https://artifacts.apis.io/postio-co-uk/packages/postio-co-uk-packages.yml
  title: ''
  type: Packages
  url: packages/postio-co-uk-packages.yml
- group: start
  title: ''
  type: Login
  url: https://postio.co.uk/login
- group: auth
  href: https://artifacts.apis.io/postio-co-uk/security/postio-co-uk-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/postio-co-uk-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://postio.co.uk
- group: docs
  title: ''
  type: Documentation
  url: https://postio.co.uk/docs
- group: docs
  title: ''
  type: APIReference
  url: https://postio.co.uk/openapi.json
- group: commercial
  title: ''
  type: Pricing
  url: https://postio.co.uk/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://postio.co.uk/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://postio.co.uk/privacy
- group: operate
  title: ''
  type: Support
  url: https://postio.co.uk/contact
created: '2026-11-16'
description: Postio provides UK address lookup, email validation, and phone validation APIs. It offers a single REST endpoint per service, returning JSON over HTTPS. The service includes full Royal Mail PAF coverage, real‑time email syntax, MX and SMTP checks, disposable detection, and phone carrier lookup. Pricing is pay‑as‑you‑go with no monthly fees, and a free tier of 100 lookups. Documentation includes getting started guides, SDKs, and error handling. The platform is hosted on Cloudflare and AWS for low latency.
jsonld:
- class_count: 15
  name: Postio Co Uk Context
  property_count: 65
  slug: postio-co-uk-context
layout: provider
modified: '2026-11-16'
name: Postio
nav: Providers
network: true
overview: 'Postio publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 4 APIs, including Address API, Email API, Other API, and 1 more. Tagged areas include Company, United Kingdom, Address, Email, and Phone.


  The Postio catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Postio''s developer surface includes authentication, documentation, API reference, pricing, support, and 22 more developer resources.'
plans:
- name: Postio Plans Pricing
  plan_count: 3
  slug: postio-co-uk-plans-pricing
random_paper: 34
rate_limits:
- limit_count: 1
  name: Postio Rate Limits
  slug: postio-co-uk-rate-limits
rules:
- authorship: generated
  effective_rule_count: 100
  extends:
  - spectral:oas
  name: Postio API Rules
  rule_count: 59
  severity_counts:
    error: 56
    hint: 0
    info: 2
    warn: 1
  slug: postio-co-uk-rules
score:
  band: developing
  composite: 51.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.54
      facet: regulatory
      mean: 15.1
      score: 18.7
      weight: 0.15
    base: 50.47
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 51.01
  coverage:
    artifact_dirs: 23
    catalog_earned: 71.8
    catalog_earned_first_party: 20.0
    catalog_gap: 43.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 67.6
    developer_ergonomics: 45.8
    discoverability: 69.6
    operational_transparency: 19.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-kingdom
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - united-kingdom-ireland
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 51.0
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 4
    mcp: derived
    skills: unknown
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
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
security:
- kind: authentication
  name: Postio Authentication
  slug: postio-co-uk-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Postio Domain Security
  slug: postio-co-uk-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: postio-co-uk
tags:
- Company
- United Kingdom
- Address
- Email
- Phone
- Validation
website: https://postio.co.uk
---
