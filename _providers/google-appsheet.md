---
access_model:
  confidence: medium
  label: Paid
  onboarding: unknown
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
    error_semantics: derived
    event_surface_described: false
    idempotency: false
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
    pagination_ratio: na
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
  score: 30.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 1
  human_in_the_loop: 0
  name: Google AppSheet Agentic Access
  operation_count: 1
  slug: google-appsheet-agentic-access
  summary_line: 1 operation · 1 acting
api_count: 1
apis:
- baseURL: https://api.appsheet.com/api/v2
  baseurl_source: declared
  description: The Apps API from Google AppSheet — 1 operation(s) for apps.
  name: Google AppSheet Apps API
  slug: google-appsheet-apps-api
artifact_total: 16
collections:
- collection_type: open
  name: Google AppSheet Apps API
  slug: open-google-appsheet-apps-api
- collection_type: open
  name: Google AppSheet API
  slug: open-openapi
common:
- group: agent
  href: https://artifacts.apis.io/google-appsheet/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/google-appsheet/llms/google-appsheet-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/google-appsheet-llms.txt
- group: auth
  href: https://artifacts.apis.io/google-appsheet/well-known/google-appsheet-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/google-appsheet-security.txt
- group: auth
  title: ''
  type: Security
  url: https://accounts.google.com/ServiceLogin?hl=en-US&continue=https://myaccount.google.com/intro/security
- group: start
  title: ''
  type: Sandbox
  url: https://play.google.com/console/about/
- group: docs
  title: ''
  type: Documentation
  url: https://developers.google.com/
- group: design
  href: https://artifacts.apis.io/google-appsheet/rules/google-appsheet-rules.yml
  title: ''
  type: Spectral
  url: rules/google-appsheet-rules.yml
- group: design
  href: https://artifacts.apis.io/google-appsheet/rules/google-appsheet-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/google-appsheet-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/google-appsheet/json-ld/google-appsheet-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/google-appsheet-context.jsonld
- group: design
  href: https://artifacts.apis.io/google-appsheet/vocabulary/google-appsheet-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/google-appsheet-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/google-appsheet/data-model/google-appsheet-data-model.yml
  title: ''
  type: DataModel
  url: data-model/google-appsheet-data-model.yml
- group: design
  href: https://artifacts.apis.io/google-appsheet/errors/google-appsheet-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/google-appsheet-problem-types.yml
- group: design
  href: https://artifacts.apis.io/google-appsheet/conformance/google-appsheet-conformance.yml
  title: ''
  type: Conformance
  url: conformance/google-appsheet-conformance.yml
- group: agent
  href: https://artifacts.apis.io/google-appsheet/well-known/google-appsheet-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/google-appsheet-well-known.yml
- group: other
  href: https://artifacts.apis.io/google-appsheet/hosts/google-appsheet-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/google-appsheet-hosts.yml
- group: build
  href: https://artifacts.apis.io/google-appsheet/integrations/google-appsheet-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/google-appsheet-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/google-appsheet/vendors/google-appsheet-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/google-appsheet-vendors.yml
- group: commercial
  href: https://artifacts.apis.io/google-appsheet/plans/google-appsheet-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/google-appsheet-plans-pricing.yml
- group: commercial
  href: https://artifacts.apis.io/google-appsheet/finops/google-appsheet-finops.yml
  title: ''
  type: FinOps
  url: finops/google-appsheet-finops.yml
- group: company
  title: ''
  type: Website
  url: https://www.google.com/
- group: agent
  href: https://artifacts.apis.io/google-appsheet/agentic-access/google-appsheet-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/google-appsheet-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/google-appsheet/security/google-appsheet-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/google-appsheet-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/google-appsheet/security/google-appsheet-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/google-appsheet-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/google-appsheet/authentication/google-appsheet-authentication.yml
  title: ''
  type: Authentication
  url: authentication/google-appsheet-authentication.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/appsheet
