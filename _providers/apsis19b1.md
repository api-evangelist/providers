---
access_model:
  confidence: low
  label: Paid
  onboarding: unknown
  pricing: paid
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
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 27.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 2
  human_in_the_loop: 0
  name: Apsis19b1 Agentic Access
  operation_count: 4
  slug: apsis19b1-agentic-access
  summary_line: 4 operations · 2 acting
api_count: 2
apis:
- baseURL: https://api.apsis.one
  baseurl_source: declared
  description: The Audience API from Apsis19b1 — 3 operation(s) for audience.
  name: Apsis19b1 Audience API
  phrasing_intents:
  - id: get_audience_keyspaces
    intent: List audience keyspaces
    question: Which audience keyspaces exist for my profiles?
  - id: delete_audience_keyspaces_keyspaceDiscriminator_profiles_profileKey
    intent: Permanently delete a profile
    question: How do I permanently delete a profile and all its consents and events?
  - id: put_audience_keyspaces_keyspaceDiscriminator_profiles_profileKey_locks
    intent: Lock and delete a profile
    question: Can I lock a profile so its data is permanently deleted?
  phrasing_ops: 3
  slug: apsis19b1-audience-api
- baseURL: https://api.apsis.one
  baseurl_source: declared
  description: The Oauth API from Apsis19b1 — 1 operation(s) for oauth.
  name: Apsis19b1 OAuth API
  phrasing_intents:
  - id: get_oauth_token
    intent: Get an OAuth access token
    question: How do I exchange an authorization code for an access token?
  phrasing_ops: 1
  slug: apsis19b1-oauth-api
artifact_total: 11
common:
- group: agent
  href: https://artifacts.apis.io/apsis19b1/agentic-access/apsis19b1-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/apsis19b1-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/apsis19b1/finops/apsis19b1-finops.yml
  title: ''
  type: FinOps
  url: finops/apsis19b1-finops.yml
- group: auth
  href: https://artifacts.apis.io/apsis19b1/well-known/apsis19b1-apsispro-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/apsis19b1-apsispro-security.txt
- group: build
  href: https://artifacts.apis.io/apsis19b1/integrations/apsis19b1-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/apsis19b1-integration-edges.yml
- group: company
  title: ''
  type: BlogRSS
  url: https://www.apsis.com/rss.xml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.apsis.com/terms-conditions-sale
- group: commercial
  title: ''
  type: Pricing
  url: https://www.apsis.com/price-calculator
- group: commercial
  href: https://artifacts.apis.io/apsis19b1/plans/apsis19b1-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/apsis19b1-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/apsis19b1/rules/apsis19b1-rules.yml
  title: ''
  type: Spectral
  url: rules/apsis19b1-rules.yml
- group: design
  href: https://artifacts.apis.io/apsis19b1/json-ld/apsis19b1-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/apsis19b1-context.jsonld
- group: design
  href: https://artifacts.apis.io/apsis19b1/vocabulary/apsis19b1-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/apsis19b1-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/apsis19b1/data-model/apsis19b1-data-model.yml
  title: ''
  type: DataModel
  url: data-model/apsis19b1-data-model.yml
- group: auth
  title: ''
  type: Compliance
  url: https://www.apsis.com/security
- group: design
  href: https://artifacts.apis.io/apsis19b1/conformance/apsis19b1-conformance.yml
  title: ''
  type: Conformance
  url: conformance/apsis19b1-conformance.yml
- group: agent
  href: https://artifacts.apis.io/apsis19b1/llms/apsis19b1-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/apsis19b1-llms.txt
- group: auth
  href: https://artifacts.apis.io/apsis19b1/well-known/apsis19b1-helpdesk-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/apsis19b1-helpdesk-security.txt
- group: auth
  href: https://artifacts.apis.io/apsis19b1/well-known/apsis19b1-help-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/apsis19b1-help-security.txt
- group: agent
  href: https://artifacts.apis.io/apsis19b1/well-known/apsis19b1-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/apsis19b1-well-known.yml
- group: other
  href: https://artifacts.apis.io/apsis19b1/hosts/apsis19b1-hosts.yml
  title: ''
  type: Hosts
  url: hosts/apsis19b1-hosts.yml
- group: other
  href: https://artifacts.apis.io/apsis19b1/vendors/apsis19b1-vendors.yml
  title: ''
  type: Vendors
  url: vendors/apsis19b1-vendors.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://apsispro.statuspage.io/
- group: auth
  title: ''
  type: Security
  url: https://www.apsis.com/security
