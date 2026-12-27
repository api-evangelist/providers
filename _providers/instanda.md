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
  band: agent-aware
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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 16.9
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 3
asyncapis:
- description: ''
  name: Instanda Webhooks
  slug: instanda-webhooks
common:
- group: operate
  href: https://artifacts.apis.io/instanda/lifecycle/instanda-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/instanda-lifecycle.yml
- group: other
  href: https://artifacts.apis.io/instanda/hosts/instanda-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/instanda-hosts.yml
- group: other
  href: https://artifacts.apis.io/instanda/vendors/instanda-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/instanda-vendors.yml
- group: auth
  href: https://artifacts.apis.io/instanda/security/instanda-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/instanda-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://instanda.com/
- group: company
  title: ''
  type: Blog
  url: https://instanda.com/blog
- group: company
  title: ''
  type: BlogRSS
  url: https://instanda.com/blog/rss.xml
- group: company
  title: ''
  type: News
  url: https://instanda.com/news
- group: company
  title: ''
  type: Partners
  url: https://instanda.com/partners
- group: operate
  title: ''
  type: Support
  url: https://support.instanda.com/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.instanda.com/
- group: design
  href: https://artifacts.apis.io/instanda/lifecycle/instanda-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/instanda-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/instanda/asyncapi/instanda-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/instanda-webhooks.yml
- group: design
  href: https://artifacts.apis.io/instanda/conformance/instanda-conformance.yml
  title: ''
  type: Conformance
  url: conformance/instanda-conformance.yml
- group: auth
  title: ''
  type: Compliance
  url: https://instanda.com/platform-security
- group: auth
  title: ''
  type: TrustCenter
  url: https://app.trustero.com/trust/instanda
- group: auth
  href: https://artifacts.apis.io/instanda/security/instanda-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/instanda-trust-center.yml
- group: auth
  title: ''
  type: Security
  url: https://instanda.com/platform-security
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/instanda
- group: start
  title: ''
  type: Login
  url: https://design.instanda.com/Account/LogOn
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://instanda.com/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://instanda.com/terms-and-conditions
- group: operate
  title: ''
  type: ContactUs
  url: https://instanda.com/contact-us
- group: company
  title: ''
  type: LinkedIn
  url: https://uk.linkedin.com/company/instanda
- group: commercial
  href: https://artifacts.apis.io/instanda/terms/instanda-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/instanda-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/instanda/privacy/instanda-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/instanda-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/instanda/compliance/instanda-compliance.yml
  title: ''
  type: Attestations
  url: compliance/instanda-compliance.yml
- group: other
  href: https://artifacts.apis.io/instanda/eligibility/instanda-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/instanda-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/instanda/ai-preferences/instanda-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/instanda-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/instanda/data-license/instanda-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/instanda-data-license.yml
coverage:
  checked: '2026-12-23'
  detail: API host https://api.instanda.com returns HTTP 403, indicating authentication required.
  evidence:
  - status: 403
    url: https://api.instanda.com
  reason: auth-required
  state: gated
created: '2026-07-25'
description: 'INSTANDA is a London-headquartered no-code insurance core-systems vendor, trading as F2X Group Limited (England and Wales no. 05236974) from 70 Gracechurch Street in the City of London, a few streets from Lloyd''s. Founded in 2015 by Tim Hardcastle (CEO) and Derek Hill (Group CRO), it sells a cloud-native policy administration and digital distribution platform to insurance carriers, MGAs and brokers, letting business users configure products, rating, rules, documents, agent/broker portals and direct-to-consumer journeys without writing code. Its footprint spans property and casualty, life and health, and specialty lines across the UK, EMEA, North America and APAC, and it is architected on Microsoft Azure. INSTANDA markets itself as "API-first" and its platform does generate per-product REST/SOAP interfaces described with Swagger or WSDL definitions, plus Event Webhooks that HTTP POST customer event notifications to a subscriber-supplied URL - but none of that contract is public.
  There is no first-party developer portal: developer, developers, docs and api-docs subdomains all return 404, api.instanda.com resolves but answers anonymous requests with a bare 403, and support.instanda.com is a Freshdesk login wall. The Swagger surface has been located and it is gated - design.instanda.com/swagger/index.html is a registered route that redirects to the platform log-on page, while unknown paths on the same host hard-404. What INSTANDA does publish openly is a component-level status page at status.instanda.com covering four hosting regions, and a certification set of ISO 27001:2022, SOC 2, Cyber Essentials and PCI DSS SAQ A. Quote, bind, issue and FNOL all exist as platform capabilities - the status page names Quote Engine, Referrals, Renewals, MTAs, Endorsements and Claims as monitored services - but every one of them is reachable only through a licensed tenant or a partner integration. The honest finding is a partner-gated insurance core system with no public self-serve
  API.'
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/apis-json-logo.jpg
layout: provider
modified: '2026-07-25'
name: INSTANDA
nav: Providers
network: true
overview: 'INSTANDA is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Insurance, United Kingdom, Insurtech, Policy Administration, and Underwriting.


  The INSTANDA catalog on APIs.io includes 1 event-driven AsyncAPI specification.


  INSTANDA''s developer surface includes engineering blog, product news, support, and 27 more developer resources.'
random_paper: 10
score:
  band: thin
  composite: 35.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.96
      facet: regulatory
      mean: 16.6
      score: 23.0
      weight: 0.15
    base: 34.8
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 35.76
  coverage:
    artifact_dirs: 21
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 1.0
  facets:
    access_clarity: 53.2
    contract_governance: 18.2
    contract_quality: 39.0
    developer_ergonomics: 4.7
    discoverability: 57.1
    operational_transparency: 42.9
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-kingdom
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - united-kingdom-ireland
  previous_composite: 34.8
  provenance:
    conformance: first-party
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Insurance
    regime_id: insurance
    score: 23.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/instanda/instanda-2026-07-25T222607.png
security:
- kind: domain-security
  name: INSTANDA Domain Security
  slug: instanda-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: INSTANDA Trust Center
  slug: instanda-trust-center
  summary_line: ISO 27001:2022, SOC 2, Cyber Essentials, PCI DSS SAQ A
slug: instanda
tags:
- Insurance
- United Kingdom
- Insurtech
- Policy Administration
- Underwriting
- Claims
- Property and Casualty
- Life Insurance
- Health Insurance
- Digital Distribution
- No-Code
- Core Systems
- MGA
- Brokerage
- Webhook
- Microsoft Azure
- Embedded Insurance
website: https://instanda.com/
---
