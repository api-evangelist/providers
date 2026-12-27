---
access_model:
  confidence: high
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - finops
  - authentication
  - rate-limits
  - security
  trial: false
  try_now: false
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
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: true
    oss_license_coverage: most
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 37.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 11
  human_in_the_loop: 0
  name: Google AdSense Management Agentic Access
  operation_count: 44
  slug: google-adsense-agentic-access
  summary_line: 44 operations · 11 acting
api_count: 2
apis:
- baseURL: https://adsense.googleapis.com
  baseurl_source: declared
  description: The Adsense Adsense Accounts API from Google AdSense Management — 28 operation(s) for adsense adsense accounts.
  name: Google AdSense Management Adsense Adsense Accounts API
  phrasing_intents:
  - id: adsense.accounts.list
    intent: List AdSense accounts
    question: Which AdSense accounts can I access?
  - id: adsense.accounts.get
    intent: Get an AdSense account
    question: What information is stored for my AdSense account?
  - id: adsense.accounts.getAdBlockingRecoveryTag
    intent: Get an account's ad blocking recovery tag
    question: How do I get the ad blocking recovery tag for an account?
  - id: adsense.accounts.listChildAccounts
    intent: List child accounts of an account
    question: Which accounts are managed by a given AdSense account?
  - id: adsense.accounts.sites.list
    intent: List sites in an account
    question: Which websites are linked to my AdSense account?
  - id: adsense.accounts.sites.get
    intent: Get a site in an account
    question: What details are stored for one site in an account?
  - id: adsense.accounts.reports.generateCsv
    intent: Generate a CSV ad hoc report
    question: Can I export an ad hoc AdSense report as CSV?
  - id: adsense.accounts.reports.generate
    intent: Generate an account report
    question: How do I pull earnings and page report data for an AdSense account?
  phrasing_ops: 33
  slug: google-adsense-adsense-accounts-api
- baseURL: https://adsenseplatform.googleapis.com
  baseurl_source: declared
  description: The Adsense Adsenseplatform Platforms API from Google AdSense Management — 8 operation(s) for adsense adsenseplatform platforms.
  name: Google AdSense Management Adsense Adsenseplatform Platforms API
  phrasing_intents:
  - id: adsenseplatform.platforms.accounts.close
    intent: Close a sub-account
    question: How do I close a sub-account on the AdSense Platform?
  - id: adsenseplatform.platforms.accounts.lookup
    intent: Look up a sub-account by creation request
    question: How do I find the AdSense account created from a partner account creation request?
  - id: adsenseplatform.platforms.accounts.get
    intent: Get a sub-account
    question: What are the details of one sub-account?
  - id: adsenseplatform.platforms.accounts.list
    intent: List sub-accounts
    question: Which sub-accounts exist under my platform account?
  - id: adsenseplatform.platforms.accounts.create
    intent: Create a sub-account
    question: How do I create a new sub-account on the AdSense Platform?
  - id: adsenseplatform.platforms.accounts.events.create
    intent: Record an event on a partner account
    question: How do I record a partner event on a created account?
  - id: adsenseplatform.platforms.accounts.sites.create
    intent: Create a site for a sub-account
    question: How do I add a website to a sub-account?
  - id: adsenseplatform.platforms.accounts.sites.list
    intent: List sites for a sub-account
    question: Which sites are linked to a sub-account?
  phrasing_ops: 11
  slug: google-adsense-adsenseplatform-platforms-api
artifact_total: 19
collections:
- collection_type: open
  name: Google AdSense Management Accounts API
  slug: open-google-adsense-accounts-api
- collection_type: open
  name: Google AdSense Management Accounts Adclients API
  slug: open-google-adsense-adclients-api
- collection_type: open
  name: Google AdSense Management Accounts Adunits API
  slug: open-google-adsense-adunits-api
- collection_type: open
  name: Google AdSense Management Accounts Payments API
  slug: open-google-adsense-payments-api
- collection_type: open
  name: Google AdSense Management Accounts Reports:generate API
  slug: open-google-adsense-reports-generate-api
- collection_type: open
  name: Google AdSense Management API
  slug: open-openapi
common:
- group: design
  href: https://artifacts.apis.io/google-adsense/rules/google-adsense-rules.yml
  title: ''
  type: Spectral
  url: rules/google-adsense-rules.yml
- group: design
  href: https://artifacts.apis.io/google-adsense/rules/google-adsense-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/google-adsense-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/google-adsense/json-ld/google-adsense-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/google-adsense-context.jsonld
- group: design
  href: https://artifacts.apis.io/google-adsense/vocabulary/google-adsense-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/google-adsense-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/google-adsense/data-model/google-adsense-data-model.yml
  title: ''
  type: DataModel
  url: data-model/google-adsense-data-model.yml
- group: operate
  href: https://artifacts.apis.io/google-adsense/changelog/google-adsense-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/google-adsense-changelog.yml
- group: design
  href: https://artifacts.apis.io/google-adsense/conventions/google-adsense-conventions.yml
  title: ''
  type: Conventions
  url: conventions/google-adsense-conventions.yml
- group: design
  href: https://artifacts.apis.io/google-adsense/lifecycle/google-adsense-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/google-adsense-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/google-adsense/errors/google-adsense-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/google-adsense-problem-types.yml
- group: design
  href: https://artifacts.apis.io/google-adsense/conformance/google-adsense-conformance.yml
  title: ''
  type: Conformance
  url: conformance/google-adsense-conformance.yml
- group: agent
  href: https://artifacts.apis.io/google-adsense/llms/google-adsense-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/google-adsense-llms.txt
- group: auth
  href: https://artifacts.apis.io/google-adsense/well-known/google-adsense-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/google-adsense-security.txt
