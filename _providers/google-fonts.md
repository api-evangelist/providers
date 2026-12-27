---
access_model:
  confidence: medium
  gated: none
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
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: na
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: false
    idempotency: na
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 30.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Google Fonts Developer Agentic Access
  operation_count: 1
  slug: google-fonts-agentic-access
  summary_line: 1 operation
api_count: 1
apis:
- baseURL: https://webfonts.googleapis.com
  baseurl_source: declared
  description: The Fonts Webfonts API from Google Fonts Developer — 1 operation(s) for fonts webfonts.
  name: Google Fonts Developer Fonts Webfonts API
  phrasing_intents:
  - id: webfonts.webfonts.list
    intent: List Google Fonts families
    question: Which Google Fonts families are available to embed on my site?
  phrasing_ops: 1
  slug: google-fonts-webfonts-api
artifact_total: 16
collections:
- collection_type: postman
  name: Google Developer Fonts API
  slug: postman-google-fonts-fonts-api
- collection_type: open
  name: Google Developer Fonts API
  slug: open-google-fonts-fonts-api
- collection_type: open
  name: Google Fonts Developer API
  slug: open-openapi
common:
- group: design
  href: https://artifacts.apis.io/google-fonts/rules/google-fonts-rules.yml
  title: ''
  type: Spectral
  url: rules/google-fonts-rules.yml
- group: design
  href: https://artifacts.apis.io/google-fonts/rules/google-fonts-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/google-fonts-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/google-fonts/json-ld/google-fonts-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/google-fonts-context.jsonld
- group: design
  href: https://artifacts.apis.io/google-fonts/vocabulary/google-fonts-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/google-fonts-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/google-fonts/data-model/google-fonts-data-model.yml
  title: ''
  type: DataModel
  url: data-model/google-fonts-data-model.yml
- group: design
  href: https://artifacts.apis.io/google-fonts/conventions/google-fonts-conventions.yml
  title: ''
  type: Conventions
  url: conventions/google-fonts-conventions.yml
- group: design
  href: https://artifacts.apis.io/google-fonts/errors/google-fonts-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/google-fonts-problem-types.yml
- group: design
  href: https://artifacts.apis.io/google-fonts/conformance/google-fonts-conformance.yml
  title: ''
  type: Conformance
  url: conformance/google-fonts-conformance.yml
- group: agent
  href: https://artifacts.apis.io/google-fonts/llms/google-fonts-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/google-fonts-llms.txt
- group: auth
  href: https://artifacts.apis.io/google-fonts/well-known/google-fonts-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/google-fonts-security.txt
- group: agent
  href: https://artifacts.apis.io/google-fonts/well-known/google-fonts-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/google-fonts-well-known.yml
- group: other
  href: https://artifacts.apis.io/google-fonts/hosts/google-fonts-hosts.yml
  title: ''
  type: Hosts
  url: hosts/google-fonts-hosts.yml
- group: build
  href: https://artifacts.apis.io/google-fonts/integrations/google-fonts-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/google-fonts-integration-edges.yml
- group: build
  href: https://artifacts.apis.io/google-fonts/packages/google-fonts-packages.yml
  title: ''
  type: SDKs
  url: packages/google-fonts-packages.yml
- group: build
  href: https://artifacts.apis.io/google-fonts/packages/google-fonts-packages.yml
  title: ''
  type: Packages
  url: packages/google-fonts-packages.yml
- group: auth
  title: ''
  type: Security
  url: https://accounts.google.com/ServiceLogin?hl=en-US&continue=https://myaccount.google.com/intro/security
- group: start
  title: ''
  type: Sandbox
  url: https://play.google.com/console/about/
- group: start
  title: ''
  type: Login
  url: https://accounts.google.com/v3/signin/identifier?continue=https://docs.google.com/&emr=1&followup=https://docs.google.com/&osid=1&passive=1209600&flowName=GlifWebSignIn&flowEntry=ServiceLogin&dsh=S-452358027:1794451882614179
- group: auth
  href: https://artifacts.apis.io/google-fonts/authentication/google-fonts-authentication.yml
  title: ''
  type: Authentication
  url: authentication/google-fonts-authentication.yml
