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
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: true
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: verified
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
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 60.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 71
  human_in_the_loop: 2
  name: Oveyon Agentic Access
  operation_count: 119
  slug: oveyon-com-agentic-access
  summary_line: 119 operations · 71 acting · 2 human-in-the-loop
api_count: 1
apis:
- baseURL: https://api.oveyon.com/v1
  baseurl_source: declared
  description: The Allow/Block lists API from Oveyon — 2 operation(s) for allow/block lists.
  name: Oveyon Allow/Block lists API
  slug: oveyon-com-allow-block-lists-api
- baseURL: https://api.oveyon.com/v1
  baseurl_source: declared
  description: The Domains API from Oveyon — 2 operation(s) for domains.
  name: Oveyon Domains API
  slug: oveyon-com-domains-api
- baseURL: https://api.oveyon.com/v1
  baseurl_source: declared
  description: The Inbound API from Oveyon — 21 operation(s) for inbound.
  name: Oveyon Inbound API
  slug: oveyon-com-inbound-api
- baseURL: https://api.oveyon.com/v1
  baseurl_source: declared
  description: The IP rules API from Oveyon — 4 operation(s) for ip rules.
  name: Oveyon IP rules API
  slug: oveyon-com-ip-rules-api
- baseURL: https://api.oveyon.com/v1
  baseurl_source: declared
  description: The Logs API from Oveyon — 4 operation(s) for logs.
  name: Oveyon Logs API
  slug: oveyon-com-logs-api
- baseURL: https://api.oveyon.com/v1
  baseurl_source: declared
  description: The Marketing (experimental) API from Oveyon — 26 operation(s) for marketing (experimental).
  name: Oveyon Marketing (experimental) API
  slug: oveyon-com-marketing-experimental-api
- baseURL: https://api.oveyon.com/v1
  baseurl_source: declared
  description: The Messages API from Oveyon — 6 operation(s) for messages.
  name: Oveyon Messages API
  slug: oveyon-com-messages-api
- baseURL: https://api.oveyon.com/v1
  baseurl_source: declared
  description: The Meta API from Oveyon — 2 operation(s) for meta.
  name: Oveyon Meta API
  slug: oveyon-com-meta-api
- baseURL: https://api.oveyon.com/v1
  baseurl_source: declared
  description: The NPS/CSAT surveys API from Oveyon — 4 operation(s) for nps/csat surveys.
  name: Oveyon NPS/CSAT surveys API
  slug: oveyon-com-nps-csat-surveys-api
- baseURL: https://api.oveyon.com/v1
  baseurl_source: declared
  description: The Send policies API from Oveyon — 6 operation(s) for send policies.
  name: Oveyon Send policies API
  slug: oveyon-com-send-policies-api
- baseURL: https://api.oveyon.com/v1
  baseurl_source: declared
  description: The Sending API from Oveyon — 1 operation(s) for sending.
  name: Oveyon Sending API
  slug: oveyon-com-sending-api
- baseURL: https://api.oveyon.com/v1
  baseurl_source: declared
  description: The Suppressions API from Oveyon — 2 operation(s) for suppressions.
  name: Oveyon Suppressions API
  slug: oveyon-com-suppressions-api
- baseURL: https://api.oveyon.com/v1
  baseurl_source: declared
  description: The Templates API from Oveyon — 3 operation(s) for templates.
  name: Oveyon Templates API
  slug: oveyon-com-templates-api
- baseURL: https://api.oveyon.com/v1
  baseurl_source: declared
  description: The Utilities API from Oveyon — 1 operation(s) for utilities.
  name: Oveyon Utilities API
  slug: oveyon-com-utilities-api
- baseURL: https://api.oveyon.com/v1
  baseurl_source: declared
  description: The Webhooks API from Oveyon — 2 operation(s) for webhooks.
  name: Oveyon Webhooks API
  slug: oveyon-com-webhooks-api
artifact_total: 28
asyncapis:
- description: ''
  name: Oveyon Com Webhooks
  slug: oveyon-com-webhooks
common:
- group: other
  href: https://artifacts.apis.io/oveyon-com/capabilities/oveyon-com-capability-edges.yml
  title: Oveyon Business Capability Map
  type: CapabilityMap
  url: capabilities/oveyon-com-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/oveyon-com/agentic-access/oveyon-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/oveyon-com-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/oveyon-com/plans/oveyon-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/oveyon-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/oveyon-com/rules/oveyon-com-rules.yml
  title: ''
  type: Spectral
  url: rules/oveyon-com-rules.yml
- group: design
  href: https://artifacts.apis.io/oveyon-com/json-ld/oveyon-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/oveyon-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/oveyon-com/vocabulary/oveyon-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/oveyon-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/oveyon-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/oveyon-com/asyncapi/oveyon-com-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/oveyon-com-webhooks.yml
- group: design
  href: https://artifacts.apis.io/oveyon-com/data-model/oveyon-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/oveyon-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/oveyon-com/conventions/oveyon-com-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/oveyon-com-conventions.yml
