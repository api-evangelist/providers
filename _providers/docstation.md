---
access_model:
  confidence: medium
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - rate-limits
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 19.4
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 8
asyncapis:
- description: ''
  name: Docstation Webhooks
  slug: docstation-webhooks
common:
- group: company
  title: ''
  type: Website
  url: https://docstation.co/
- group: operate
  title: ''
  type: Support
  url: https://help.docstation.co
- group: docs
  title: ''
  type: Documentation
  url: https://help.docstation.co/en/
- group: start
  title: ''
  type: GettingStarted
  url: https://help.docstation.co/en/collections/2461790-getting-started-with-docstation
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/DocStation
- group: company
  title: ''
  type: Blog
  url: https://docstation.co/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://docstation.co/pricing
- group: start
  title: ''
  type: SignUp
  url: https://docstation.co/get-started
- group: start
  title: ''
  type: Login
  url: https://app.docstation.co
- group: commercial
  title: ''
  type: TermsOfService
  url: https://docstation.co/legal/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://docstation.co/legal/privacy-policy
- group: operate
  title: ''
  type: StatusPage
  url: https://status.docstation.co
- group: auth
  title: ''
  type: TrustCenter
  url: https://trust.docstation.co
- group: auth
  title: ''
  type: Compliance
  url: https://docstation.co/platform
- group: agent
  href: https://artifacts.apis.io/docstation/llms/docstation-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/docstation-llms.txt
- group: design
  href: https://artifacts.apis.io/docstation/lifecycle/docstation-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/docstation-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/docstation/conformance/docstation-conformance.yml
  title: ''
  type: Conformance
  url: conformance/docstation-conformance.yml
- group: auth
  href: https://artifacts.apis.io/docstation/security/docstation-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/docstation-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/docstation/security/docstation-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/docstation-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/docstation/security/docstation-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/docstation-vulnerability-disclosure.yml
- group: operate
  href: https://artifacts.apis.io/docstation/changelog/docstation-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/docstation-changelog.yml
- group: commercial
  href: https://artifacts.apis.io/docstation/plans/docstation-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/docstation-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/docstation/rate-limits/docstation-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/docstation-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/docstation/terms/docstation-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/docstation-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/docstation/privacy/docstation-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/docstation-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/docstation/compliance/docstation-compliance.yml
  title: ''
  type: Attestations
  url: compliance/docstation-compliance.yml
- group: other
  href: https://artifacts.apis.io/docstation/eligibility/docstation-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/docstation-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/docstation/ai-preferences/docstation-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/docstation-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/docstation/data-license/docstation-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/docstation-data-license.yml
coverage:
  checked: '2026-08-10'
  detail: DocStation ships only an end-user pharmacy application — there is no api.docstation.co (NXDOMAIN), no developer page in its 217-URL sitemap, and its six named integrations (PioneerRx, Liberty RXQ, DRX, RelayHealth, CPESN, DHS Immunization Gateway) are each enabled from inside the authenticated app with credentials DocStation issues per customer.
  evidence:
  - status: 200
    url: https://docstation.co/sitemap.xml
  - status: 404
    url: https://docstation.co/openapi.json
  - status: 200
    url: https://help.docstation.co/en/articles/4169699-enabling-integrations
  reason: no-developer-program
  state: none
created: '2026-07-17'
description: DocStation is a unified pharmacy care and medical billing platform that helps community and clinical pharmacies move beyond prescription dispensing to bill insurance for the clinical services they already provide — vaccines, MTM, point-of-care testing, consultations, and DME. The platform consolidates 360-degree patient records, automated medical claims generation and resubmission, smart scheduling with public booking links, connected SMS and organization-to-organization messaging, workflow automation, and live revenue analytics into a single system. It integrates with pharmacy management systems (PioneerRx, Liberty, DRX), 1,000+ health plans, clearinghouses, and state immunization registries. DocStation is HIPAA compliant and SOC 2 Type II audited. Backed by Techstars; added to the API Evangelist network and enriched from its public surface. No public developer API is documented at this time.
finops:
- has_sources: true
  method: derived
  name: DocStation Finops
  primary_unit: location
  service_category: ''
  slug: docstation-finops
  template: false
image: https://docstation.co/api/og?title=Pharmacy+Beyond+Pills.&label=DocStation&accent=blue
layout: provider
modified: '2026-08-10'
name: DocStation
nav: Providers
network: true
overview: 'DocStation is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Pharmacy, Medical Billing, Healthcare, and Clinical Services.


  The DocStation catalog on APIs.io includes 1 event-driven AsyncAPI specification.


  DocStation''s developer surface includes support, documentation, getting-started guide, engineering blog, pricing, signup flow, changelog, and 22 more developer resources.'
plans:
- name: DocStation Plans Pricing
  plan_count: 5
  slug: docstation-plans-pricing
- name: DocStation Price Estimates
  plan_count: 0
  slug: docstation-price-estimates
random_paper: 0
rate_limits:
- limit_count: 0
  name: DocStation Rate Limits
  slug: docstation-rate-limits
score:
  band: developing
  composite: 50.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.95
      facet: regulatory
      mean: 12.1
      score: 25.1
      weight: 0.15
    base: 48.08
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 50.03
  coverage:
    artifact_dirs: 25
    catalog_earned: 42.0
    catalog_earned_first_party: 12.0
    catalog_gap: 73.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 100.0
    contract_governance: 18.2
    contract_quality: 39.0
    developer_ergonomics: 22.1
    discoverability: 55.4
    operational_transparency: 47.6
  previous_composite: 50.0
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
    score: 25.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/docstation/docstation-2026-07-25T212211.png
security:
- kind: domain-security
  name: DocStation Domain Security
  slug: docstation-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: DocStation Vulnerability Disclosure
  slug: docstation-vulnerability-disclosure
  summary_line: contact published
- kind: trust-center
  name: DocStation Trust Center
  slug: docstation-trust-center
  summary_line: HIPAA, SOC 2 Type II
slug: docstation
tags:
- Company
- Pharmacy
- Medical Billing
- Healthcare
- Clinical Services
- Patient Management
- Scheduling
- Insurance Claims
- HIPAA
website: https://docstation.co/
---
