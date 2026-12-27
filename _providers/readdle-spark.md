---
access_model:
  confidence: low
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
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
- description: Spark Mail provides email client features and AI-powered reply capabilities. Documentation is available at the guides page.
  name: Spark Mail API
  slug: spark-mail-api
artifact_total: 4
common:
- group: commercial
  href: https://artifacts.apis.io/readdle-spark/plans/readdle-spark-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/readdle-spark-plans-pricing.yml
- group: auth
  href: https://artifacts.apis.io/readdle-spark/security/readdle-spark-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/readdle-spark-vulnerability-disclosure.yml
- group: design
  href: https://artifacts.apis.io/readdle-spark/conformance/readdle-spark-conformance.yml
  title: ''
  type: Conformance
  url: conformance/readdle-spark-conformance.yml
- group: other
  href: https://artifacts.apis.io/readdle-spark/hosts/readdle-spark-hosts.yml
  title: ''
  type: Hosts
  url: hosts/readdle-spark-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://sparkmailapp.com/legal/terms
- group: operate
  title: ''
  type: Support
  url: https://sparkmailapp.com/help
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://sparkmailapp.com/legal/privacy-web
- group: commercial
  title: ''
  type: Pricing
  url: https://sparkmailapp.com/pricing
- group: docs
  title: ''
  type: Documentation
  url: https://sparkmailapp.com/guides/ai-email-reply
- group: company
  title: ''
  type: Blog
  url: https://sparkmailapp.com/blog
- group: auth
  href: https://artifacts.apis.io/readdle-spark/security/readdle-spark-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/readdle-spark-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/readdle-spark/security/readdle-spark-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/readdle-spark-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://sparkmailapp.com/
- group: commercial
  href: https://artifacts.apis.io/readdle-spark/terms/readdle-spark-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/readdle-spark-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/readdle-spark/privacy/readdle-spark-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/readdle-spark-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/readdle-spark/eligibility/readdle-spark-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/readdle-spark-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/readdle-spark/ai-preferences/readdle-spark-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/readdle-spark-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/readdle-spark/data-license/readdle-spark-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/readdle-spark-data-license.yml
coverage:
  checked: '2026-10-27'
  detail: The provider's documentation pages are HTML without any published OpenAPI, AsyncAPI, GraphQL, gRPC, or WSDL specifications.
  evidence:
  - status: 200
    url: https://sparkmailapp.com/guides/ai-email-reply
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-10-27'
description: Spark Mail, developed by Readdle, is a smart email client focused on helping users achieve inbox zero and stay organized. It offers features like a focused inbox, snoozing, smart notifications, and powerful search across iOS, macOS, Android, and Windows platforms, aiming to boost productivity for personal and professional communication.
image: https://cdn-rdstaticassets.readdle.com/assets/spark/spark3/common/share-banner/default.png?1793018697
layout: provider
modified: '2026-10-27'
name: Spark Mail (Readdle)
nav: Providers
network: true
overview: 'Spark Mail (Readdle) is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Email, Productivity, iOS, macOS, and Android.


  Spark Mail (Readdle)''s developer surface includes support, pricing, documentation, engineering blog, and 14 more developer resources.'
plans:
- name: Spark Mail (Readdle) Plans Pricing
  plan_count: 4
  slug: readdle-spark-plans-pricing
random_paper: 31
score:
  band: thin
  composite: 27.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.88
      facet: regulatory
      mean: 15.1
      score: 27.6
      weight: 0.15
    base: 25.59
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 27.46
  coverage:
    artifact_dirs: 19
    catalog_earned: 44.0
    catalog_earned_first_party: 12.0
    catalog_gap: 71.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 66.0
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 16.3
    discoverability: 57.1
    operational_transparency: 9.5
  previous_composite: 27.5
  provenance:
    conformance: first-party
    mcp: unknown
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    - jurisdiction: US
      standard: ccpa
    jurisdictions_satisfied: 2
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 27.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/readdle-spark/readdle-spark-2026-11-03T142009.png
security:
- kind: domain-security
  name: Spark Mail (Readdle) Domain Security
  slug: readdle-spark-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Spark Mail (Readdle) Vulnerability Disclosure
  slug: readdle-spark-vulnerability-disclosure
  summary_line: no policy recorded
slug: readdle-spark
tags:
- Email
- Productivity
- iOS
- macOS
- Android
website: https://sparkmailapp.com/
---
