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
  band: agent-native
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
    event_surface_described: documented
    idempotency: verified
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
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: verified
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 45.4
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 15
  human_in_the_loop: 0
  name: SMSTunnel Agentic Access
  operation_count: 32
  slug: smstunnel-io-agentic-access
  summary_line: 32 operations · 15 acting
api_count: 1
apis:
- baseURL: https://smstunnel.io
  baseurl_source: declared
  description: Your plan and usage.
  name: SMSTunnel Account API
  slug: smstunnel-io-account-api
- baseURL: https://smstunnel.io
  baseurl_source: declared
  description: Send routes for tools that name the fields their own way, or expect a specific provider's request. They apply the rules of the strict send routes.
  name: SMSTunnel Other tools' formats API
  slug: smstunnel-io-other-tools-formats-api
- baseURL: https://smstunnel.io
  baseurl_source: declared
  description: Your linked phones and their end-to-end encryption keys.
  name: SMSTunnel Phones API
  slug: smstunnel-io-phones-api
- baseURL: https://smstunnel.io
  baseurl_source: declared
  description: Texts your phone received, once "Sync received texts" is on in the app.
  name: SMSTunnel Received texts API
  slug: smstunnel-io-received-texts-api
- baseURL: https://smstunnel.io
  baseurl_source: declared
  description: 'Texts sent with `sendAt`: list, read and cancel them.'
  name: SMSTunnel Scheduled texts API
  slug: smstunnel-io-scheduled-texts-api
- baseURL: https://smstunnel.io
  baseurl_source: declared
  description: Send a text or a sign-in code to one recipient, and follow its status.
  name: SMSTunnel Texts API
  slug: smstunnel-io-texts-api
- baseURL: https://smstunnel.io
  baseurl_source: declared
  description: Twilio's Messages, Verify v2 and Lookup v2 at Twilio's own paths, so code written for Twilio works by changing the host to `https://api.smstunnel.io` and using your SMSTunnel API key as the Auth Token
  name: SMSTunnel Twilio Compatible API
  slug: smstunnel-io-twilio-compatible-api
artifact_total: 20
common:
- group: other
  href: https://artifacts.apis.io/smstunnel-io/capabilities/smstunnel-io-capability-edges.yml
  title: SMSTunnel Business Capability Map
  type: CapabilityMap
  url: capabilities/smstunnel-io-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/smstunnel-io/agentic-access/smstunnel-io-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/smstunnel-io-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/smstunnel-io/plans/smstunnel-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/smstunnel-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/smstunnel-io/rules/smstunnel-io-rules.yml
  title: ''
  type: Spectral
  url: rules/smstunnel-io-rules.yml
- group: design
  href: https://artifacts.apis.io/smstunnel-io/json-ld/smstunnel-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/smstunnel-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/smstunnel-io/vocabulary/smstunnel-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/smstunnel-io-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/smstunnel-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/smstunnel-io/data-model/smstunnel-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/smstunnel-io-data-model.yml
- group: design
  href: https://artifacts.apis.io/smstunnel-io/conventions/smstunnel-io-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/smstunnel-io-conventions.yml
- group: design
  href: https://artifacts.apis.io/smstunnel-io/conventions/smstunnel-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/smstunnel-io-conventions.yml
- group: design
  href: https://artifacts.apis.io/smstunnel-io/errors/smstunnel-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/smstunnel-io-problem-types.yml
- group: design
  href: https://artifacts.apis.io/smstunnel-io/conformance/smstunnel-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/smstunnel-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/smstunnel-io/llms/smstunnel-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/smstunnel-io-llms.txt
- group: other
  href: https://artifacts.apis.io/smstunnel-io/hosts/smstunnel-io-hosts.yml
  title: ''
  type: Hosts
  url: hosts/smstunnel-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/smstunnel-io/packages/smstunnel-io-packages.yml
  title: ''
  type: SDKs
  url: packages/smstunnel-io-packages.yml
- group: build
  href: https://artifacts.apis.io/smstunnel-io/packages/smstunnel-io-packages.yml
  title: ''
  type: Packages
  url: packages/smstunnel-io-packages.yml
