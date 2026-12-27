---
access_model:
  confidence: high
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
  - rate-limits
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
    auth_clarity: negotiable
    cli: na
    consent_identity: false
    delegated_identity: documented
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
  score: 31.4
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 3
  human_in_the_loop: 0
  name: Zoho Sign Agentic Access
  operation_count: 9
  slug: zoho-sign-agentic-access
  summary_line: 9 operations · 3 acting
api_count: 1
apis:
- baseURL: https://sign.zoho.com/api/v1
  baseurl_source: declared
  description: The Accounts API from Zoho Sign — 1 operation(s) for accounts.
  name: Zoho Sign Accounts API
  slug: zoho-sign-accounts-api
- baseURL: https://sign.zoho.com/api/v1
  baseurl_source: declared
  description: The Requests API from Zoho Sign — 2 operation(s) for requests.
  name: Zoho Sign Requests API
  slug: zoho-sign-requests-api
- baseURL: https://sign.zoho.com/api/v1
  baseurl_source: declared
  description: The Templates API from Zoho Sign — 2 operation(s) for templates.
  name: Zoho Sign Templates API
  slug: zoho-sign-templates-api
- baseURL: https://sign.zoho.com/api/v1
  baseurl_source: declared
  description: The Users API from Zoho Sign — 1 operation(s) for users.
  name: Zoho Sign Users API
  slug: zoho-sign-users-api
artifact_total: 24
collections:
- collection_type: open
  name: Zoho Sign Accounts API
  slug: open-zoho-sign-accounts-api
- collection_type: open
  name: Zoho Sign Accounts Requests API
  slug: open-zoho-sign-requests-api
- collection_type: open
  name: Zoho Sign Accounts Templates API
  slug: open-zoho-sign-templates-api
- collection_type: open
  name: Zoho Sign Accounts Users API
  slug: open-zoho-sign-users-api
common:
- group: design
  href: https://artifacts.apis.io/zoho-sign/rules/zoho-sign-rules.yml
  title: ''
  type: Spectral
  url: rules/zoho-sign-rules.yml
- group: design
  href: https://artifacts.apis.io/zoho-sign/rules/zoho-sign-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/zoho-sign-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/zoho-sign/json-ld/zoho-sign-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/zoho-sign-context.jsonld
- group: design
  href: https://artifacts.apis.io/zoho-sign/vocabulary/zoho-sign-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/zoho-sign-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/zoho-sign/data-model/zoho-sign-data-model.yml
  title: ''
  type: DataModel
  url: data-model/zoho-sign-data-model.yml
- group: design
  href: https://artifacts.apis.io/zoho-sign/conventions/zoho-sign-conventions.yml
  title: ''
  type: Conventions
  url: conventions/zoho-sign-conventions.yml
- group: auth
  title: ''
  type: Security
  url: https://bugbounty.zohocorp.com/bb/info
- group: design
  href: https://artifacts.apis.io/zoho-sign/errors/zoho-sign-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/zoho-sign-error-codes.yml
- group: design
  href: https://artifacts.apis.io/zoho-sign/errors/zoho-sign-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/zoho-sign-problem-types.yml
- group: design
  href: https://artifacts.apis.io/zoho-sign/conformance/zoho-sign-conformance.yml
  title: ''
  type: Conformance
  url: conformance/zoho-sign-conformance.yml
- group: agent
  href: https://artifacts.apis.io/zoho-sign/llms/zoho-sign-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/zoho-sign-llms.txt
- group: auth
  href: https://artifacts.apis.io/zoho-sign/well-known/zoho-sign-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/zoho-sign-security.txt
- group: agent
  href: https://artifacts.apis.io/zoho-sign/well-known/zoho-sign-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/zoho-sign-well-known.yml
- group: other
  href: https://artifacts.apis.io/zoho-sign/hosts/zoho-sign-hosts.yml
  title: ''
  type: Hosts
  url: hosts/zoho-sign-hosts.yml
- group: build
  href: https://artifacts.apis.io/zoho-sign/integrations/zoho-sign-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/zoho-sign-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/zoho-sign/vendors/zoho-sign-vendors.yml
  title: ''
  type: Vendors
  url: vendors/zoho-sign-vendors.yml
- group: build
  href: https://artifacts.apis.io/zoho-sign/packages/zoho-sign-packages.yml
  title: ''
  type: SDKs
  url: packages/zoho-sign-packages.yml
- group: build
  href: https://artifacts.apis.io/zoho-sign/packages/zoho-sign-packages.yml
  title: ''
  type: Packages
  url: packages/zoho-sign-packages.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.zoho.com/terms.html
- group: operate
  title: ''
  type: Support
  url: https://help.zoho.com/portal/en/home
- group: start
  title: ''
  type: SignUp
  url: https://www.zoho.com/signup.html
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.zoho.com/privacy.html
- group: start
  title: ''
  type: DeveloperPortal
  url: https://www.zoho.com/zia/developers/
- group: start
  title: ''
  type: GettingStarted
  url: https://help.zoho.com/portal/en/kb/mail/getting-started-with-zoho-mail/articles/zoho-mail-as-imap-in-iphone-ipad-apple-client
