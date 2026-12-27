---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Self-serve signup
  onboarding: self-serve
  pricing: unknown
  public: false
  source:
  - authentication
  - scopes
  - rate-limits
  - security
  - sandbox
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 34.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 2
  human_in_the_loop: 0
  name: Google AdMob Agentic Access
  operation_count: 6
  slug: google-admob-agentic-access
  summary_line: 6 operations · 2 acting
api_count: 1
apis:
- baseURL: https://admob.googleapis.com
  baseurl_source: declared
  description: The accounts API from Google AdMob — 4 operation(s) for accounts.
  name: Google AdMob Accounts API
  phrasing_intents:
  - id: admob.accounts.get
    intent: Get an AdMob publisher account
    question: What information is stored for my AdMob publisher account?
  - id: admob.accounts.list
    intent: List my AdMob publisher accounts
    question: Which AdMob publisher accounts have I signed in to recently?
  - id: admob.accounts.mediationReport.generate
    intent: Generate an AdMob Mediation report
    question: How do I get a Mediation report for my account?
  - id: admob.accounts.networkReport.generate
    intent: Generate an AdMob Network report
    question: How do I get a Network report for my account?
  - id: admob.accounts.adUnits.list
    intent: List ad units under an account
    question: Which ad units are set up under my account?
  - id: admob.accounts.apps.list
    intent: List apps under an account
    question: Which apps are linked to my AdMob account?
  phrasing_ops: 6
  slug: google-admob-accounts-api
artifact_total: 24
collections:
- collection_type: open
  name: Google AdMob Accounts API
  slug: open-google-admob-accounts-api
- collection_type: open
  name: Google AdMob Accounts adUnits API
  slug: open-google-admob-adunits-api
- collection_type: open
  name: Google AdMob API
  slug: open-google-admob-api-v1
- collection_type: open
  name: Google AdMob API
  slug: open-google-admob-api-v1beta
- collection_type: open
  name: Google AdMob Accounts Apps API
  slug: open-google-admob-apps-api
- collection_type: open
  name: Google AdMob Accounts mediationGroups API
  slug: open-google-admob-mediationgroups-api
- collection_type: open
  name: Google AdMob Accounts networkReport:generate API
  slug: open-google-admob-networkreport-generate-api
- collection_type: open
  name: Google AdMob API
  slug: open-openapi
common:
- group: design
  href: https://artifacts.apis.io/google-admob/rules/google-admob-rules.yml
  title: ''
  type: Spectral
  url: rules/google-admob-rules.yml
- group: design
  href: https://artifacts.apis.io/google-admob/rules/google-admob-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/google-admob-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/google-admob/json-ld/google-admob-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/google-admob-context.jsonld
- group: design
  href: https://artifacts.apis.io/google-admob/vocabulary/google-admob-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/google-admob-vocabulary.yml
- group: other
  href: https://artifacts.apis.io/google-admob/grpc/google-admob-admob-resources.proto
  title: ''
  type: Protobuf
  url: grpc/google-admob-admob-resources.proto
- group: other
  href: https://artifacts.apis.io/google-admob/hosts/google-admob-hosts.yml
  title: ''
  type: Hosts
  url: hosts/google-admob-hosts.yml
- group: build
  href: https://artifacts.apis.io/google-admob/integrations/google-admob-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/google-admob-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/google-admob/overlays/google-admob-api-v1-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/google-admob-api-v1-overlay.yaml
- group: other
  href: https://artifacts.apis.io/google-admob/overlays/google-admob-api-v1beta-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/google-admob-api-v1beta-overlay.yaml
- group: company
  title: ''
  type: Website
  url: https://admob.google.com
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developers.google.com/admob/api
- group: docs
  title: ''
  type: Documentation
  url: https://developers.google.com/admob/api/v1/getting-started
- group: docs
  title: ''
  type: APIReference
  url: https://developers.google.com/admob/api/reference/rest
- group: start
  title: ''
  type: GettingStarted
  url: https://developers.google.com/admob/api/v1/getting-started
- group: operate
  title: ''
  type: Support
  url: https://groups.google.com/g/google-admob-api
- group: operate
  title: ''
  type: HelpCenter
  url: https://support.google.com/admob
- group: company
  title: ''
  type: Blog
  url: https://ads-developers.googleblog.com/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/googleads
