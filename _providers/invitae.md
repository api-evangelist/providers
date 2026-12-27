---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - rate-limits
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 2.5
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 3
common:
- group: auth
  href: https://artifacts.apis.io/invitae/security/invitae-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/invitae-domain-security.yml
- group: build
  href: https://artifacts.apis.io/invitae/packages/invitae-packages.yml
  title: ''
  type: Packages
  url: packages/invitae-packages.yml
- group: design
  href: https://artifacts.apis.io/invitae/conformance/invitae-conformance.yml
  title: ''
  type: Conformance
  url: conformance/invitae-conformance.yml
- group: auth
  title: CLIA certified, CAP accredited clinical laboratory
  type: Compliance
  url: https://www.invitae.com/us/provider-faqs/tech-and-quality
- group: design
  href: https://artifacts.apis.io/invitae/lifecycle/invitae-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/invitae-lifecycle.yml
- group: commercial
  href: https://artifacts.apis.io/invitae/plans/invitae-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/invitae-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/invitae/rate-limits/invitae-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/invitae-rate-limits.yml
- group: agent
  href: https://artifacts.apis.io/invitae/llms/invitae-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/invitae-llms.txt
- group: company
  title: ''
  type: Website
  url: https://www.invitae.com/
- group: other
  title: Clinician test-ordering portal (not a developer portal)
  type: Products
  url: https://www.invitae.com/us/providers
- group: operate
  title: ''
  type: Support
  url: https://www.invitae.com/us/provider-faqs
- group: company
  title: ''
  type: Blog
  url: https://blog.invitae.com/
- group: company
  title: ''
  type: BlogRSS
  url: https://blog.invitae.com/feed
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/invitae
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.invitae.com/us/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.invitae.com/us/terms-of-use
- group: commercial
  href: https://artifacts.apis.io/invitae/terms/invitae-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/invitae-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/invitae/privacy/invitae-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/invitae-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/invitae/compliance/invitae-compliance.yml
  title: ''
  type: Attestations
  url: compliance/invitae-compliance.yml
- group: other
  href: https://artifacts.apis.io/invitae/eligibility/invitae-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/invitae-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/invitae/data-license/invitae-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/invitae-data-license.yml
coverage:
  checked: '2026-08-15'
  detail: Invitae ships genetic testing as a clinician-ordered laboratory service with no programmatic product of any kind — its one API-shaped host, api.invitae.com, is a private backend that answers a blanket nginx 403 on every path including the root, and the live site markets no API, no partner integration programme and no "request API access" form to gate one behind.
  evidence:
  - status: 403
    url: https://api.invitae.com/openapi.json
  - status: 404
    url: https://www.invitae.com/developers
  - status: 404
    url: https://www.invitae.com/llms.txt
  - status: 404
    url: https://www.invitae.com/.well-known/agent-card.json
  reason: no-developer-program
  state: none
created: '2026-07-24'
description: 'Invitae — operated as Labcorp Invitae / Labcorp Genetics since Labcorp acquired select Invitae assets out of the company''s 2024 Chapter 11 — is a United States medical genetics and healthcare-technology company providing clinical-grade hereditary and somatic genetic testing across oncology, women''s health, cardiology, neurology, pediatrics, and rare disease. Its laboratory is CLIA-certified and CAP-accredited, and it publishes a HIPAA Notice of Privacy Practices and state laboratory licensure. Clinicians order tests and receive results through a web portal with licensed genetic counseling and the Gia digital assistant. Invitae publishes no API: contract discovery across every Invitae host found no developer portal, no OpenAPI, no GraphQL endpoint, no MCP server, no A2A agent card, no FHIR CapabilityStatement, no SMART-on-FHIR configuration, no webhooks, no client SDK and no /.well-known document. api.invitae.com resolves but returns a blanket nginx 403 for every path, and
  the developer, docs and fhir subdomains do not resolve at all. The company''s public GitHub organization is genuine but consists of forks of upstream bioinformatics projects, not first-party specifications or libraries.'
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/apis-json-logo.jpg
layout: provider
modified: '2026-08-15'
name: Invitae
nav: Providers
network: true
overview: 'Invitae is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Healthcare, United States, Genomics, Genetic Testing, and Precision Medicine.


  Invitae''s developer surface includes support, engineering blog, and 19 more developer resources.'
plans:
- name: Invitae Plans Pricing
  plan_count: 0
  slug: invitae-plans-pricing
random_paper: 32
rate_limits:
- limit_count: 0
  name: Invitae Rate Limits
  slug: invitae-rate-limits
score:
  band: emerging
  composite: 18.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.6
      facet: regulatory
      mean: 12.1
      score: 16.1
      weight: 0.15
    base: 17.83
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 18.43
  coverage:
    artifact_dirs: 18
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 40.4
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 18.4
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: US
      standard: hipaa
    jurisdictions_satisfied: 1
    matched_via: tags
    regime: Health
    regime_id: health
    score: 16.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/invitae/invitae-2026-07-25T222754.png
security:
- kind: domain-security
  name: Invitae Domain Security
  slug: invitae-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: invitae
tags:
- Healthcare
- United States
- Genomics
- Genetic Testing
- Precision Medicine
- Life Sciences
- Diagnostics
- Clinical Laboratory
- Oncology
- Rare Disease
website: https://www.invitae.com/
---
