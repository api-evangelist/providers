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
  - scopes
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
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 34.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 3
  human_in_the_loop: 0
  name: Google Keep Agentic Access
  operation_count: 5
  slug: google-keep-agentic-access
  summary_line: 5 operations · 3 acting
api_count: 2
apis:
- baseURL: https://keep.googleapis.com
  baseurl_source: declared
  description: The Notes API from Google Keep — 1 operation(s) for notes.
  name: Google Keep Notes API
  slug: google-keep-notes-api
- baseURL: https://keep.googleapis.com
  baseurl_source: declared
  description: The Keep Media API from Google Keep — 1 operation(s) for keep media.
  name: Google Keep Keep Media API
  slug: google-keep-media-api
artifact_total: 19
collections:
- collection_type: open
  name: Google Keep Google Keep API API
  slug: open-google-keep-google-keep-api-api
- collection_type: open
  name: Google Keep Google Keep API Notes API
  slug: open-google-keep-notes-api
- collection_type: open
  name: Google Keep Google Keep API Permissions:batchCreate API
  slug: open-google-keep-permissions-batchcreate-api
- collection_type: open
  name: Google Keep Google Keep API Permissions:batchDelete API
  slug: open-google-keep-permissions-batchdelete-api
common:
- group: design
  href: https://artifacts.apis.io/google-keep/rules/google-keep-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/google-keep-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/google-keep/rules/google-keep-rules.yml
  title: ''
  type: Spectral
  url: rules/google-keep-rules.yml
- group: design
  href: https://artifacts.apis.io/google-keep/rules/google-keep-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/google-keep-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/google-keep/json-ld/google-keep-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/google-keep-context.jsonld
- group: design
  href: https://artifacts.apis.io/google-keep/vocabulary/google-keep-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/google-keep-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/google-keep/data-model/google-keep-data-model.yml
  title: ''
  type: DataModel
  url: data-model/google-keep-data-model.yml
- group: design
  href: https://artifacts.apis.io/google-keep/conventions/google-keep-conventions.yml
  title: ''
  type: Conventions
  url: conventions/google-keep-conventions.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://www.google.com/appsstatus/dashboard/
- group: design
  href: https://artifacts.apis.io/google-keep/lifecycle/google-keep-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/google-keep-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/google-keep/errors/google-keep-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/google-keep-problem-types.yml
- group: design
  href: https://artifacts.apis.io/google-keep/conformance/google-keep-conformance.yml
  title: ''
  type: Conformance
  url: conformance/google-keep-conformance.yml
- group: other
  href: https://artifacts.apis.io/google-keep/overlays/google-keep-notes-api-certification-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/google-keep-notes-api-certification-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/google-keep/llms/google-keep-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/google-keep-llms.txt
- group: auth
  href: https://artifacts.apis.io/google-keep/well-known/google-keep-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/google-keep-security.txt
- group: agent
  href: https://artifacts.apis.io/google-keep/well-known/google-keep-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/google-keep-well-known.yml
- group: other
  href: https://artifacts.apis.io/google-keep/hosts/google-keep-hosts.yml
  title: ''
  type: Hosts
  url: hosts/google-keep-hosts.yml
- group: build
  href: https://artifacts.apis.io/google-keep/integrations/google-keep-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/google-keep-integration-edges.yml
- group: build
  href: https://artifacts.apis.io/google-keep/packages/google-keep-packages.yml
  title: ''
  type: SDKs
  url: packages/google-keep-packages.yml
- group: build
  href: https://artifacts.apis.io/google-keep/packages/google-keep-packages.yml
  title: ''
  type: Packages
  url: packages/google-keep-packages.yml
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
  url: https://accounts.google.com/v3/signin/identifier?continue=https://docs.google.com/&emr=1&followup=https://docs.google.com/&osid=1&passive=1209600&flowName=GlifWebSignIn&flowEntry=ServiceLogin&dsh=S-469134422:1794455803379121
- group: docs
  title: ''
  type: Documentation
  url: https://developers.google.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developers.googleblog.com/
- group: auth
  href: https://artifacts.apis.io/google-keep/scopes/google-keep-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/google-keep-scopes.yml
- group: auth
  href: https://artifacts.apis.io/google-keep/authentication/google-keep-authentication.yml
  title: ''
  type: Authentication
  url: authentication/google-keep-authentication.yml
