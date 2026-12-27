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
  band: agent-aware
  dimensions:
    agent_card: flavored
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 25.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 3
  human_in_the_loop: 0
  name: MailTester Agentic Access
  operation_count: 6
  slug: mailtester-com-agentic-access
  summary_line: 6 operations · 3 acting
api_count: 1
apis:
- baseURL: https://app.mailtester.com
  baseurl_source: declared
  description: The Agent Gateway API from MailTester — 1 operation(s) for agent gateway.
  name: MailTester Agent Gateway API
  slug: mailtester-com-agent-gateway-api
- baseURL: https://app.mailtester.com
  baseurl_source: declared
  description: The Credits API from MailTester — 1 operation(s) for credits.
  name: MailTester Credits API
  slug: mailtester-com-credits-api
- baseURL: https://app.mailtester.com
  baseurl_source: declared
  description: The Verify API from MailTester — 4 operation(s) for verify.
  name: MailTester Verify API
  slug: mailtester-com-verify-api
artifact_total: 11
common:
- group: agent
  href: https://artifacts.apis.io/mailtester-com/agentic-access/mailtester-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/mailtester-com-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/mailtester-com/plans/mailtester-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/mailtester-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/mailtester-com/rules/mailtester-com-rules.yml
  title: ''
  type: Spectral
  url: rules/mailtester-com-rules.yml
- group: design
  href: https://artifacts.apis.io/mailtester-com/json-ld/mailtester-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/mailtester-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/mailtester-com/vocabulary/mailtester-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/mailtester-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/mailtester-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/mailtester-com/data-model/mailtester-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/mailtester-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/mailtester-com/errors/mailtester-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/mailtester-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/mailtester-com/conformance/mailtester-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/mailtester-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/mailtester-com/llms/mailtester-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/mailtester-com-llms.txt
- group: other
  href: https://artifacts.apis.io/mailtester-com/a2a/mailtester-com-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/mailtester-com-a2a.yml
- group: other
  href: https://artifacts.apis.io/mailtester-com/hosts/mailtester-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/mailtester-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/mailtester-com/vendors/mailtester-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/mailtester-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://mailtester.com/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://app.mailtester.com/legal/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://mailtester.com/pricing/
- group: start
  title: ''
  type: Login
  url: https://app.mailtester.com/signin
- group: company
  title: ''
  type: Blog
  url: https://mailtester.com/blog/
- group: docs
  title: ''
  type: APIReference
  url: https://app.mailtester.com/llms.txt
- group: auth
  href: https://artifacts.apis.io/mailtester-com/authentication/mailtester-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/mailtester-com-authentication.yml
- group: auth
  href: https://artifacts.apis.io/mailtester-com/security/mailtester-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/mailtester-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://mailtester.com/
created: '2026-11-17'
description: MailTester provides an email verification and deliverability testing platform that helps businesses clean email lists, assess inbox placement, and monitor blacklists. It offers real‑time SMTP checks, disposable email detection, risk scoring, and detailed reporting. Users can verify single addresses or bulk lists, integrate via API, and access pricing plans with credits that never expire. The service is operated by Edustria V.O.F. in Belgium and serves teams such as Upsend, Hydrow, and Horizontel AB.
image: https://mailtester.com/opengraph-image?e111c4ceb6a3ac86
json_schemas:
- name: Verdict
  property_count: 0
  slug: mailtester-com-verdict
jsonld:
- class_count: 2
  name: Mailtester Com Context
  property_count: 2
  slug: mailtester-com-context
layout: provider
modified: '2026-11-17'
name: MailTester
nav: Providers
network: true
overview: 'MailTester publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 3 APIs: Agent Gateway API, Credits API, and Verify API. Tagged areas include Email Verification, Deliverability Testing, List Cleaning, and Marketing Tools.


  The MailTester catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  MailTester''s developer surface includes pricing, engineering blog, API reference, authentication, and 18 more developer resources.'
plans:
- name: MailTester Plans Pricing
  plan_count: 15
  slug: mailtester-com-plans-pricing
random_paper: 6
rules:
- authorship: generated
  effective_rule_count: 80
  extends:
  - spectral:oas
  name: MailTester API Rules
  rule_count: 39
  severity_counts:
    error: 37
    hint: 0
    info: 1
    warn: 1
  slug: mailtester-com-rules
score:
  band: developing
  composite: 40.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.54
      facet: regulatory
      mean: 15.1
      score: 18.7
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 40.33
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 40.16
  coverage:
    artifact_dirs: 26
    catalog_earned: 60.2
    catalog_earned_first_party: 12.0
    catalog_gap: 54.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 57.5
    developer_ergonomics: 22.7
    discoverability: 64.3
    operational_transparency: 0.0
  previous_composite: 40.2
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 3
    mcp: unknown
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 18.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/mailtester-com/mailtester-com-2026-12-08T225818.png
security:
- kind: authentication
  name: MailTester Authentication
  slug: mailtester-com-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: MailTester Domain Security
  slug: mailtester-com-domain-security
  summary_line: TLSv1.3
skill_count: 1
skills:
- name: mailtester-com-verify-batch
  slug: mailtester-com-verify-batch
  url: https://artifacts.apis.io/mailtester-com/skills/mailtester-com-verify-batch.md
slug: mailtester-com
tags:
- Email Verification
- Deliverability Testing
- List Cleaning
- Marketing Tools
website: https://mailtester.com/
---
