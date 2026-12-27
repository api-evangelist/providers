---
access_model:
  confidence: medium
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - finops
  - authentication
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
  score: 35.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 16
  human_in_the_loop: 0
  name: Google Blogger Agentic Access
  operation_count: 33
  slug: google-blogger-agentic-access
  summary_line: 33 operations · 16 acting
api_count: 8
apis:
- baseURL: https://www.googleapis.com/blogger/v3
  baseurl_source: declared
  description: The Blogs API from Google Blogger — 8 operation(s) for blogs.
  name: Google Blogger Blogs API
  slug: google-blogger-blogs-api
- baseURL: https://www.googleapis.com/blogger/v3
  baseurl_source: declared
  description: The Users API from Google Blogger — 2 operation(s) for users.
  name: Google Blogger Users API
  slug: google-blogger-users-api
- baseURL: https://blogger.googleapis.com
  baseurl_source: declared
  description: The Comments API from Google Blogger — 6 operation(s) for comments.
  name: Google Blogger Comments API
  slug: google-blogger-comments-api
- baseURL: https://blogger.googleapis.com
  baseurl_source: declared
  description: The Pages API from Google Blogger — 4 operation(s) for pages.
  name: Google Blogger Pages API
  slug: google-blogger-pages-api
- baseURL: https://blogger.googleapis.com
  baseurl_source: declared
  description: The Posts API from Google Blogger — 6 operation(s) for posts.
  name: Google Blogger Posts API
  slug: google-blogger-posts-api
- baseURL: https://blogger.googleapis.com
  baseurl_source: declared
  description: The Blogger Blog User Infos API from Google Blogger — 1 operation(s) for blogger blog user infos.
  name: Google Blogger Blogger Blog User Infos API
  slug: google-blogger-blog-user-infos-api
- baseURL: https://blogger.googleapis.com
  baseurl_source: declared
  description: The Blogger Page Views API from Google Blogger — 1 operation(s) for blogger page views.
  name: Google Blogger Blogger Page Views API
  slug: google-blogger-page-views-api
- baseURL: https://blogger.googleapis.com
  baseurl_source: declared
  description: The Blogger Post User Infos API from Google Blogger — 2 operation(s) for blogger post user infos.
  name: Google Blogger Blogger Post User Infos API
  slug: google-blogger-post-user-infos-api
artifact_total: 24
collections:
- collection_type: open
  name: Google Blogger API
  slug: open-blogger
- collection_type: open
  name: Google Blogger Blogs API
  slug: open-google-blogger-blogs-api
- collection_type: open
  name: Google Blogger Blogs Users API
  slug: open-google-blogger-users-api
common:
- group: other
  href: https://artifacts.apis.io/google-blogger/capabilities/google-blogger-capability-edges.yml
  title: Google Blogger Business Capability Map
  type: CapabilityMap
  url: capabilities/google-blogger-capability-edges.yml
- group: design
  href: https://artifacts.apis.io/google-blogger/conventions/google-blogger-conventions.yml
  title: ''
  type: Conventions
  url: conventions/google-blogger-conventions.yml
- group: agent
  href: https://artifacts.apis.io/google-blogger/llms/google-blogger-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/google-blogger-llms.txt
- group: auth
  href: https://artifacts.apis.io/google-blogger/well-known/google-blogger-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/google-blogger-security.txt
- group: design
  href: https://artifacts.apis.io/google-blogger/rules/google-blogger-rules.yml
  title: ''
  type: Spectral
  url: rules/google-blogger-rules.yml
- group: design
  href: https://artifacts.apis.io/google-blogger/rules/google-blogger-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/google-blogger-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/google-blogger/json-ld/google-blogger-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/google-blogger-context.jsonld
- group: design
  href: https://artifacts.apis.io/google-blogger/vocabulary/google-blogger-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/google-blogger-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/google-blogger/data-model/google-blogger-data-model.yml
  title: ''
  type: DataModel
  url: data-model/google-blogger-data-model.yml
- group: design
  href: https://artifacts.apis.io/google-blogger/lifecycle/google-blogger-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/google-blogger-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/google-blogger/errors/google-blogger-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/google-blogger-problem-types.yml
- group: design
  href: https://artifacts.apis.io/google-blogger/conformance/google-blogger-conformance.yml
  title: ''
  type: Conformance
  url: conformance/google-blogger-conformance.yml
- group: agent
  href: https://artifacts.apis.io/google-blogger/well-known/google-blogger-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/google-blogger-well-known.yml
- group: other
  href: https://artifacts.apis.io/google-blogger/hosts/google-blogger-hosts.yml
  title: ''
  type: Hosts
  url: hosts/google-blogger-hosts.yml
- group: build
  href: https://artifacts.apis.io/google-blogger/packages/google-blogger-packages.yml
  title: ''
  type: SDKs
  url: packages/google-blogger-packages.yml