- group: start
  title: ''
  type: SignUp
  url: https://admob.google.com/home/get-started/
- group: commercial
  title: ''
  type: Pricing
  url: https://admob.google.com/home/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://developers.google.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://policies.google.com/privacy
- group: operate
  title: ''
  type: StatusPage
  url: https://ads.google.com/status/publisher/
- group: operate
  title: ''
  type: ChangeLog
  url: https://developers.google.com/admob/api/release-notes
- group: auth
  title: ''
  type: Security
  url: https://g.co/vrp
- group: auth
  title: ''
  type: Compliance
  url: https://business.safety.google/compliance/
- group: auth
  href: https://artifacts.apis.io/google-admob/authentication/google-admob-authentication.yml
  title: ''
  type: Authentication
  url: authentication/google-admob-authentication.yml
- group: auth
  href: https://artifacts.apis.io/google-admob/scopes/google-admob-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/google-admob-scopes.yml
- group: agent
  href: https://artifacts.apis.io/google-admob/agentic-access/google-admob-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/google-admob-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/google-admob/security/google-admob-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/google-admob-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/google-admob/security/google-admob-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/google-admob-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/google-admob/security/google-admob-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/google-admob-trust-center.yml
- group: agent
  href: https://artifacts.apis.io/google-admob/well-known/google-admob-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/google-admob-well-known.yml
- group: auth
  href: https://artifacts.apis.io/google-admob/well-known/google-admob-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/google-admob-security.txt
- group: build
  href: https://artifacts.apis.io/google-admob/packages/google-admob-packages.yml
  title: ''
  type: Packages
  url: packages/google-admob-packages.yml
- group: build
  href: https://artifacts.apis.io/google-admob/packages/google-admob-packages.yml
  title: ''
  type: SDKs
  url: packages/google-admob-packages.yml
- group: operate
  href: https://artifacts.apis.io/google-admob/changelog/google-admob-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/google-admob-changelog.yml
- group: design
  href: https://artifacts.apis.io/google-admob/lifecycle/google-admob-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/google-admob-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/google-admob/conventions/google-admob-conventions.yml
  title: ''
  type: Conventions
  url: conventions/google-admob-conventions.yml
- group: design
  href: https://artifacts.apis.io/google-admob/conformance/google-admob-conformance.yml
  title: ''
  type: Conformance
  url: conformance/google-admob-conformance.yml
- group: design
  href: https://artifacts.apis.io/google-admob/data-model/google-admob-data-model.yml
  title: ''
  type: DataModel
  url: data-model/google-admob-data-model.yml
- group: design
  href: https://artifacts.apis.io/google-admob/errors/google-admob-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/google-admob-problem-types.yml
- group: operate
  href: https://artifacts.apis.io/google-admob/rate-limits/google-admob-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/google-admob-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/google-admob/plans/google-admob-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/google-admob-plans-pricing.yml
- group: commercial
  href: https://artifacts.apis.io/google-admob/finops/google-admob-finops.yml
  title: ''
  type: FinOps
  url: finops/google-admob-finops.yml
- group: start
  href: https://artifacts.apis.io/google-admob/sandbox/google-admob-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/google-admob-sandbox.yml
- group: other
  href: https://artifacts.apis.io/google-admob/grpc/google-admob-admob-api.proto
  title: ''
  type: Protobuf
  url: grpc/google-admob-admob-api.proto
- group: design
  href: https://artifacts.apis.io/google-admob/rules/google-admob-jsonschema-spectral-rules.yml
  title: ''
  type: Rules
  url: rules/google-admob-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/google-admob/json-ld/json-ld.yml
  title: ''
  type: JSONLD
  url: json-ld/json-ld.yml
- group: commercial
  href: https://artifacts.apis.io/google-admob/terms/google-admob-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/google-admob-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/google-admob/privacy/google-admob-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/google-admob-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/google-admob/compliance/google-admob-compliance.yml
  title: ''
  type: Attestations
  url: compliance/google-admob-compliance.yml
- group: other
  href: https://artifacts.apis.io/google-admob/eligibility/google-admob-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/google-admob-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/google-admob/data-license/google-admob-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/google-admob-data-license.yml