- group: agent
  href: https://artifacts.apis.io/google-adsense/well-known/google-adsense-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/google-adsense-well-known.yml
- group: other
  href: https://artifacts.apis.io/google-adsense/hosts/google-adsense-hosts.yml
  title: ''
  type: Hosts
  url: hosts/google-adsense-hosts.yml
- group: build
  href: https://artifacts.apis.io/google-adsense/packages/google-adsense-packages.yml
  title: ''
  type: SDKs
  url: packages/google-adsense-packages.yml
- group: build
  href: https://artifacts.apis.io/google-adsense/packages/google-adsense-packages.yml
  title: ''
  type: Packages
  url: packages/google-adsense-packages.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.google.com/accounts/TOS
- group: operate
  href: https://support.google.com/
  title: ''
  type: Support
  url: https://support.google.com/?utm_source=about&utm_medium=referral&utm_campaign=footer-link
- group: auth
  title: ''
  type: Security
  url: https://accounts.google.com/ServiceLogin?hl=en-US&continue=https://myaccount.google.com/intro/security
- group: start
  title: ''
  type: Sandbox
  url: https://play.google.com/console/about/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://policies.google.com/privacy?hl=en&fg=1
- group: start
  title: ''
  type: Login
  url: https://accounts.google.com/v3/signin/identifier?continue=https://docs.google.com/&emr=1&followup=https://docs.google.com/&osid=1&passive=1209600&flowName=GlifWebSignIn&flowEntry=ServiceLogin&dsh=S67443197:1794444103985253
- group: docs
  title: ''
  type: Documentation
  url: https://developers.google.com/
- group: operate
  href: https://artifacts.apis.io/google-adsense/rate-limits/google-adsense-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/google-adsense-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/google-adsense/finops/google-adsense-finops.yml
  title: ''
  type: FinOps
  url: finops/google-adsense-finops.yml
- group: company
  title: ''
  type: Website
  url: https://www.google.com/
- group: agent
  href: https://artifacts.apis.io/google-adsense/agentic-access/google-adsense-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/google-adsense-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/google-adsense/security/google-adsense-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/google-adsense-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/google-adsense/security/google-adsense-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/google-adsense-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/google-adsense/authentication/google-adsense-authentication.yml
  title: ''
  type: Authentication
  url: authentication/google-adsense-authentication.yml
- group: auth
  href: https://artifacts.apis.io/google-adsense/scopes/google-adsense-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/google-adsense-scopes.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/googleads
- group: start
  title: ''
  type: GettingStarted
  url: https://developers.google.com/adsense/management/getting_started
- group: commercial
  title: ''
  type: Pricing
  url: https://support.google.com/adsense/answer/180195
- group: design
  href: https://artifacts.apis.io/google-adsense/json-ld/json-ld.yml
  title: ''
  type: JSONLD
  url: json-ld/json-ld.yml
created: '2026-03-13'
description: The Google AdSense Management API allows publishers to access their inventory and run earnings and performance reports. Publishers can manage ad clients, ad units, custom channels, URL channels, and access payment and policy information programmatically.
finops:
- has_sources: false
  method: generated
  name: Google AdSense Management Finops
  primary_unit: request
  service_category: API
  slug: google-adsense-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/google-adsense.png
jsonld:
- class_count: 40
  name: Google Adsense Context
  property_count: 79
  slug: google-adsense-context
layout: provider
modified: '2026-05-19'
name: Google AdSense Management
nav: Providers
network: true
overview: 'Google AdSense Management is listed with 2 APIs on the [APIs.io](https://apis.io/) network: Adsense Adsense Accounts API and Adsense Adsenseplatform Platforms API. Tagged areas include Ad Units, AD Sense, Advertising, Monetization, and Publishers.


  The Google AdSense Management catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  Google AdSense Management''s developer surface includes changelog, support, sandbox, documentation, authentication, getting-started guide, pricing, and 28 more developer resources.'
plans:
- name: Google AdSense Management Plans Pricing
  plan_count: 0
  slug: google-adsense-plans-pricing
random_paper: 21
rate_limits:
- limit_count: 6
  name: Google AdSense Management Rate Limits
  slug: google-adsense-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Google AdSense Management — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: google-adsense-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 111
  extends:
  - spectral:oas
  name: Google AdSense Management API Rules
  rule_count: 70
  severity_counts:
    error: 56
    hint: 0
    info: 6
    warn: 8
  slug: google-adsense-rules
scopes:
- name: Google AdSense Management Scopes
  scope_count: 2
  slug: google-adsense-scopes
  summary_line: 2 scopes · authorizationCode
score:
  band: strong
  composite: 55.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.93
      facet: regulatory
      mean: 15.1
      score: 41.3
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 52.44
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 55.67
  coverage:
    artifact_dirs: 35
    catalog_earned: 71.2
    catalog_earned_first_party: 12.0
    catalog_gap: 43.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 22.0
    contract_quality: 76.6
    developer_ergonomics: 46.5
    discoverability: 83.9
    operational_transparency: 57.1
  previous_composite: 55.7
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 2
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 41.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/google-adsense/google-adsense-2026-06-20T182008.png
security:
- kind: authentication
  name: Google AdSense Management Authentication
  slug: google-adsense-authentication
  summary_line: apiKey/oauth2 · 2 schemes
- kind: domain-security
  name: Google AdSense Management Domain Security
  slug: google-adsense-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Google AdSense Management Vulnerability Disclosure
  slug: google-adsense-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: google-adsense
tags:
- Ad Units
- AD Sense
- Advertising
- Monetization
- Publishers
- Reports
- Revenue
website: https://www.google.com/
---
