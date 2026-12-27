---
access_model:
  confidence: high
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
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
    openapi_examples: documented
    operation_distinctiveness: false
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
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
  score: 25.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 3
  human_in_the_loop: 0
  name: EasySendSMS Agentic Access
  operation_count: 8
  slug: easysendsms-com-agentic-access
  summary_line: 8 operations · 3 acting
api_count: 1
apis:
- baseURL: https://restapi.easysendsms.app
  baseurl_source: declared
  description: JSON REST API authenticated with an apikey header for sending or scheduling SMS messages to multiple recipients per request, checking the account SMS balance, running HLR lookups for live mobile netwo
  name: EasySendSMS REST API
  slug: rest-api
- description: Query-string HTTP API for submitting bulk SMS messages with account username and password parameters, alongside delivery report (DLR) postbacks, HLR lookup and balance endpoints documented on the Easy
  name: EasySendSMS HTTP API
  slug: http-api
artifact_total: 14
common:
- group: agent
  href: https://artifacts.apis.io/easysendsms-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/easysendsms-com/agentic-access/easysendsms-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/easysendsms-com-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/easysendsms-com/rate-limits/easysendsms-com-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/easysendsms-com-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/easysendsms-com/rules/easysendsms-com-rules.yml
  title: ''
  type: Spectral
  url: rules/easysendsms-com-rules.yml
- group: design
  href: https://artifacts.apis.io/easysendsms-com/json-ld/easysendsms-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/easysendsms-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/easysendsms-com/vocabulary/easysendsms-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/easysendsms-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/easysendsms-com/data-model/easysendsms-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/easysendsms-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/easysendsms-com/conventions/easysendsms-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/easysendsms-com-conventions.yml
- group: design
  href: https://artifacts.apis.io/easysendsms-com/errors/easysendsms-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/easysendsms-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/easysendsms-com/conformance/easysendsms-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/easysendsms-com-conformance.yml
- group: auth
  href: https://artifacts.apis.io/easysendsms-com/authentication/easysendsms-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/easysendsms-com-authentication.yml
- group: commercial
  href: https://artifacts.apis.io/easysendsms-com/plans/easysendsms-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/easysendsms-com-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/easysendsms-com/llms/easysendsms-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/easysendsms-com-llms.txt
- group: other
  href: https://artifacts.apis.io/easysendsms-com/hosts/easysendsms-com-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/easysendsms-com-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.easysendsms.com/terms-of-use
- group: start
  title: ''
  type: SignUp
  url: https://www.easysendsms.com/register
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.easysendsms.com/privacy-policy
- group: commercial
  title: ''
  type: Pricing
  url: https://www.easysendsms.com/pricing
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/EasySendSMS
- group: operate
  title: ''
  type: ChangeLog
  url: https://www.easysendsms.com/changelog
- group: company
  title: ''
  type: Blog
  url: https://blog.easysendsms.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://www.easysendsms.com/developers
- group: docs
  title: ''
  type: APIReference
  url: https://www.easysendsms.com/rest-api
- group: operate
  title: ''
  type: Support
  url: https://help.easysendsms.app/
- group: auth
  href: https://artifacts.apis.io/easysendsms-com/security/easysendsms-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/easysendsms-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.easysendsms.com
- group: docs
  title: ''
  type: Documentation
  url: https://www.easysendsms.com/rest-api
created: '2026-12-15'
description: EasySendSMS is a leading bulk SMS service and SMS gateway API provider. It offers international SMS delivery to over 180 countries, with competitive pricing starting at $0.003 per SMS and 15 free credits for new users. The platform supports REST, HTTP, and SMPP integrations for bulk messaging, OTP verification, and marketing campaigns, providing 24/7 customer support and detailed pricing information.
image: https://www.easysendsms.com/assets/images/ess_new_og_image.jpg
json_schemas:
- name: Balance
  property_count: 1
  slug: easysendsms-com-balance
- name: HLR
  property_count: 0
  slug: easysendsms-com-hlr
- name: SendResult
  property_count: 3
  slug: easysendsms-com-send-result
- name: Validation
  property_count: 1
  slug: easysendsms-com-validation
jsonld:
- class_count: 4
  name: Easysendsms Com Context
  property_count: 7
  slug: easysendsms-com-context
layout: provider
modified: '2026-12-21'
name: EasySendSMS
nav: Providers
network: true
overview: 'EasySendSMS publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs, including REST API, and 1 more. Tagged areas include SMS, Messaging, Bulk, Communications, and Company.


  The EasySendSMS catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  EasySendSMS''s developer surface includes authentication, signup flow, pricing, changelog, engineering blog, API reference, support, and 20 more developer resources.'
plans:
- name: EasySendSMS Plans Pricing
  plan_count: 8
  slug: easysendsms-com-plans-pricing
random_paper: 3
rate_limits:
- limit_count: 7
  name: EasySendSMS Rate Limits
  slug: easysendsms-com-rate-limits
rules:
- authorship: generated
  effective_rule_count: 89
  extends:
  - spectral:oas
  name: EasySendSMS API Rules
  rule_count: 48
  severity_counts:
    error: 46
    hint: 0
    info: 1
    warn: 1
  slug: easysendsms-com-rules
score:
  band: developing
  composite: 52.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.51
      facet: regulatory
      mean: 20.4
      score: 17.0
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 53.67
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 52.45
  coverage:
    artifact_dirs: 22
    catalog_earned: 80.8
    catalog_earned_first_party: 24.0
    catalog_gap: 34.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 29.7
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 64.0
    developer_ergonomics: 45.9
    discoverability: 73.2
    operational_transparency: 47.6
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 22.8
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
    matched_via: tags
    regime: Telecommunications
    regime_id: telecommunications
    score: 17.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: rising
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: EasySendSMS Authentication
  slug: easysendsms-com-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: EasySendSMS Domain Security
  slug: easysendsms-com-domain-security
  summary_line: TLSv1.2 · DMARC
skill_count: 1
skills:
- name: easysendsms-send-sms
  slug: easysendsms-com-send-sms
  url: https://artifacts.apis.io/easysendsms-com/skills/easysendsms-com-send-sms.md
slug: easysendsms-com
tags:
- SMS
- Messaging
- Bulk
- Communications
- Company
website: https://www.easysendsms.com
---
