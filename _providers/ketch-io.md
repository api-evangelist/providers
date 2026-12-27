---
access_model:
  confidence: low
  label: Free
  onboarding: unknown
  pricing: free
  public: false
  source:
  - plans
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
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
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 16.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 2
  human_in_the_loop: 0
  name: Ketch Agentic Access
  operation_count: 6
  slug: ketch-io-agentic-access
  summary_line: 6 operations · 2 acting
api_count: 1
apis:
- description: REST API for the Ketch platform that powers consent collection and enforcement, data subject rights workflows, data mapping, preference management, and risk reporting. Endpoints are served from global
  name: Ketch API
  slug: ketch-api
- description: TypeScript and JavaScript Web API and consent library for collecting, storing, and enforcing consent in browser environments. Includes methods such as getBootstrapConfiguration and getConsent and a co
  name: Ketch Web SDK
  slug: ketch-web-sdk
- description: Native iOS and Android SDKs for collecting and enforcing consent in mobile apps. The iOS SDK supports iOS 15 and above; the Android SDK targets API level 26 and above. Supports preemptive consent coll
  name: Ketch Mobile SDKs
  slug: ketch-mobile-sdks
- baseURL: https://global.ketchapi.com
  baseurl_source: declared
  description: Fetch per-property bootstrap and consent configuration.
  name: Ketch Configuration API
  phrasing_intents:
  - id: getConsentConfiguration
    intent: Get a property's consent configuration
    question: What consent experience does my property show in a given jurisdiction?
  - id: getFullConfiguration
    intent: Get a property's full configuration
    question: What does the full configuration file for a property contain?
  phrasing_ops: 2
  slug: ketch-io-configuration-api
- baseURL: https://global.ketchapi.com
  baseurl_source: declared
  description: Retrieve and update visitor consent state.
  name: Ketch Consent API
  phrasing_intents:
  - id: getConsent
    intent: Get a visitor's current consent state
    question: What consent has a visitor currently given for specific purposes?
  - id: setConsent
    intent: Record a visitor's consent choices
    question: How do I record a visitor's consent choices from my preference center?
  phrasing_ops: 2
  slug: ketch-io-consent-api
- baseURL: https://global.ketchapi.com
  baseurl_source: declared
  description: Generate QR codes for the preference center.
  name: Ketch Preferences API
  phrasing_intents:
  - id: getPreferencesQr
    intent: Get a preference center QR code
    question: How do I get a QR code for a visitor to open my preference center?
  phrasing_ops: 1
  slug: ketch-io-preferences-api
- baseURL: https://global.ketchapi.com
  baseurl_source: declared
  description: Submit data subject right requests (access, deletion, etc).
  name: Ketch Rights API
  phrasing_intents:
  - id: invokeRight
    intent: Submit a data subject rights request
    question: How do I submit an access, deletion or portability request for a user in Ketch?
  phrasing_ops: 1
  slug: ketch-io-rights-api
artifact_total: 18
collections:
- collection_type: open
  name: Ketch Web Configuration API
  slug: open-ketch-io-configuration-api
- collection_type: open
  name: Ketch Web Configuration Consent API
  slug: open-ketch-io-consent-api
- collection_type: open
  name: Ketch Web Configuration Preferences API
  slug: open-ketch-io-preferences-api
- collection_type: open
  name: Ketch Web Configuration Rights API
  slug: open-ketch-io-rights-api
- collection_type: open
  name: Ketch Web API
  slug: open-ketch-io
common:
- group: commercial
  href: https://artifacts.apis.io/ketch-io/plans/ketch-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/ketch-io-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/ketch-io/rate-limits/ketch-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/ketch-io-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/ketch-io/finops/ketch-io-finops.yml
  title: ''
  type: FinOps
  url: finops/ketch-io-finops.yml
- group: other
  href: https://artifacts.apis.io/ketch-io/capabilities/ketch-io-capability-edges.yml
  title: Ketch Business Capability Map
  type: CapabilityMap
  url: capabilities/ketch-io-capability-edges.yml
- group: operate
  title: ''
  type: IssueTracker
  url: https://github.com/ketch-sdk/ketch-web-api/issues
- group: operate
  title: ''
  type: Releases
  url: https://github.com/ketch-sdk/ketch-web-api/releases
- group: auth
  title: ''
  type: SecurityPolicy
  url: https://github.com/ketch-sdk/ketch-web-api/blob/main/SECURITY.md
