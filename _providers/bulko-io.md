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
  band_gated_from: agent-native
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
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 52.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 4
  human_in_the_loop: 0
  name: Bulko Agentic Access
  operation_count: 13
  slug: bulko-io-agentic-access
  summary_line: 13 operations · 4 acting
api_count: 1
apis:
- baseURL: https://bulko.io/api/v1
  baseurl_source: declared
  description: Inspect available credits and lifetime usage.
  name: Bulko Account API
  slug: bulko-io-account-api
- baseURL: https://bulko.io/api/v1
  baseurl_source: declared
  description: Create campaigns and inspect delivery and engagement statistics.
  name: Bulko Campaigns API
  slug: bulko-io-campaigns-api
- baseURL: https://bulko.io/api/v1
  baseurl_source: declared
  description: Verify single addresses in real time or whole lists as jobs (catch-all, disposable, role and typo detection).
  name: Bulko Email Verifier API
  slug: bulko-io-email-verifier-api
- baseURL: https://bulko.io/api/v1
  baseurl_source: declared
  description: Read classified replies and bounces from owned campaigns.
  name: Bulko Replies API
  slug: bulko-io-replies-api
- baseURL: https://bulko.io/api/v1
  baseurl_source: declared
  description: Inspect SMTP relay logins. Sending through SMTP uses the same credit balance as campaigns.
  name: Bulko SMTP Access API
  slug: bulko-io-smtp-access-api
- baseURL: https://bulko.io/api/v1
  baseurl_source: declared
  description: Import and maintain campaign recipient lists.
  name: Bulko Subscribers API
  slug: bulko-io-subscribers-api
- baseURL: https://bulko.io/api/v1
  baseurl_source: declared
  description: 'Addresses Bulko will not send to for you: recipients who unsubscribed from your emails, plus hard bounces and spam complaints from your own campaigns. In SMTP relay emails, put {{unsubscribe_url}} in '
  name: Bulko Suppressions API
  slug: bulko-io-suppressions-api
- baseURL: https://bulko.io/api/v1
  baseurl_source: declared
  description: 'Outgoing HTTP POST notifications for delivery events on campaign and SMTP relay emails. Endpoints are added in the dashboard (https://bulko.io/en/webhooks/). Each request carries `Bulko-Signature: t=<'
  name: Bulko Webhooks API
  slug: bulko-io-webhooks-api
artifact_total: 23
asyncapis:
- description: ''
  name: Bulko Io Webhooks
  slug: bulko-io-webhooks
common:
- group: agent
  href: https://artifacts.apis.io/bulko-io/agentic-access/bulko-io-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/bulko-io-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/bulko-io/plans/bulko-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/bulko-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/bulko-io/rules/bulko-io-rules.yml
  title: ''
  type: Spectral
  url: rules/bulko-io-rules.yml
- group: design
  href: https://artifacts.apis.io/bulko-io/json-ld/bulko-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/bulko-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/bulko-io/vocabulary/bulko-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/bulko-io-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/bulko-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/bulko-io/asyncapi/bulko-io-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/bulko-io-webhooks.yml
- group: design
  href: https://artifacts.apis.io/bulko-io/data-model/bulko-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/bulko-io-data-model.yml
- group: operate
  href: https://artifacts.apis.io/bulko-io/changelog/bulko-io-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/bulko-io-changelog.yml
- group: design
  href: https://artifacts.apis.io/bulko-io/errors/bulko-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/bulko-io-problem-types.yml
- group: design
  href: https://artifacts.apis.io/bulko-io/conformance/bulko-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/bulko-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/bulko-io/llms/bulko-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/bulko-io-llms.txt
- group: agent
  href: https://artifacts.apis.io/bulko-io/well-known/bulko-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/bulko-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/bulko-io/hosts/bulko-io-hosts.yml
  title: ''
  type: Hosts
  url: hosts/bulko-io-hosts.yml
- group: other
  href: https://artifacts.apis.io/bulko-io/vendors/bulko-io-vendors.yml
  title: ''
  type: Vendors
  url: vendors/bulko-io-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://bulko.io/en/terms-of-service/
