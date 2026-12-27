---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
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
    well_known_catalog: true
  schema_version: '0.2'
  score: 5.3
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 3
common:
- group: commercial
  title: ''
  type: TermsOfService
  url: https://eagleeye.com/legal/terms-of-use
- group: auth
  title: ''
  type: Compliance
  url: https://eagleeye.com/legal/security-compliance
- group: auth
  href: https://artifacts.apis.io/eagle-eye/authentication/eagle-eye-authentication.yml
  title: ''
  type: Authentication
  url: authentication/eagle-eye-authentication.yml
- group: agent
  href: https://artifacts.apis.io/eagle-eye/llms/eagle-eye-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/eagle-eye-llms.txt
- group: agent
  href: https://artifacts.apis.io/eagle-eye/well-known/eagle-eye-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/eagle-eye-well-known.yml
- group: other
  href: https://artifacts.apis.io/eagle-eye/hosts/eagle-eye-hosts.yml
  title: ''
  type: Hosts
  url: hosts/eagle-eye-hosts.yml
- group: other
  href: https://artifacts.apis.io/eagle-eye/vendors/eagle-eye-vendors.yml
  title: ''
  type: Vendors
  url: vendors/eagle-eye-vendors.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.eagleeye.com/
- group: auth
  href: https://artifacts.apis.io/eagle-eye/security/eagle-eye-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/eagle-eye-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/eagle-eye/security/eagle-eye-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/eagle-eye-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://eagleeye.com
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.eagleeye.com/
- group: docs
  title: ''
  type: Documentation
  url: https://developer.eagleeye.com/
- group: docs
  title: ''
  type: APIReference
  url: https://developer.eagleeye.com/
- group: start
  title: ''
  type: GettingStarted
  url: https://eagleeye.com/air-platform
- group: operate
  title: ''
  type: Support
  url: https://eessupport.zendesk.com/
- group: company
  title: ''
  type: Blog
  url: https://eagleeye.com/blog
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://eagleeye.com/legal/privacy-policy
- group: commercial
  href: https://artifacts.apis.io/eagle-eye/terms/eagle-eye-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/eagle-eye-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/eagle-eye/privacy/eagle-eye-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/eagle-eye-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/eagle-eye/compliance/eagle-eye-compliance.yml
  title: ''
  type: Attestations
  url: compliance/eagle-eye-compliance.yml
- group: other
  href: https://artifacts.apis.io/eagle-eye/eligibility/eagle-eye-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/eagle-eye-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/eagle-eye/data-license/eagle-eye-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/eagle-eye-data-license.yml
coverage:
  checked: '2026-10-14'
  detail: Documentation pages require JavaScript rendering and no machine‑readable OpenAPI spec was found.
  evidence:
  - status: 200
    url: https://developer.eagleeye.com/eagleeye-developer/reference
  reason: js-rendered-docs
  state: unreadable
created: '2026-10-13'
description: Eagle Eye provides an AI‑driven loyalty and promotions platform that helps retailers, brands and e‑commerce businesses deliver real‑time, omnichannel loyalty experiences. Their suite includes the AIR Platform, real‑time loyalty, omnichannel promotions, gifting & top‑up, EagleAI and PromoBase, all designed for scale and integration with partners. The company emphasizes data‑driven insights, seamless API integration, and a developer portal for building custom loyalty solutions.
image: https://eagleeye.com/hubfs/eagle-eye-main-page-featured.jpg
layout: provider
modified: '2026-10-13'
name: Eagle Eye
nav: Providers
network: true
overview: 'Eagle Eye is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Loyalty, Personalization, Promotions, Retail, and Artificial Intelligence.


  Eagle Eye''s developer surface includes authentication, documentation, API reference, getting-started guide, support, engineering blog, and 17 more developer resources.'
random_paper: 38
score:
  band: thin
  composite: 27.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.24
      facet: regulatory
      mean: 19.5
      score: 17.9
      weight: 0.15
    base: 28.07
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 27.83
  coverage:
    artifact_dirs: 16
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 46.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 51.2
    discoverability: 66.1
    operational_transparency: 14.3
  previous_composite: 27.8
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 17.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/eagle-eye/eagle-eye-2026-11-03T131201.png
security:
- kind: authentication
  name: Eagle Eye Authentication
  slug: eagle-eye-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Eagle Eye Domain Security
  slug: eagle-eye-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Eagle Eye Trust Center
  slug: eagle-eye-trust-center
  summary_line: SOC 2, GDPR
slug: eagle-eye
tags:
- Loyalty
- Personalization
- Promotions
- Retail
- Artificial Intelligence
- Omnichannel
- Gift Cards
website: https://eagleeye.com
---