- group: commercial
  href: https://artifacts.apis.io/google-keep/plans/google-keep-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/google-keep-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/google-keep/rate-limits/google-keep-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/google-keep-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/google-keep/finops/google-keep-finops.yml
  title: ''
  type: FinOps
  url: finops/google-keep-finops.yml
- group: company
  title: ''
  type: Website
  url: https://www.google.com/
- group: agent
  href: https://artifacts.apis.io/google-keep/agentic-access/google-keep-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/google-keep-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/google-keep/security/google-keep-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/google-keep-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/google-keep/security/google-keep-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/google-keep-domain-security.yml
- group: start
  title: ''
  type: GettingStarted
  url: https://developers.google.com/workspace/keep/api/guides
- group: commercial
  title: ''
  type: Pricing
  url: https://workspace.google.com/pricing
- group: design
  href: https://artifacts.apis.io/google-keep/json-ld/json-ld.jsonld
  title: ''
  type: JSONLD
  url: json-ld/json-ld.jsonld
- group: company
  title: ''
  type: Blog
  url: https://workspaceupdates.googleblog.com/feeds/posts/default/-/Google%20Keep
created: '2026-03-13'
description: The Google Keep API provides programmatic access to Google Keep notes for enterprise administrators. It enables creating, listing, retrieving, and deleting notes, downloading note attachments, and managing note permissions. The API is designed for enterprise use cases where administrators need to manage Keep notes across their organization.
finops:
- has_sources: false
  method: generated
  name: Google Keep Finops
  primary_unit: request
  service_category: API
  slug: google-keep-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/google-keep.png
jsonld:
- class_count: 15
  name: Google Keep Context
  property_count: 28
  slug: google-keep-context
- class_count: 4
  name: Json Ld Context
  property_count: 3
  slug: json-ld
layout: provider
modified: '2026-09-16'
name: Google Keep
nav: Providers
network: true
overview: 'Google Keep is listed with 2 APIs on the [APIs.io](https://apis.io/) network: Notes API and Keep Media API. Tagged areas include Google, Google Workspace, Notes, Organization, and Productivity.


  The Google Keep catalog on APIs.io includes 2 JSON-LD contexts and 3 Spectral governance rulesets.


  Google Keep''s developer surface includes sandbox, documentation, authentication, getting-started guide, pricing, engineering blog, and 32 more developer resources.'
plans:
- name: Google Keep Plans Pricing
  plan_count: 3
  slug: google-keep-plans-pricing
random_paper: 23
rate_limits:
- limit_count: 5
  name: Google Keep Rate Limits
  slug: google-keep-rate-limits
rules:
- authorship: generated
  effective_rule_count: 6
  extends: []
  name: Google Keep — jsonschema rules
  rule_count: 6
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 4
  slug: google-keep-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 105
  extends:
  - spectral:oas
  name: Google Keep API Rules
  rule_count: 64
  severity_counts:
    error: 62
    hint: 0
    info: 1
    warn: 1
  slug: google-keep-rules
- authorship: generated
  effective_rule_count: 57
  extends:
  - spectral:oas
  name: Google Keep API Rules
  rule_count: 16
  severity_counts:
    error: 10
    hint: 0
    info: 2
    warn: 4
  slug: google-keep-spectral-rules
scopes:
- name: Google Keep Scopes
  scope_count: 2
  slug: google-keep-scopes
  summary_line: 2 scopes · authorizationCode
score:
  band: strong
  composite: 55.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.38
      facet: regulatory
      mean: 15.1
      score: 37.6
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 53.28
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 55.95
  coverage:
    artifact_dirs: 33
    catalog_earned: 65.2
    catalog_earned_first_party: 0.0
    catalog_gap: 49.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 34.0
    contract_governance: 22.0
    contract_quality: 79.2
    developer_ergonomics: 58.1
    discoverability: 83.9
    operational_transparency: 31.0
  previous_composite: 55.9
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
    score: 37.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/google-keep/google-keep-2026-06-20T182208.png
security:
- kind: authentication
  name: Google Keep Authentication
  slug: google-keep-authentication
  summary_line: apiKey/oauth2 · 2 schemes
- kind: domain-security
  name: Google Keep Domain Security
  slug: google-keep-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Google Keep Vulnerability Disclosure
  slug: google-keep-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: google-keep
tags:
- Google
- Google Workspace
- Notes
- Organization
- Productivity
website: https://www.google.com/
---