- group: agent
  href: https://artifacts.apis.io/zoho-sign/agentic-access/zoho-sign-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/zoho-sign-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/zoho-sign/security/zoho-sign-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/zoho-sign-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/zoho-sign/security/zoho-sign-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/zoho-sign-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/zoho-sign/authentication/zoho-sign-authentication.yml
  title: ''
  type: Authentication
  url: authentication/zoho-sign-authentication.yml
- group: auth
  href: https://artifacts.apis.io/zoho-sign/scopes/zoho-sign-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/zoho-sign-scopes.yml
- group: company
  title: ''
  type: Website
  url: https://www.zoho.com/sign/
- group: docs
  title: ''
  type: Documentation
  url: https://www.zoho.com/sign/api/introduction.html
- group: build
  title: ''
  type: GitHubOrg
  url: https://github.com/zoho
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/zohosign
- group: company
  title: ''
  type: Blog
  url: https://www.zoho.com/blog/sign/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.zoho.com/sign/pricing.html
- group: operate
  title: ''
  type: StatusPage
  url: https://status.zoho.com/
- group: other
  title: ''
  type: X
  url: https://twitter.com/ZohoSign
- group: commercial
  href: https://artifacts.apis.io/zoho-sign/plans/zoho-sign-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/zoho-sign-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/zoho-sign/rate-limits/zoho-sign-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/zoho-sign-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/zoho-sign/finops/zoho-sign-finops.yml
  title: ''
  type: FinOps
  url: finops/zoho-sign-finops.yml
created: '2026-06-13'
description: Zoho Sign is a cloud-based electronic signature platform that provides a REST API for sending documents for signature, managing templates, tracking signing status, and automating signature workflows. The API supports OAuth 2.0 authentication and enables developers to create envelopes, manage recipients, configure signing fields, trigger bulk sends, and retrieve audit trails programmatically. Over 25,000 envelopes are sent daily through Zoho Sign APIs, covering use cases from simple document signing to embedded signing, in-person signing, and enterprise compliance workflows including 21 CFR Part 11 and QES.
examples:
- key_count: 5
  name: Create Request
  slug: create-request
- key_count: 5
  name: List Requests
  slug: list-requests
- key_count: 4
  name: List Templates
  slug: list-templates
finops:
- has_sources: false
  method: generated
  name: Zoho Sign Finops
  primary_unit: ''
  service_category: ''
  slug: zoho-sign-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/zoho-sign.png
json_schemas:
- name: Zoho Sign API Schemas
  property_count: 0
  slug: zoho-sign
jsonld:
- class_count: 1
  name: Zoho Sign Context
  property_count: 3
  slug: zoho-sign-context
- class_count: 0
  name: Zoho Sign Context
  property_count: 0
  slug: zoho-sign
layout: provider
modified: '2026-06-13'
name: Zoho Sign
nav: Providers
network: true
overview: 'Zoho Sign publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 4 APIs, including Accounts API, Requests API, Templates API, and 1 more. Tagged areas include E-Signature, Document Management, Digital Signature, Signature Workflows, and Templates.


  The Zoho Sign catalog on APIs.io includes 2 JSON-LD contexts and 2 Spectral governance rulesets.


  Zoho Sign''s developer surface includes support, signup flow, getting-started guide, authentication, documentation, engineering blog, pricing, and 33 more developer resources.'
plans:
- name: Zoho Sign Plans Pricing
  plan_count: 5
  slug: zoho-sign-plans-pricing
random_paper: 6
rate_limits:
- limit_count: 3
  name: Zoho Sign Rate Limits
  slug: zoho-sign-rate-limits
rules:
- authorship: generated
  effective_rule_count: 6
  extends: []
  name: Zoho Sign — jsonschema rules
  rule_count: 6
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 5
  slug: zoho-sign-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 94
  extends:
  - spectral:oas
  name: Zoho Sign API Rules
  rule_count: 53
  severity_counts:
    error: 51
    hint: 0
    info: 1
    warn: 1
  slug: zoho-sign-rules
scopes:
- name: Zoho Sign Scopes
  scope_count: 3
  slug: zoho-sign-scopes
  summary_line: 3 scopes · authorizationCode
score:
  band: strong
  composite: 60.3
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
    base: 57.1
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 60.33
  coverage:
    artifact_dirs: 31
    catalog_earned: 71.8
    catalog_earned_first_party: 24.0
    catalog_gap: 43.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 58.1
    developer_ergonomics: 55.8
    discoverability: 83.9
    operational_transparency: 61.9
  previous_composite: 60.3
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 4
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
screenshot: https://apis.io/screenshots/zoho-sign/zoho-sign-2026-06-20T201947.png
security:
- kind: authentication
  name: Zoho Sign Authentication
  slug: zoho-sign-authentication
  summary_line: oauth2 · 1 scheme
- kind: domain-security
  name: Zoho Sign Domain Security
  slug: zoho-sign-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Zoho Sign Vulnerability Disclosure
  slug: zoho-sign-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: zoho-sign
tags:
- E-Signature
- Document Management
- Digital Signature
- Signature Workflows
- Templates
- Compliance
website: https://www.zoho.com/sign/
---
