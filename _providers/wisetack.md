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
api_count: 1
apis:
- description: Partner-gated REST API for embedding Wisetack pay-over-time financing into vertical SaaS and field service management platforms - create and monitor consumer financing applications with webhook report
  name: Wisetack Partner API
  slug: wisetack-partner-api
artifact_total: 4
asyncapis:
- description: ''
  name: Wisetack Webhooks
  slug: wisetack-webhooks
common:
- group: company
  title: ''
  type: Website
  url: https://www.wisetack.com/
- group: auth
  href: https://artifacts.apis.io/wisetack/security/wisetack-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/wisetack-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/wisetack/llms/wisetack-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/wisetack-llms.txt
- group: auth
  href: https://artifacts.apis.io/wisetack/security/wisetack-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/wisetack-vulnerability-disclosure.yml
- group: auth
  title: ''
  type: Security
  url: https://www.wisetack.com/responsible-disclosure-policy
- group: design
  href: https://artifacts.apis.io/wisetack/conformance/wisetack-conformance.yml
  title: ''
  type: Conformance
  url: conformance/wisetack-conformance.yml
- group: auth
  title: ''
  type: Compliance
  url: https://www.wisetack.com/blog/announcing-wisetacks-soc-2-type-2-certification
- group: design
  href: https://artifacts.apis.io/wisetack/asyncapi/wisetack-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/wisetack-webhooks.yml
- group: operate
  title: ''
  type: Support
  url: https://support.wisetack.com/hc/en-us
- group: company
  title: ''
  type: Blog
  url: https://www.wisetack.com/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/wisetack
- group: start
  title: ''
  type: GettingStarted
  url: https://www.wisetack.com/getting-started
- group: start
  title: ''
  type: SignUp
  url: https://www.wisetack.com/getting-started
- group: commercial
  title: ''
  type: TermsOfService
  url: https://wisetack.us/#/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://wisetack.us/#/privacy
- group: operate
  title: ''
  type: ContactUs
  url: https://www.wisetack.com/contact-us
- group: operate
  title: ''
  type: FAQ
  url: https://www.wisetack.com/faqs
- group: commercial
  href: https://artifacts.apis.io/wisetack/terms/wisetack-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/wisetack-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/wisetack/privacy/wisetack-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/wisetack-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/wisetack/compliance/wisetack-compliance.yml
  title: ''
  type: Attestations
  url: compliance/wisetack-compliance.yml
- group: other
  href: https://artifacts.apis.io/wisetack/eligibility/wisetack-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/wisetack-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/wisetack/data-license/wisetack-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/wisetack-data-license.yml
created: '2026-07-17'
description: Wisetack is an embedded consumer financing (pay-over-time) platform for real-world services. Home service, auto repair, dental, medical, and veterinary businesses offer customers monthly payment options delivered via text or link, with approval in minutes; financing is provided through Wisetack's lending partners. Wisetack embeds into 50+ vertical SaaS and field service management platforms (Housecall Pro, Jobber, JobNimbus, Thryv, Square) through a partner REST API with webhook reporting. Backed by Greylock and Insight Partners; SOC 2 Type 2 certified.
image: https://cdn.prod.website-files.com/5f194315e6b47c1697925302/67817164d9bfb1aad0c6aa30_wisetack-logo.png
layout: provider
modified: '2026-07-21'
name: Wisetack
nav: Providers
network: true
overview: 'Wisetack is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Fintech, Lending, Consumer Financing, and Embedded Finance.


  The Wisetack catalog on APIs.io includes 1 event-driven AsyncAPI specification.


  Wisetack''s developer surface includes support, engineering blog, getting-started guide, signup flow, FAQ, and 17 more developer resources.'
random_paper: 19
score:
  band: thin
  composite: 35.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.69
      facet: regulatory
      mean: 19.5
      score: 24.1
      weight: 0.15
    base: 34.28
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 34.97
  coverage:
    artifact_dirs: 14
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 18.2
    contract_quality: 39.0
    developer_ergonomics: 18.6
    discoverability: 73.2
    operational_transparency: 21.4
  previous_composite: 35.0
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 24.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/wisetack/wisetack-2026-09-02T170824.png
security:
- kind: domain-security
  name: Wisetack Domain Security
  slug: wisetack-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Wisetack Vulnerability Disclosure
  slug: wisetack-vulnerability-disclosure
  summary_line: contact published
slug: wisetack
tags:
- Company
- Fintech
- Lending
- Consumer Financing
- Embedded Finance
- Payments
- Home Services
website: https://www.wisetack.com/
---