- group: build
  title: ''
  type: CodeOfConduct
  url: https://github.com/ketch-sdk/ketch-web-api/blob/main/CODE_OF_CONDUCT.md
- group: docs
  title: ''
  type: ContributionGuide
  url: https://github.com/ketch-sdk/ketch-web-api/blob/main/.github/CONTRIBUTING.md
- group: commercial
  title: MIT
  type: License
  url: https://github.com/ketch-sdk/ketch-web-api/blob/main/LICENSE
- group: agent
  href: https://artifacts.apis.io/ketch-io/agentic-access/ketch-io-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/ketch-io-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/ketch-io/security/ketch-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ketch-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.ketch.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.ketch.com/
- group: build
  title: ''
  type: SourceCode
  url: https://github.com/ketch-sdk
- group: build
  title: ''
  type: SourceCode
  url: https://github.com/ketch-com
- group: commercial
  title: ''
  type: Pricing
  url: https://www.ketch.com/pricing
- group: build
  title: ''
  type: Integrations
  url: https://www.ketch.com/integrations
- group: company
  title: ''
  type: Blog
  url: https://www.ketch.com/blog
- group: commercial
  href: https://artifacts.apis.io/ketch-io/terms/ketch-io-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/ketch-io-terms-of-service.yml
- group: commercial
  href: https://artifacts.apis.io/ketch-io/data-license/ketch-io-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/ketch-io-data-license.yml
created: '2026-05-23'
description: Ketch is a data permissioning and consent platform that helps enterprises keep customer data clean, permissioned, and AI-ready across web, mobile, and backend systems. Its products span consent management, data subject rights automation, AI-powered data mapping, marketing preference management, risk and reporting, a Data Sentry privacy pentest, and an AI governance layer. The Ketch Agent Network turns privacy program insights into agent-driven actions. Builders use a public REST API hosted at global.ketchapi.com, web and mobile SDKs published on GitHub, and Google Tag Manager templates to enforce consent at the source. Ketch advertises more than 1,000 pre-built API integrations with systems, apps, and AI models, with a free tier alongside enterprise and mid-market editions.
finops:
- has_sources: false
  method: generated
  name: Ketch Finops
  primary_unit: ''
  service_category: API
  slug: ketch-io-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/ketch-io.png
layout: provider
modified: '2026-05-23'
name: Ketch
nav: Providers
network: true
overview: 'Ketch publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 7 APIs, including Configuration API, Consent API, Preferences API, and 4 more. Tagged areas include Ketch, Privacy, Consent, Preference Management, and DSR.


  The Ketch catalog on APIs.io includes 1 Spectral governance ruleset.


  Ketch''s developer surface includes documentation, pricing, engineering blog, and 18 more developer resources.'
plans:
- name: Ketch Plans Pricing
  plan_count: 1
  slug: ketch-io-plans-pricing
random_paper: 28
rate_limits:
- limit_count: 2
  name: Ketch Rate Limits
  slug: ketch-io-rate-limits
rules:
- authorship: generated
  effective_rule_count: 90
  extends:
  - spectral:oas
  name: Ketch API Rules
  rule_count: 49
  severity_counts:
    error: 47
    hint: 0
    info: 1
    warn: 1
  slug: ketch-io-rules
score:
  band: thin
  composite: 39.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.76
      facet: regulatory
      mean: 15.1
      score: 10.0
      weight: 0.15
    - against: base
      contribution: 6.6
      facet: open_source
      score: 100.0
      weight: 0.1
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 34.0
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 39.13
  coverage:
    artifact_dirs: 18
    catalog_earned: 40.5
    catalog_earned_first_party: 0.0
    catalog_gap: 74.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 29.8
    contract_governance: 13.6
    contract_quality: 47.7
    developer_ergonomics: 18.6
    discoverability: 64.3
    operational_transparency: 33.3
  open_source:
    applies: true
    score: 100.0
  previous_composite: 39.1
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 4
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/ketch-io/ketch-io-2026-06-20T183959.png
security:
- kind: domain-security
  name: Ketch Domain Security
  slug: ketch-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: ketch-io
tags:
- Ketch
- Privacy
- Consent
- Preference Management
- DSR
- Data Mapping
- AI Governance
- GDPR
- CCPA
- SDK
- Mobile
- Web
website: https://www.ketch.com/
---
