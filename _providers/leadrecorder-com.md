---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Paid · Self-serve signup
  onboarding: self-serve
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 32.4
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: API for Lead Recorder providing endpoints for lead data ingestion and webhook integrations.
  name: Lead Recorder API
  slug: lead-recorder-api
- description: 'Lead Recorder API as documented publicly: 5 operations. Contract generated from the documentation by API Evangelist (2026-11-15); not the provider''s own document.'
  name: Lead Recorder API
  slug: leadrecorder-com-api
artifact_total: 15
common:
- group: commercial
  href: https://artifacts.apis.io/leadrecorder-com/plans/leadrecorder-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/leadrecorder-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/leadrecorder-com/rules/leadrecorder-com-rules.yml
  title: ''
  type: Spectral
  url: rules/leadrecorder-com-rules.yml
- group: design
  href: https://artifacts.apis.io/leadrecorder-com/json-ld/leadrecorder-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/leadrecorder-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/leadrecorder-com/vocabulary/leadrecorder-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/leadrecorder-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/leadrecorder-com/data-model/leadrecorder-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/leadrecorder-com-data-model.yml
- group: auth
  title: ''
  type: Compliance
  url: https://www.leadrecorder.com/security
- group: auth
  href: https://artifacts.apis.io/leadrecorder-com/authentication/leadrecorder-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/leadrecorder-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/leadrecorder-com/conformance/leadrecorder-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/leadrecorder-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/leadrecorder-com/llms/leadrecorder-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/leadrecorder-com-llms.txt
- group: auth
  href: https://artifacts.apis.io/leadrecorder-com/well-known/leadrecorder-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/leadrecorder-com-security.txt
- group: auth
  href: https://artifacts.apis.io/leadrecorder-com/well-known/leadrecorder-com-mcp-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/leadrecorder-com-mcp-security.txt
- group: auth
  href: https://artifacts.apis.io/leadrecorder-com/well-known/leadrecorder-com-leadrecorder-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/leadrecorder-com-leadrecorder-security.txt
- group: agent
  href: https://artifacts.apis.io/leadrecorder-com/well-known/leadrecorder-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/leadrecorder-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/leadrecorder-com/hosts/leadrecorder-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/leadrecorder-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/leadrecorder-com/vendors/leadrecorder-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/leadrecorder-com-vendors.yml
- group: auth
  title: ''
  type: Security
  url: https://www.leadrecorder.com/security
- group: start
  title: ''
  type: Login
  url: https://www.leadrecorder.com/login
- group: operate
  title: ''
  type: ChangeLog
  url: https://www.leadrecorder.com/changelog
- group: auth
  href: https://artifacts.apis.io/leadrecorder-com/security/leadrecorder-com-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/leadrecorder-com-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/leadrecorder-com/security/leadrecorder-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/leadrecorder-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/leadrecorder-com/security/leadrecorder-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/leadrecorder-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://leadrecorder.com/
- group: docs
  title: ''
  type: Documentation
  url: https://www.leadrecorder.com/docs
- group: commercial
  title: ''
  type: Pricing
  url: https://www.leadrecorder.com/pricing
- group: company
  title: ''
  type: Blog
  url: https://www.leadrecorder.com/blog
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.leadrecorder.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.leadrecorder.com/privacy
coverage:
  detail: Documentation pages exist but no OpenAPI, GraphQL, AsyncAPI, or other machine‑readable contract was found.
  evidence:
  - status: 200
    url: https://www.leadrecorder.com/docs
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-15'
description: Lead Recorder is a marketing attribution tool that tracks which Google Ads, SEO keywords, social posts, and other channels generate website leads and calls. It provides detailed source analytics without requiring GA4, helping businesses understand and optimize their lead generation efforts.
image: https://www.leadrecorder.com/opengraph-image?260a29168b6603db
json_schemas:
- name: GetApiZapierAuthTestResponse
  property_count: 1
  slug: leadrecorder-com-get-api-zapier-auth-test-response
- name: GetApiZapierLeadsResponse
  property_count: 21
  slug: leadrecorder-com-get-api-zapier-leads-response
- name: GetApiZapierSitesResponse
  property_count: 3
  slug: leadrecorder-com-get-api-zapier-sites-response
- name: PostApiWixSiteRequest
  property_count: 2
  slug: leadrecorder-com-post-api-wix-site-request
- name: PostApiWixSiteResponse
  property_count: 2
  slug: leadrecorder-com-post-api-wix-site-response
- name: PostApiZapierAuthTestRequest
  property_count: 2
  slug: leadrecorder-com-post-api-zapier-auth-test-request
jsonld:
- class_count: 7
  name: Leadrecorder Com Context
  property_count: 25
  slug: leadrecorder-com-context
layout: provider
modified: '2026-11-15'
name: Lead Recorder
nav: Providers
network: true
overview: 'Lead Recorder is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Marketing, Attribution, Lead Tracking, Software-as-a-Service, and Analytics.


  The Lead Recorder catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Lead Recorder''s developer surface includes authentication, changelog, documentation, pricing, engineering blog, and 22 more developer resources.'
plans:
- name: Lead Recorder Plans Pricing
  plan_count: 3
  slug: leadrecorder-com-plans-pricing
random_paper: 24
rules:
- authorship: generated
  effective_rule_count: 87
  extends:
  - spectral:oas
  name: Lead Recorder API Rules
  rule_count: 46
  severity_counts:
    error: 44
    hint: 0
    info: 1
    warn: 1
  slug: leadrecorder-com-rules
score:
  band: developing
  composite: 44.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.08
      facet: regulatory
      mean: 15.1
      score: 35.6
      weight: 0.15
    base: 41.28
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 44.35
  coverage:
    artifact_dirs: 22
    catalog_earned: 69.8
    catalog_earned_first_party: 12.0
    catalog_gap: 45.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 74.5
    contract_governance: 35.6
    contract_quality: 27.4
    developer_ergonomics: 23.3
    discoverability: 75.0
    operational_transparency: 23.8
  previous_composite: 44.4
  provenance:
    conformance: first-party
    contracts:
      callable: 0.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 35.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/leadrecorder-com/leadrecorder-com-2026-12-08T224139.png
security:
- kind: authentication
  name: Lead Recorder Authentication
  slug: leadrecorder-com-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Lead Recorder Domain Security
  slug: leadrecorder-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Lead Recorder Vulnerability Disclosure
  slug: leadrecorder-com-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: Lead Recorder Trust Center
  slug: leadrecorder-com-trust-center
  summary_line: GDPR
slug: leadrecorder-com
tags:
- Marketing
- Attribution
- Lead Tracking
- Software-as-a-Service
- Analytics
website: https://leadrecorder.com/
---