- group: auth
  title: ''
  type: Security
  url: https://bulko.io/en/security/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://bulko.io/en/privacy-policy/
- group: operate
  title: ''
  type: ChangeLog
  url: https://bulko.io/en/changelog/
- group: auth
  href: https://artifacts.apis.io/bulko-io/authentication/bulko-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/bulko-io-authentication.yml
- group: auth
  href: https://artifacts.apis.io/bulko-io/security/bulko-io-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/bulko-io-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/bulko-io/security/bulko-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/bulko-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://bulko.io
- group: docs
  title: ''
  type: Documentation
  url: https://bulko.io/en/integrations/
- group: docs
  title: ''
  type: APIReference
  url: https://bulko.io/api/v1/openapi.yaml
- group: start
  title: ''
  type: GettingStarted
  url: https://bulko.io/en/
- group: commercial
  title: ''
  type: Pricing
  url: https://bulko.io/en/pricing/
- group: company
  title: ''
  type: Blog
  url: https://bulko.io/en/blog/
- group: start
  title: ''
  type: SignUp
  url: https://bulko.io/en/register/
- group: start
  title: ''
  type: Login
  url: https://bulko.io/en/accounts/login/
created: '2026-12-07'
description: Bulko provides a pay‑as‑you‑go B2B email platform that lets businesses run campaigns without setting up their own SMTP servers. It offers managed sending infrastructure, AI‑generated email variations, automated follow‑ups, replies, and analytics, all accessible via a REST API for campaign launch, address import, and email verification. Users can start with 500 free emails and purchase credits on demand.
image: https://bulko.io/static/images/og-cover.png
json_schemas:
- name: CampaignStats
  property_count: 13
  slug: bulko-io-campaign-stats
- name: ImportSubscribersRequest
  property_count: 3
  slug: bulko-io-import-subscribers-request
- name: LaunchCampaignRequest
  property_count: 13
  slug: bulko-io-launch-campaign-request
- name: Reply
  property_count: 11
  slug: bulko-io-reply
- name: VerifyJob
  property_count: 15
  slug: bulko-io-verify-job
- name: VerifyResult
  property_count: 10
  slug: bulko-io-verify-result
jsonld:
- class_count: 11
  name: Bulko Io Context
  property_count: 68
  slug: bulko-io-context
layout: provider
modified: '2026-12-07'
name: Bulko
nav: Providers
network: true
overview: 'Bulko publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 8 APIs, including Account API, Campaigns API, Email Verifier API, and 5 more. Tagged areas include Company, Email, B2B, and Marketing.


  The Bulko catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Bulko''s developer surface includes changelog, authentication, documentation, API reference, getting-started guide, pricing, engineering blog, and 23 more developer resources.'
plans:
- name: Bulko Plans Pricing
  plan_count: 5
  slug: bulko-io-plans-pricing
random_paper: 2
rules:
- authorship: generated
  effective_rule_count: 103
  extends:
  - spectral:oas
  name: Bulko API Rules
  rule_count: 62
  severity_counts:
    error: 60
    hint: 0
    info: 1
    warn: 1
  slug: bulko-io-rules
score:
  band: strong
  composite: 54.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.37
      facet: regulatory
      mean: 15.1
      score: 30.9
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 52.99
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 54.65
  coverage:
    artifact_dirs: 26
    catalog_earned: 69.8
    catalog_earned_first_party: 12.0
    catalog_gap: 45.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 71.7
    developer_ergonomics: 48.1
    discoverability: 64.3
    operational_transparency: 31.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 54.6
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 8
    mcp: derived
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 30.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Bulko Authentication
  slug: bulko-io-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Bulko Domain Security
  slug: bulko-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Bulko Vulnerability Disclosure
  slug: bulko-io-vulnerability-disclosure
  summary_line: no policy recorded
skill_count: 1
skills:
- name: email-verify
  slug: bulko-io-email-verify
  url: https://artifacts.apis.io/bulko-io/skills/bulko-io-email-verify.md
slug: bulko-io
tags:
- Company
- Email
- B2B
- Marketing
website: https://bulko.io
---