- group: start
  title: ''
  type: GettingStarted
  url: https://support.google.com/appsheet/answer/10105398
- group: commercial
  title: ''
  type: Pricing
  url: https://about.appsheet.com/pricing/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.appsheet.com/Home/Terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://policies.google.com/privacy
- group: start
  title: ''
  type: Login
  url: https://www.appsheet.com/Account/Login
- group: operate
  title: ''
  type: Support
  url: https://discuss.google.dev/c/appsheet/21
- group: operate
  title: ''
  type: FAQ
  url: https://about.appsheet.com/faq/
- group: design
  href: https://artifacts.apis.io/google-appsheet/json-ld/context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/context.jsonld
created: '2026-03-13'
description: Google AppSheet is Google's no-code application platform for building apps and automations on top of spreadsheets, AppSheet databases, cloud storage and enterprise data sources. The AppSheet API (api.appsheet.com/api/v2) enables programmatic access to AppSheet applications, allowing developers to add, update, delete, and find records in AppSheet tables, as well as invoke predefined AppSheet actions via a REST interface.
finops:
- has_sources: false
  method: generated
  name: Google AppSheet Finops
  primary_unit: request
  service_category: API
  slug: google-appsheet-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/google-appsheet.png
json_schemas:
- name: Google AppSheet Action Request
  property_count: 3
  slug: ActionRequest
jsonld:
- class_count: 11
  name: context Context
  property_count: 0
  slug: context
- class_count: 2
  name: Google Appsheet Context
  property_count: 3
  slug: google-appsheet-context
layout: provider
modified: '2026-11-11'
name: Google AppSheet
nav: Providers
network: true
overview: 'Google AppSheet publishes 1 API contract indexed on the [APIs.io](https://apis.io/) network: Apps API. Tagged areas include Application, Data, Google, Low-Code, and No-Code.


  The Google AppSheet catalog on APIs.io includes 2 JSON-LD contexts and 2 Spectral governance rulesets.


  Google AppSheet''s developer surface includes sandbox, documentation, authentication, getting-started guide, pricing, support, FAQ, and 26 more developer resources.'
plans:
- name: Google AppSheet Plans Pricing
  plan_count: 3
  slug: google-appsheet-plans-pricing
random_paper: 20
rate_limits:
- limit_count: 0
  name: Google AppSheet Rate Limits
  slug: google-appsheet-rate-limits
rules:
- authorship: generated
  effective_rule_count: 4
  extends: []
  name: Google AppSheet — jsonschema rules
  rule_count: 4
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 3
  slug: google-appsheet-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 96
  extends:
  - spectral:oas
  name: Google AppSheet API Rules
  rule_count: 55
  severity_counts:
    error: 53
    hint: 0
    info: 1
    warn: 1
  slug: google-appsheet-rules
score:
  band: developing
  composite: 48.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.53
      facet: regulatory
      mean: 15.1
      score: 32.0
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 46.66
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 48.49
  coverage:
    artifact_dirs: 28
    catalog_earned: 68.2
    catalog_earned_first_party: 12.0
    catalog_gap: 46.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: -1.4
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 67.9
    developer_ergonomics: 34.3
    discoverability: 66.1
    operational_transparency: 9.5
  previous_composite: 49.9
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 1
    mcp: derived
    skills: derived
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
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/google-appsheet/google-appsheet-2026-06-20T182019.png
security:
- kind: authentication
  name: Google AppSheet Authentication
  slug: google-appsheet-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Google AppSheet Domain Security
  slug: google-appsheet-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Google AppSheet Vulnerability Disclosure
  slug: google-appsheet-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 1
skills:
- name: invoke-action
  slug: google-appsheet-invoke_action
  url: https://artifacts.apis.io/google-appsheet/skills/google-appsheet-invoke_action.md
slug: google-appsheet
tags:
- Application
- Data
- Google
- Low-Code
- No-Code
- Tables
website: https://www.google.com/
---
