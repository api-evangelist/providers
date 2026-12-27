---
access_model:
  confidence: medium
  gated: none
  gated_conflict: 'x-api-posture: private but 2 published API entries'
  gated_source:
  - onboarding
  label: Freemium · Self-serve signup
  onboarding: self-serve
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: true
agent_readiness:
  band: human-only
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
  score: 2.5
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: Bi-directional API for technology platforms to request insurance coverage for their customers' suppliers and receive real-time, source-verified policy data, PDF certificates of insurance and endorseme
  name: Certificial Insurance Tracking API
  slug: certificial-insurance-tracking-api
- description: API for InsurTech platforms and agency-management systems to automate certificate of insurance distribution — generating ACORD 24, 25, 27, 28 and 101 forms, automatically reissuing certificates when t
  name: Certificial COI Issuance API
  slug: certificial-coi-issuance-api
artifact_total: 5
common:
- group: commercial
  href: https://artifacts.apis.io/certificial/plans/certificial-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/certificial-plans-pricing.yml
- group: other
  href: https://artifacts.apis.io/certificial/hosts/certificial-hosts.yml
  title: ''
  type: Hosts
  url: hosts/certificial-hosts.yml
- group: other
  href: https://artifacts.apis.io/certificial/vendors/certificial-vendors.yml
  title: ''
  type: Vendors
  url: vendors/certificial-vendors.yml
- group: other
  title: ''
  type: Leadership
  url: https://www.certificial.com/team/pete-teresi
- group: start
  title: ''
  type: GettingStarted
  url: https://www.certificial.com/blog-post/how-to-streamline-supplier-onboarding-without-sacrificing-compliance
- group: docs
  title: ''
  type: Documentation
  url: https://dev.certificial.com/
- group: company
  title: ''
  type: Website
  url: https://www.certificial.com/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.certificial.com/pricing
- group: start
  title: ''
  type: SignUp
  url: https://my.certificial.com/login
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.certificial.com/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.certificial.com/user-eula
- group: operate
  title: ''
  type: Support
  url: https://support.certificial.com/portal/en/home
- group: company
  title: ''
  type: Blog
  url: https://www.certificial.com/news
- group: auth
  href: https://artifacts.apis.io/certificial/authentication/certificial-authentication.yml
  title: ''
  type: Authentication
  url: authentication/certificial-authentication.yml
- group: design
  href: https://artifacts.apis.io/certificial/conformance/certificial-conformance.yml
  title: ''
  type: Conformance
  url: conformance/certificial-conformance.yml
- group: auth
  href: https://artifacts.apis.io/certificial/security/certificial-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/certificial-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/certificial/terms/certificial-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/certificial-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/certificial/privacy/certificial-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/certificial-privacy-policy.yml
- group: commercial
  href: https://artifacts.apis.io/certificial/data-license/certificial-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/certificial-data-license.yml
coverage:
  checked: '2026-08-09'
  detail: Certificial markets two APIs (Insurance Tracking and COI Issuance) but publishes no reference for either — both product pages end at a Calendly "Setup a Call to Discuss our API" reseller booking, the 130-URL sitemap contains no developer or docs page, and the live platform API root at my.certificial.com/api/ answers 401 with a WWW-Authenticate Token challenge.
  evidence:
  - status: 200
    url: https://www.certificial.com/insurance-tracking-api
  - status: 401
    url: https://my.certificial.com/api/
  - status: 404
    url: https://www.certificial.com/openapi.json
  - status: 404
    url: https://www.certificial.com/.well-known/security.txt
  reason: sales-gate
  state: gated
created: '2026-08-09'
description: Certificial operates the Smart COI Network, a real-time certificate of insurance (COI) tracking, issuance and compliance platform used by requestors, insureds, and insurance agents and brokers. Instead of a static PDF certificate that goes stale the moment a policy changes, Certificial maintains a continuously monitored Smart COI that reflects policy-level changes as they happen and notifies every party to the relationship. The company sells two API products to software platforms — an Insurance Tracking API for pulling real-time, source-verified coverage data and COI documents into a host platform, and a COI Issuance API for InsurTech and agency-management vendors that need to generate and automatically reissue ACORD-form certificates. The platform API is live at my.certificial.com/api/ but is credential-gated, and no public API reference, OpenAPI definition, or developer portal is published — API access is arranged through a sales/reseller conversation.
image: https://cdn.prod.website-files.com/61da5f835921f2d8534e64ee/61da631ef7dad474183c7474_certificial_logo.svg
layout: provider
modified: '2026-08-09'
name: Certificial
nav: Providers
network: true
overview: 'Certificial is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Insurance, Insurtech, Certificate of Insurance, Risk Management, and Compliance.


  Certificial''s developer surface includes getting-started guide, documentation, pricing, signup flow, support, engineering blog, authentication, and 12 more developer resources.'
plans:
- name: Certificial Plans Pricing
  plan_count: 5
  slug: certificial-plans-pricing
random_paper: 31
score:
  band: thin
  composite: 30.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.18
      facet: regulatory
      mean: 16.6
      score: 17.8
      weight: 0.15
    base: 29.92
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 30.1
  coverage:
    artifact_dirs: 17
    catalog_earned: 49.0
    catalog_earned_first_party: 12.0
    catalog_gap: 66.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 39.5
    discoverability: 75.0
    operational_transparency: 0.0
  previous_composite: 30.1
  provenance:
    conformance: first-party
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Insurance
    regime_id: insurance
    score: 17.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/certificial/certificial-2026-09-02T145029.png
security:
- kind: authentication
  name: Certificial Authentication
  slug: certificial-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Certificial Domain Security
  slug: certificial-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: certificial
tags:
- Insurance
- Insurtech
- Certificate of Insurance
- Risk Management
- Compliance
- Supplier Management
- Insurance Verification
- ACORD
- Company
website: https://www.certificial.com/
---