- group: company
  title: ''
  type: Newsroom
  url: https://www.apsis.com/sv/press/apsis-informerar-europeisk-data-infrastrukture-frankfurt-tyskland
- group: start
  title: ''
  type: Login
  url: https://www.apsis.com/login
- group: auth
  href: https://artifacts.apis.io/apsis19b1/security/apsis19b1-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/apsis19b1-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/apsis19b1/security/apsis19b1-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/apsis19b1-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.apsis.com
- group: start
  title: ''
  type: DeveloperPortal
  url: https://www.apsis.com/platform/apsisone-api
- group: docs
  title: ''
  type: Documentation
  url: https://www.apsis.com/platform/apsisone-api
- group: docs
  title: ''
  type: APIReference
  url: https://www.apsis.com/platform/apsisone-api
- group: start
  title: ''
  type: GettingStarted
  url: https://www.apsis.com/freetrial
- group: operate
  title: ''
  type: Support
  url: https://www.apsis.com/contact-us
- group: company
  title: ''
  type: Blog
  url: https://www.apsis.com/blog/apsis-and-scratcher-partner-transform-customer-engagement
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.apsis.com/privacy
- group: other
  href: https://artifacts.apis.io/apsis19b1/privacy/apsis19b1-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/apsis19b1-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/apsis19b1/compliance/apsis19b1-compliance.yml
  title: ''
  type: Attestations
  url: compliance/apsis19b1-compliance.yml
coverage:
  checked: '2026-09-25'
  detail: API documentation at developer.apsis.com returns HTML shells for OpenAPI endpoints, no machine-readable spec found.
  evidence:
  - status: 200
    url: https://developer.apsis.com/openapi.json
  reason: js-rendered-docs
  state: unreadable
created: '2026-09-25'
description: Apsis is a Nordic marketing technology company, part of the efficy Group, founded in Sweden in 2001. It provides an AI‑driven email marketing, automation, SMS, event management and AI assistant platform serving over 3,600 businesses across Europe. The platform is GDPR‑compliant, ISO‑certified and offers extensive integrations via Zapier and custom Open API.
finops:
- has_sources: true
  method: derived
  name: Apsis19b1 Finops
  primary_unit: subscription
  service_category: ''
  slug: apsis19b1-finops
  template: false
image: https://www.apsis.com/sites/default/files/2025-10/Apsis-by-efficy-og.png
json_schemas:
- name: GetOauthTokenResponse
  property_count: 3
  slug: apsis19b1-get-oauth-token-response
jsonld:
- class_count: 1
  name: Apsis19B1 Context
  property_count: 3
  slug: apsis19b1-context
layout: provider
modified: '2026-10-06'
name: Apsis19b1
nav: Providers
network: true
overview: 'Apsis19b1 is listed with 2 APIs on the [APIs.io](https://apis.io/) network: Audience API and OAuth API. Tagged areas include Marketing, Email, Automation, Artificial Intelligence, and GDPR.


  The Apsis19b1 catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Apsis19b1''s developer surface includes pricing, documentation, API reference, getting-started guide, support, engineering blog, and 30 more developer resources.'
plans:
- name: Apsis19b1 Plans Pricing
  plan_count: 3
  slug: apsis19b1-plans-pricing
- name: Apsis19b1 Price Estimates
  plan_count: 0
  slug: apsis19b1-price-estimates
random_paper: 37
rules:
- authorship: generated
  effective_rule_count: 74
  extends:
  - spectral:oas
  name: Apsis19b1 API Rules
  rule_count: 33
  severity_counts:
    error: 31
    hint: 0
    info: 1
    warn: 1
  slug: apsis19b1-rules
score:
  band: developing
  composite: 49.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.09
      facet: regulatory
      mean: 15.1
      score: 29.0
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 47.88
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 49.26
  coverage:
    artifact_dirs: 25
    catalog_earned: 68.2
    catalog_earned_first_party: 12.0
    catalog_gap: 46.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 89.4
    contract_governance: 35.6
    contract_quality: 20.9
    developer_ergonomics: 44.2
    discoverability: 85.7
    operational_transparency: 23.8
  previous_composite: 49.3
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 3
      marker_coverage: 100.0
      total: 3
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
    score: 29.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/apsis19b1/apsis19b1-2026-10-11T100039.png
security:
- kind: domain-security
  name: Apsis19b1 Domain Security
  slug: apsis19b1-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: trust-center
  name: Apsis19b1 Trust Center
  slug: apsis19b1-trust-center
  summary_line: ISO 27001, GDPR
slug: apsis19b1
tags:
- Marketing
- Email
- Automation
- Artificial Intelligence
- GDPR
website: https://www.apsis.com
---