- group: design
  title: ''
  type: Webhooks
  url: https://smstunnel.io/integrations/webhooks/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://api.smstunnel.io</code
- group: auth
  href: https://artifacts.apis.io/smstunnel-io/authentication/smstunnel-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/smstunnel-io-authentication.yml
- group: auth
  href: https://artifacts.apis.io/smstunnel-io/security/smstunnel-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/smstunnel-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://smstunnel.io/
- group: docs
  title: ''
  type: Documentation
  url: https://smstunnel.io/api-reference/
- group: commercial
  title: ''
  type: Pricing
  url: https://smstunnel.io/pricing/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://smstunnel.io/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://smstunnel.io/privacy/
- group: company
  title: ''
  type: Blog
  url: https://smstunnel.io/blog/
created: '2026-11-22'
description: SMSTunnel enables developers to send SMS messages directly from their web, desktop, or server applications using their own Android phone and SIM. By installing the SMSTunnel app on a personal device, users gain a private, end‑to‑end encrypted gateway that routes messages through their own number, avoiding shortcodes and third‑party services. The platform offers a free tier with limited daily texts and paid plans for higher volumes, includes optional encryption, and provides a dashboard for managing contacts, logs, and device settings. It supports integrations with popular automation tools and offers API documentation for programmatic access.
image: https://smstunnel.io/og/home.png
json_schemas:
- name: PhoneNumberLookup
  property_count: 17
  slug: smstunnel-io-phone-number-lookup
- name: SendTextRequest
  property_count: 7
  slug: smstunnel-io-send-text-request
- name: TwilioMessage
  property_count: 20
  slug: smstunnel-io-twilio-message
- name: Usage
  property_count: 2
  slug: smstunnel-io-usage
- name: Verification
  property_count: 15
  slug: smstunnel-io-verification
- name: VerifyService
  property_count: 21
  slug: smstunnel-io-verify-service
jsonld:
- class_count: 37
  name: Smstunnel Io Context
  property_count: 132
  slug: smstunnel-io-context
layout: provider
modified: '2026-11-22'
name: SMSTunnel
nav: Providers
network: true
overview: 'SMSTunnel publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 7 APIs, including Account API, Other tools'' formats API, Phones API, and 4 more. Tagged areas include SMS, Messaging, Encryption, Free Tier, and Company.


  The SMSTunnel catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  SMSTunnel''s developer surface includes authentication, documentation, pricing, engineering blog, and 22 more developer resources.'
plans:
- name: SMSTunnel Plans Pricing
  plan_count: 6
  slug: smstunnel-io-plans-pricing
random_paper: 22
rules:
- authorship: generated
  effective_rule_count: 110
  extends:
  - spectral:oas
  name: SMSTunnel API Rules
  rule_count: 69
  severity_counts:
    error: 56
    hint: 0
    info: 3
    warn: 10
  slug: smstunnel-io-rules
score:
  band: developing
  composite: 43.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.66
      facet: regulatory
      mean: 20.4
      score: 16.0
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 45.27
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 43.91
  coverage:
    artifact_dirs: 26
    catalog_earned: 74.8
    catalog_earned_first_party: 12.0
    catalog_gap: 40.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 22.0
    contract_quality: 67.4
    developer_ergonomics: 36.6
    discoverability: 73.2
    operational_transparency: 7.1
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 43.9
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 7
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Telecommunications
    regime_id: telecommunications
    score: 16.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: SMSTunnel Authentication
  slug: smstunnel-io-authentication
  summary_line: apiKey/http · 3 schemes
- kind: domain-security
  name: SMSTunnel Domain Security
  slug: smstunnel-io-domain-security
  summary_line: TLSv1.3 · DMARC
skill_count: 1
skills:
- name: smstunnel-io-send-text-and-check-status
  slug: smstunnel-io-send-text-and-check-status
  url: https://artifacts.apis.io/smstunnel-io/skills/smstunnel-io-send-text-and-check-status.md
slug: smstunnel-io
tags:
- SMS
- Messaging
- Encryption
- Free Tier
- Company
website: https://smstunnel.io/
---
