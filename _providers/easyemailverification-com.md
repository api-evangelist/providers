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
    openapi_examples: verified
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
    usage_api: true
    well_known_catalog: false
  schema_version: '0.2'
  score: 31.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 3
  human_in_the_loop: 0
  name: Easy Email Verification Agentic Access
  operation_count: 8
  slug: easyemailverification-com-agentic-access
  summary_line: 8 operations · 3 acting
api_count: 1
apis:
- baseURL: https://api.easyemailverification.com/v1
  baseurl_source: declared
  description: Account information for the owner of the API key.
  name: Easy Email Verification Account API
  slug: easyemailverification-com-account-api
- baseURL: https://api.easyemailverification.com/v1
  baseurl_source: declared
  description: Upload a list, follow the job, and download the results.
  name: Easy Email Verification Bulk Verification API
  slug: easyemailverification-com-bulk-verification-api
- baseURL: https://api.easyemailverification.com/v1
  baseurl_source: declared
  description: Verify one address, or a batch of up to 50, synchronously.
  name: Easy Email Verification Single Verification API
  slug: easyemailverification-com-single-verification-api
artifact_total: 17
common:
- group: agent
  href: https://artifacts.apis.io/easyemailverification-com/agentic-access/easyemailverification-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/easyemailverification-com-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/easyemailverification-com/plans/easyemailverification-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/easyemailverification-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/easyemailverification-com/rules/easyemailverification-com-rules.yml
  title: ''
  type: Spectral
  url: rules/easyemailverification-com-rules.yml
- group: design
  href: https://artifacts.apis.io/easyemailverification-com/json-ld/easyemailverification-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/easyemailverification-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/easyemailverification-com/vocabulary/easyemailverification-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/easyemailverification-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/easyemailverification-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/easyemailverification-com/data-model/easyemailverification-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/easyemailverification-com-data-model.yml
- group: auth
  href: https://artifacts.apis.io/easyemailverification-com/authentication/easyemailverification-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/easyemailverification-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/easyemailverification-com/errors/easyemailverification-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/easyemailverification-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/easyemailverification-com/conformance/easyemailverification-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/easyemailverification-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/easyemailverification-com/llms/easyemailverification-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/easyemailverification-com-llms.txt
- group: other
  href: https://artifacts.apis.io/easyemailverification-com/hosts/easyemailverification-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/easyemailverification-com-hosts.yml
- group: build
  href: https://artifacts.apis.io/easyemailverification-com/packages/easyemailverification-com-packages.yml
  title: ''
  type: Packages
  url: packages/easyemailverification-com-packages.yml
- group: operate
  title: ''
  type: Support
  url: https://www.easyemailverification.com/en-US/help/role
- group: build
  title: ''
  type: SDKs
  url: https://www.easyemailverification.com/en-US/libraries
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/EasyEmailVerification
- group: start
  href: https://dashboard.easyemailverification.com/register
  title: ''
  type: SignUp
  url: https://dashboard.easyemailverification.com/register?utm_source=agents_md
- group: start
  title: ''
  type: GettingStarted
  url: https://www.easyemailverification.com/agents
- group: auth
  href: https://artifacts.apis.io/easyemailverification-com/security/easyemailverification-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/easyemailverification-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.easyemailverification.com/
- group: docs
  title: ''
  type: Documentation
  url: https://www.easyemailverification.com/en-US/api/reference
- group: commercial
  title: ''
  type: Pricing
  url: https://www.easyemailverification.com/en-US/pricing
- group: company
  title: ''
  type: Blog
  url: https://www.easyemailverification.com/en-US/blog/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.easyemailverification.com/en-US/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.easyemailverification.com/en-US/privacy-policy
created: '2026-11-06'
description: Easy Email Verification provides an email verification and deliverability platform that validates email addresses individually or in bulk via API. Features include syntax validation, domain checks, MX record verification, SMTP mailbox verification, catch‑all detection, disposable and role‑based email detection, and free daily verification limits. The service offers a RESTful JSON API for real‑time validation in signup forms, applications, and CRMs, with clear HTTP status codes for errors such as invalid API keys, quota exhaustion, and rate limiting. It also supplies a dashboard for bulk uploads, status tracking, and result downloads, supporting multiple languages and integration options.
finops:
- has_sources: true
  method: derived
  name: Easy Email Verification Finops
  primary_unit: subscription
  service_category: ''
  slug: easyemailverification-com-finops
  template: false
image: https://www.easyemailverification.com/assets/img/og-home.jpg
json_schemas:
- name: BulkDeleted
  property_count: 3
  slug: easyemailverification-com-bulk-deleted
- name: BulkJobList
  property_count: 3
  slug: easyemailverification-com-bulk-job-list
- name: BulkJobStatus
  property_count: 6
  slug: easyemailverification-com-bulk-job-status
- name: BulkUploadAccepted
  property_count: 5
  slug: easyemailverification-com-bulk-upload-accepted
- name: Credits
  property_count: 5
  slug: easyemailverification-com-credits
- name: VerificationResult
  property_count: 16
  slug: easyemailverification-com-verification-result
jsonld:
- class_count: 10
  name: Easyemailverification Com Context
  property_count: 31
  slug: easyemailverification-com-context
layout: provider
modified: '2026-11-06'
name: Easy Email Verification
nav: Providers
network: true
overview: 'Easy Email Verification publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 3 APIs: Account API, Bulk Verification API, and Single Verification API. Tagged areas include Email Verification, Software-as-a-Service, Data Validation, and Marketing.


  The Easy Email Verification catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Easy Email Verification''s developer surface includes authentication, support, signup flow, getting-started guide, documentation, pricing, engineering blog, and 18 more developer resources.'
plans:
- name: Easy Email Verification Plans Pricing
  plan_count: 5
  slug: easyemailverification-com-plans-pricing
random_paper: 1
rules:
- authorship: generated
  effective_rule_count: 99
  extends:
  - spectral:oas
  name: Easy Email Verification API Rules
  rule_count: 58
  severity_counts:
    error: 56
    hint: 0
    info: 1
    warn: 1
  slug: easyemailverification-com-rules
score:
  band: developing
  composite: 51.1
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
    base: 51.25
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 51.08
  coverage:
    artifact_dirs: 29
    catalog_earned: 72.8
    catalog_earned_first_party: 12.0
    catalog_gap: 42.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 68.1
    contract_governance: 22.0
    contract_quality: 69.5
    developer_ergonomics: 52.8
    discoverability: 64.3
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 51.1
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 3
    mcp: derived
    skills: unknown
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
security:
- kind: authentication
  name: Easy Email Verification Authentication
  slug: easyemailverification-com-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Easy Email Verification Domain Security
  slug: easyemailverification-com-domain-security
  summary_line: TLSv1.3 · DMARC
skill_count: 1
skills:
- name: verify
  slug: easyemailverification-com-verify
  url: https://artifacts.apis.io/easyemailverification-com/skills/easyemailverification-com-verify.md
slug: easyemailverification-com
tags:
- Email Verification
- Software-as-a-Service
- Data Validation
- Marketing
website: https://www.easyemailverification.com/
---