- group: design
  href: https://artifacts.apis.io/oveyon-com/conventions/oveyon-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/oveyon-com-conventions.yml
- group: auth
  title: ''
  type: Security
  url: https://oveyon.com/aup
- group: design
  href: https://artifacts.apis.io/oveyon-com/errors/oveyon-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/oveyon-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/oveyon-com/conformance/oveyon-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/oveyon-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/oveyon-com/llms/oveyon-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/oveyon-com-llms.txt
- group: auth
  href: https://artifacts.apis.io/oveyon-com/well-known/oveyon-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/oveyon-com-security.txt
- group: agent
  href: https://artifacts.apis.io/oveyon-com/well-known/oveyon-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/oveyon-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/oveyon-com/hosts/oveyon-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/oveyon-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/oveyon-com/vendors/oveyon-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/oveyon-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://oveyon.com/terms
- group: operate
  title: ''
  type: Support
  url: https://oveyon.com/support
- group: operate
  title: ''
  type: StatusPage
  url: https://status.oveyon.com/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://oveyon.com/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://oveyon.com/pricing.md
- group: start
  title: ''
  type: Login
  url: https://app.oveyon.com/login
- group: docs
  title: ''
  type: APIReference
  url: https://api.oveyon.com/?lang=en
- group: auth
  href: https://artifacts.apis.io/oveyon-com/authentication/oveyon-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/oveyon-com-authentication.yml
- group: auth
  href: https://artifacts.apis.io/oveyon-com/security/oveyon-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/oveyon-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/oveyon-com/security/oveyon-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/oveyon-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://oveyon.com/
created: '2026-11-20'
description: 'oveyon-com is a company surfaced via the API Evangelist harvest backlog (source: mcp-registry) and added to the network as a stub for full-pipeline profiling.'
jsonld:
- class_count: 120
  name: Oveyon Com Context
  property_count: 313
  slug: oveyon-com-context
layout: provider
modified: '2026-11-20'
name: Oveyon
nav: Providers
network: true
overview: 'Oveyon publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 15 APIs, including Allow/Block lists API, Domains API, Inbound API, and 12 more. Tagged areas include Transactional Email, Email API, SMTP, Deliverability, and Audit Trail.


  The Oveyon catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Oveyon''s developer surface includes support, pricing, API reference, authentication, and 26 more developer resources.'
plans:
- name: Oveyon Plans Pricing
  plan_count: 7
  slug: oveyon-com-plans-pricing
random_paper: 36
rules:
- authorship: generated
  effective_rule_count: 105
  extends:
  - spectral:oas
  name: Oveyon API Rules
  rule_count: 64
  severity_counts:
    error: 46
    hint: 0
    info: 2
    warn: 16
  slug: oveyon-com-rules
score:
  band: strong
  composite: 58.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.33
      facet: regulatory
      mean: 12.1
      score: 27.6
      weight: 0.15
    - against: peer mean
      contribution: 8.18
      facet: upsert
      mean: 7.06
      score: 88.9
      weight: 0.1
    base: 48.34
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 58.84
  coverage:
    artifact_dirs: 23
    catalog_earned: 53.8
    catalog_earned_first_party: 12.0
    catalog_gap: 61.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 72.3
    developer_ergonomics: 25.0
    discoverability: 62.5
    operational_transparency: 31.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 58.8
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 15
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 27.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 88.9
security:
- kind: authentication
  name: Oveyon Authentication
  slug: oveyon-com-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Oveyon Domain Security
  slug: oveyon-com-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Oveyon Vulnerability Disclosure
  slug: oveyon-com-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 5
skills:
- name: oveyon-com-approve-held-message
  slug: oveyon-com-approve-held-message
  url: https://artifacts.apis.io/oveyon-com/skills/oveyon-com-approve-held-message.md
- name: oveyon-com-create-and-publish-template
  slug: oveyon-com-create-and-publish-template
  url: https://artifacts.apis.io/oveyon-com/skills/oveyon-com-create-and-publish-template.md
- name: oveyon-com-manage-webhooks
  slug: oveyon-com-manage-webhooks
  url: https://artifacts.apis.io/oveyon-com/skills/oveyon-com-manage-webhooks.md
- name: oveyon-com-process-inbound-email
  slug: oveyon-com-process-inbound-email
  url: https://artifacts.apis.io/oveyon-com/skills/oveyon-com-process-inbound-email.md
- name: oveyon-com-send-policy-creation-and-activation
  slug: oveyon-com-send-policy-creation-and-activation
  url: https://artifacts.apis.io/oveyon-com/skills/oveyon-com-send-policy-creation-and-activation.md
slug: oveyon-com
tags:
- Transactional Email
- Email API
- SMTP
- Deliverability
- Audit Trail
- Webhook
- Fintech
- Healthcare
website: https://oveyon.com/
---