- group: commercial
  href: https://artifacts.apis.io/google-fonts/plans/google-fonts-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/google-fonts-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/google-fonts/rate-limits/google-fonts-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/google-fonts-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/google-fonts/finops/google-fonts-finops.yml
  title: ''
  type: FinOps
  url: finops/google-fonts-finops.yml
- group: company
  title: ''
  type: Website
  url: https://www.google.com/
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/google-fonts-developer/overview
- group: agent
  href: https://artifacts.apis.io/google-fonts/agentic-access/google-fonts-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/google-fonts-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/google-fonts/security/google-fonts-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/google-fonts-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/google-fonts/security/google-fonts-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/google-fonts-domain-security.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/google
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/google-fonts
- group: start
  title: ''
  type: Portal
  url: https://fonts.google.com/
- group: start
  title: ''
  type: GettingStarted
  url: https://developers.google.com/fonts/docs/getting_started
- group: docs
  title: ''
  type: Documentation
  url: https://developers.google.com/fonts
- group: auth
  title: ''
  type: Authentication
  url: https://developers.google.com/fonts/docs/developer_api#APIKey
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
  url: https://status.cloud.google.com/
- group: commercial
  href: https://artifacts.apis.io/google-fonts/terms/google-fonts-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/google-fonts-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/google-fonts/eligibility/google-fonts-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/google-fonts-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/google-fonts/data-license/google-fonts-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/google-fonts-data-license.yml
created: '2026-03-13'
description: The Google Fonts Developer API provides programmatic access to the metadata for all font families served by Google Fonts. Developers can query for available font families, retrieve details about variants, subsets, and categories, access font file URLs, and work with variable font axis metadata. The API supports sorting and filtering to help applications discover and integrate web fonts.
finops:
- has_sources: false
  method: generated
  name: Google Fonts Developer Finops
  primary_unit: request
  service_category: API
  slug: google-fonts-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/google-fonts.png
json_schemas:
- name: Google Fonts Developer API Schema
  property_count: 0
  slug: google-fonts
jsonld:
- class_count: 5
  name: Google Fonts Context
  property_count: 19
  slug: google-fonts-context
- class_count: 0
  name: Google Fonts Context
  property_count: 9
  slug: google-fonts
layout: provider
modified: '2026-05-19'
name: Google Fonts Developer
nav: Providers
network: true
overview: 'Google Fonts Developer is listed with 1 API on the [APIs.io](https://apis.io/) network: Fonts Webfonts API. Tagged areas include CSS, Design, Fonts, Google Fonts, and Typography.


  The Google Fonts Developer catalog on APIs.io includes 2 JSON-LD contexts and 2 Spectral governance rulesets.


  Google Fonts Developer''s developer surface includes sandbox, authentication, developer portal, getting-started guide, documentation, and 34 more developer resources.'
plans:
- name: Google Fonts Developer Plans Pricing
  plan_count: 3
  slug: google-fonts-plans-pricing
random_paper: 36
rate_limits:
- limit_count: 5
  name: Google Fonts Developer Rate Limits
  slug: google-fonts-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Google Fonts Developer — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 4
  slug: google-fonts-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 96
  extends:
  - spectral:oas
  name: Google Fonts Developer API Rules
  rule_count: 55
  severity_counts:
    error: 53
    hint: 0
    info: 1
    warn: 1
  slug: google-fonts-rules
score:
  band: strong
  composite: 58.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.53
      facet: regulatory
      mean: 15.1
      score: 32.0
      weight: 0.15
    base: 56.27
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 58.8
  coverage:
    artifact_dirs: 38
    catalog_earned: 65.2
    catalog_earned_first_party: 0.0
    catalog_gap: 49.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 22.0
    contract_quality: 80.3
    developer_ergonomics: 60.0
    discoverability: 83.9
    operational_transparency: 35.7
  previous_composite: 58.8
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 1
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 32.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/google-fonts/google-fonts-2026-06-20T182204.png
security:
- kind: authentication
  name: Google Fonts Developer Authentication
  slug: google-fonts-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Google Fonts Developer Domain Security
  slug: google-fonts-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Google Fonts Developer Vulnerability Disclosure
  slug: google-fonts-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: google-fonts
tags:
- CSS
- Design
- Fonts
- Google Fonts
- Typography
- Web Fonts
website: https://www.google.com/
---