- group: build
  href: https://artifacts.apis.io/google-blogger/packages/google-blogger-packages.yml
  title: ''
  type: Packages
  url: packages/google-blogger-packages.yml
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
- group: start
  title: ''
  type: Login
  url: https://accounts.google.com/v3/signin/identifier?continue=https://docs.google.com/&emr=1&followup=https://docs.google.com/&osid=1&passive=1209600&flowName=GlifWebSignIn&flowEntry=ServiceLogin&dsh=S86639944:1794444120844644
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developers.googleblog.com/
- group: commercial
  href: https://artifacts.apis.io/google-blogger/finops/google-blogger-finops.yml
  title: ''
  type: FinOps
  url: finops/google-blogger-finops.yml
- group: company
  title: ''
  type: Website
  url: https://www.google.com/
- group: docs
  title: ''
  type: Documentation
  url: https://developers.google.com/blogger
- group: docs
  title: ''
  type: APIReference
  url: https://developers.google.com/blogger/docs/3.0/reference
- group: commercial
  title: ''
  type: TermsOfService
  url: https://developers.google.com/blogger/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://policies.google.com/privacy
- group: agent
  href: https://artifacts.apis.io/google-blogger/agentic-access/google-blogger-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/google-blogger-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/google-blogger/security/google-blogger-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/google-blogger-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/google-blogger/security/google-blogger-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/google-blogger-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/google-blogger/authentication/google-blogger-authentication.yml
  title: ''
  type: Authentication
  url: authentication/google-blogger-authentication.yml
- group: auth
  href: https://artifacts.apis.io/google-blogger/scopes/google-blogger-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/google-blogger-scopes.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/blogger
- group: start
  title: ''
  type: GettingStarted
  url: https://developers.google.com/blogger/docs/3.0/getting_started
- group: design
  href: https://artifacts.apis.io/google-blogger/json-ld/blogger.jsonld
  title: ''
  type: JSONLD
  url: json-ld/blogger.jsonld
created: '2026-03-13'
description: The Google Blogger API v3 allows you to integrate Blogger content with your application. You can create, read, update, and delete blogs, posts, pages, comments, and user information using RESTful operations with OAuth 2.0 authentication.
finops:
- has_sources: false
  method: generated
  name: Google Blogger Finops
  primary_unit: request
  service_category: API
  slug: google-blogger-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/google-blogger.png
json_schemas:
- name: Blogger Post
  property_count: 13
  slug: blogger
jsonld:
- class_count: 16
  name: Blogger Context
  property_count: 3
  slug: blogger
- class_count: 19
  name: Google Blogger Context
  property_count: 44
  slug: google-blogger-context
layout: provider
modified: '2026-05-19'
name: Google Blogger
nav: Providers
network: true
overview: 'Google Blogger is listed with 8 APIs on the [APIs.io](https://apis.io/) network, including Blogs API, Users API, Comments API, and 5 more. Tagged areas include Blogging, CMS, Comments, Google, and Pages.


  The Google Blogger catalog on APIs.io includes 2 JSON-LD contexts and 2 Spectral governance rulesets.


  Google Blogger''s developer surface includes support, sandbox, documentation, API reference, authentication, getting-started guide, and 29 more developer resources.'
plans:
- name: Google Blogger Plans Pricing
  plan_count: 0
  slug: google-blogger-plans-pricing
random_paper: 20
rate_limits:
- limit_count: 0
  name: Google Blogger Rate Limits
  slug: google-blogger-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Google Blogger — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: google-blogger-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 100
  extends:
  - spectral:oas
  name: Google Blogger API Rules
  rule_count: 59
  severity_counts:
    error: 53
    hint: 0
    info: 1
    warn: 5
  slug: google-blogger-rules
scopes:
- name: Google Blogger Scopes
  scope_count: 2
  slug: google-blogger-scopes
  summary_line: 2 scopes · authorizationCode
score:
  band: developing
  composite: 52.9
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
    base: 49.71
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 52.93
  coverage:
    artifact_dirs: 33
    catalog_earned: 62.2
    catalog_earned_first_party: 0.0
    catalog_gap: 52.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 22.0
    contract_quality: 75.2
    developer_ergonomics: 62.8
    discoverability: 89.3
    operational_transparency: 9.5
  previous_composite: 52.9
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 8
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
screenshot: https://apis.io/screenshots/google-blogger/google-blogger-2026-06-20T182025.png
security:
- kind: authentication
  name: Google Blogger Authentication
  slug: google-blogger-authentication
  summary_line: apiKey/oauth2 · 2 schemes
- kind: domain-security
  name: Google Blogger Domain Security
  slug: google-blogger-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Google Blogger Vulnerability Disclosure
  slug: google-blogger-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: google-blogger
tags:
- Blogging
- CMS
- Comments
- Google
- Pages
- Posts
- Publishing
website: https://www.google.com/
---