created: '2026-03-13'
description: AdMob is Google's mobile app advertising and monetization platform, letting app publishers earn revenue through in-app ads (banner, interstitial, rewarded, rewarded interstitial, native and app open formats), maximize fill rate and eCPM with AdMob Mediation and open bidding across many ad networks, and understand performance through reporting. The AdMob API (admob.googleapis.com) provides programmatic access to AdMob account data, apps, ad units, ad sources and adapters, ad unit mappings, mediation groups and mediation A/B experiments, plus network, mediation and campaign performance reports, over REST/JSON authorized with Google OAuth 2.0 user tokens using the admob.readonly and admob.report scopes. Service accounts are not supported. The stable v1 channel is entirely read-only; the v1beta channel carries the whole write surface. Google publishes no OpenAPI for AdMob — the first-party machine-readable contract is a Google Discovery Document served by the API host itself, alongside
  a protobuf IDL in googleapis/googleapis.
finops:
- has_sources: true
  method: derived
  name: Google AdMob Finops
  primary_unit: ''
  service_category: ''
  slug: google-admob-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/google-admob.png
jsonld:
- class_count: 29
  name: Google Admob Context
  property_count: 53
  slug: google-admob-context
layout: provider
modified: '2026-09-16'
name: Google AdMob
nav: Providers
network: true
overview: 'Google AdMob is listed with 1 API on the [APIs.io](https://apis.io/) network: Accounts API. Tagged areas include Ad Mediation, AdMob, Advertising, App Monetization, and Mobile Advertising.


  The Google AdMob catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  Google AdMob''s developer surface includes documentation, API reference, getting-started guide, support, engineering blog, signup flow, pricing, and 47 more developer resources.'
plans:
- name: Google AdMob Plans Pricing
  plan_count: 0
  slug: google-admob-plans-pricing
random_paper: 37
rate_limits:
- limit_count: 4
  name: Google AdMob Rate Limits
  slug: google-admob-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Google AdMob — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: google-admob-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 106
  extends:
  - spectral:oas
  name: Google AdMob API Rules
  rule_count: 65
  severity_counts:
    error: 63
    hint: 0
    info: 1
    warn: 1
  slug: google-admob-rules
scopes:
- name: Google AdMob Scopes
  scope_count: 2
  slug: google-admob-scopes
  summary_line: 2 scopes · authorizationCode
score:
  band: exemplar
  composite: 70.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 4.62
      facet: regulatory
      mean: 15.1
      score: 45.9
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 66.84
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 70.75
  coverage:
    artifact_dirs: 46
    catalog_earned: 71.2
    catalog_earned_first_party: 12.0
    catalog_gap: 43.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 66.0
    contract_governance: 22.0
    contract_quality: 80.3
    developer_ergonomics: 69.8
    discoverability: 76.8
    operational_transparency: 71.4
  previous_composite: 70.8
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 1
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 45.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/google-admob/google-admob-2026-06-20T182006.png
security:
- kind: authentication
  name: Google AdMob Authentication
  slug: google-admob-authentication
  summary_line: oauth2 · 1 scheme
- kind: domain-security
  name: Google AdMob Domain Security
  slug: google-admob-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Google AdMob Vulnerability Disclosure
  slug: google-admob-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: Google AdMob Trust Center
  slug: google-admob-trust-center
  summary_line: ISO/IEC 27001, ISO/IEC 27017, ISO/IEC 27018, ISO/IEC 27701, SOC 2 / SOC 3, SOC 1 Type 2, FedRAMP, PCI DSS
skill_count: 3
skills:
- name: pull-an-admob-earnings-report
  slug: google-admob-earnings-report
  url: https://artifacts.apis.io/google-admob/skills/google-admob-earnings-report.md
- name: audit-admob-apps-and-ad-units
  slug: google-admob-inventory-audit
  url: https://artifacts.apis.io/google-admob/skills/google-admob-inventory-audit.md
- name: run-a-mediation-a-b-experiment
  slug: google-admob-mediation-experiment
  url: https://artifacts.apis.io/google-admob/skills/google-admob-mediation-experiment.md
slug: google-admob
tags:
- Ad Mediation
- AdMob
- Advertising
- App Monetization
- Mobile Advertising
- Mobile App
- Reports
- Reporting
website: https://admob.google.com
---
