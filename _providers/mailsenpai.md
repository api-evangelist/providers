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
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: verified
    idempotency: verified
    markdown_negotiation: na
    mcp_registry_listing: hosted
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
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
  score: 63.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 6
  human_in_the_loop: 0
  name: MailSenpai Agentic Access
  operation_count: 13
  slug: mailsenpai-agentic-access
  summary_line: 13 operations · 6 acting
api_count: 1
apis:
- baseURL: https://app.mailsenpai.com/relay/v1
  baseurl_source: declared
  description: The Log surface of the SMTP Senpai REST API, MailSenpai's transactional email relay (authenticated SMTP or REST).
  name: SMTP Senpai Log API
  phrasing_intents:
  - id: statistiche
    intent: Summarize recent sending activity
    question: How many emails has Mailsenpai sent in the last 30 days?
  - id: eventi
    intent: List email events
    question: What were the latest opens and clicks on my emails?
  phrasing_ops: 2
  slug: mailsenpai-log-api
- baseURL: https://app.mailsenpai.com/relay/v1
  baseurl_source: declared
  description: The Sending surface of the SMTP Senpai REST API, MailSenpai's transactional email relay (authenticated SMTP or REST).
  name: SMTP Senpai Sending API
  phrasing_intents:
  - id: invio
    intent: Send an email to recipients
    question: How do I send an email to a list of recipients?
  phrasing_ops: 1
  slug: mailsenpai-sending-api
- baseURL: https://app.mailsenpai.com/relay/v1
  baseurl_source: declared
  description: The Suppression surface of the SMTP Senpai REST API, MailSenpai's transactional email relay (authenticated SMTP or REST).
  name: SMTP Senpai Suppression API
  phrasing_intents:
  - id: soppressi
    intent: List suppressed addresses and domains
    question: Which email addresses and domains are on the suppression list?
  - id: sopprimi
    intent: Suppress an address or domain
    question: How do I stop emails going to a specific address?
  - id: riammetti
    intent: Remove a suppression entry
    question: How do I undo a suppression I added myself?
  phrasing_ops: 3
  slug: mailsenpai-suppression-api
- baseURL: https://app.mailsenpai.com/relay/v1
  baseurl_source: declared
  description: The Webhooks surface of the SMTP Senpai REST API, MailSenpai's transactional email relay (authenticated SMTP or REST).
  name: SMTP Senpai Webhooks API
  phrasing_intents:
  - id: webhookLeggi
    intent: Get webhook settings
    question: What URL and events is my webhook set to?
  - id: webhookImposta
    intent: Set or turn off the webhook
    question: How do I turn on webhooks for my events?
  - id: webhookProva
    intent: Send a test event
    question: Can I send a test event to my webhook right now?
  phrasing_ops: 3
  slug: mailsenpai-webhooks-api
- baseURL: https://app.mailsenpai.com/relay/v1
  baseurl_source: declared
  description: The Website forms surface of the SMTP Senpai REST API, MailSenpai's transactional email relay (authenticated SMTP or REST).
  name: SMTP Senpai Website forms API
  phrasing_intents:
  - id: moduloInfo
    intent: Get the form's instructions
    question: How do I use a form address I copied from the customer area?
  - id: moduloInvia
    intent: Submit a form and send the email
    question: How do I send the form submission as an email?
  - id: moduloPreflight
    intent: Check CORS for a form
    question: What CORS preflight does a form's submission need?
  phrasing_ops: 3
  slug: mailsenpai-website-forms-api
- baseURL: https://app.mailsenpai.com/relay/v1
  baseurl_source: declared
  description: The Account API from MailSenpai, for account.
  name: MailSenpai Account API
  phrasing_intents:
  - id: stato
    intent: Check SMTP credentials, volume and account status
    question: What SMTP credentials and monthly volume does my account have?
  phrasing_ops: 1
  slug: mailsenpai-account-api
artifact_total: 28
asyncapis:
- description: ''
  name: Mailsenpai Webhooks
  slug: mailsenpai-webhooks
common:
- group: other
  href: https://artifacts.apis.io/mailsenpai/overlays/mailsenpai-account-api-phrasing-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/mailsenpai-account-api-phrasing-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/mailsenpai/mcp/mailsenpai-hosted-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/mailsenpai-hosted-mcp.yml
- group: auth
  href: https://artifacts.apis.io/mailsenpai/well-known/mailsenpai-mcp-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/mailsenpai-mcp-security.txt
- group: auth
  href: https://artifacts.apis.io/mailsenpai/well-known/mailsenpai-mcp-claude-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/mailsenpai-mcp-claude-security.txt
- group: auth
  href: https://artifacts.apis.io/mailsenpai/well-known/mailsenpai-gitlab-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/mailsenpai-gitlab-security.txt
- group: agent
  href: https://artifacts.apis.io/mailsenpai/mcp/mailsenpai-hosted-mcp.yml
  title: ''
  type: X-MCPManifest
  url: mcp/mailsenpai-hosted-mcp.yml
- group: commercial
  href: https://artifacts.apis.io/mailsenpai/finops/mailsenpai-finops.yml
  title: ''
  type: FinOps
  url: finops/mailsenpai-finops.yml
- group: build
  href: https://artifacts.apis.io/mailsenpai/integrations/mailsenpai-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/mailsenpai-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/mailsenpai/capabilities/mailsenpai-capability-edges.yml
  title: SMTP Senpai (MailSenpai) Business Capability Map
  type: CapabilityMap
  url: capabilities/mailsenpai-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/mailsenpai/agentic-access/mailsenpai-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/mailsenpai-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/mailsenpai/plans/mailsenpai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/mailsenpai-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/mailsenpai/rules/mailsenpai-rules.yml
  title: ''
  type: Spectral
  url: rules/mailsenpai-rules.yml
- group: design
  href: https://artifacts.apis.io/mailsenpai/json-ld/mailsenpai-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/mailsenpai-context.jsonld
- group: design
  href: https://artifacts.apis.io/mailsenpai/vocabulary/mailsenpai-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/mailsenpai-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/mailsenpai/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/mailsenpai/asyncapi/mailsenpai-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/mailsenpai-webhooks.yml
- group: design
  href: https://artifacts.apis.io/mailsenpai/data-model/mailsenpai-data-model.yml
  title: ''
  type: DataModel
  url: data-model/mailsenpai-data-model.yml
- group: design
  href: https://artifacts.apis.io/mailsenpai/conventions/mailsenpai-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/mailsenpai-conventions.yml
- group: design
  href: https://artifacts.apis.io/mailsenpai/conventions/mailsenpai-conventions.yml
  title: ''
  type: Conventions
  url: conventions/mailsenpai-conventions.yml
- group: auth
  href: https://artifacts.apis.io/mailsenpai/authentication/mailsenpai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/mailsenpai-authentication.yml
- group: design
  href: https://artifacts.apis.io/mailsenpai/errors/mailsenpai-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/mailsenpai-problem-types.yml
- group: design
  href: https://artifacts.apis.io/mailsenpai/conformance/mailsenpai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/mailsenpai-conformance.yml
- group: agent
  href: https://artifacts.apis.io/mailsenpai/llms/mailsenpai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/mailsenpai-llms.txt
- group: agent
  href: https://artifacts.apis.io/mailsenpai/well-known/mailsenpai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/mailsenpai-well-known.yml
- group: other
  href: https://artifacts.apis.io/mailsenpai/hosts/mailsenpai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/mailsenpai-hosts.yml
- group: other
  href: https://artifacts.apis.io/mailsenpai/vendors/mailsenpai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/mailsenpai-vendors.yml
- group: build
  href: https://artifacts.apis.io/mailsenpai/packages/mailsenpai-packages.yml
  title: ''
  type: SDKs
  url: packages/mailsenpai-packages.yml
- group: build
  href: https://artifacts.apis.io/mailsenpai/packages/mailsenpai-packages.yml
  title: ''
  type: Packages
  url: packages/mailsenpai-packages.yml
- group: start
  title: ''
  type: SignUp
  url: https://app.mailsenpai.com/customer/guest/register?lang=en
- group: auth
  href: https://artifacts.apis.io/mailsenpai/security/mailsenpai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/mailsenpai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://en.mailsenpai.com/
- group: docs
  title: ''
  type: Documentation
  url: https://en.mailsenpai.com/smtp-api/
- group: docs
  title: ''
  type: APIReference
  url: https://en.mailsenpai.com/smtp-api/
- group: start
  title: ''
  type: GettingStarted
  url: https://en.mailsenpai.com/smtp-senpai/
- group: operate
  title: ''
  type: Support
  url: https://en.mailsenpai.com/contact-us/
- group: company
  title: ''
  type: Blog
  url: https://en.mailsenpai.com/blog/
- group: commercial
  title: ''
  type: Pricing
  url: https://en.mailsenpai.com/plans/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://en.mailsenpai.com/tc/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://en.mailsenpai.com/privacy-policy/
- group: commercial
  href: https://artifacts.apis.io/mailsenpai/terms/mailsenpai-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/mailsenpai-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/mailsenpai/privacy/mailsenpai-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/mailsenpai-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/mailsenpai/eligibility/mailsenpai-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/mailsenpai-eligibility.yml
created: '2026-10-12'
description: 'MailSenpai offers two distinct products: MailSenpai for email marketing, and SMTP Senpai for transactional email over authenticated SMTP or REST API. SMTP Senpai is not the route for marketing or cold-email campaigns. Product-specific limits, access requirements and prices are documented on the linked service pages. MailSenpai is an Italian email service with servers and data in the European Union, and its official remote MCP server (OAuth) serves the email marketing platform.'
finops:
- has_sources: true
  method: derived
  name: MailSenpai Finops
  primary_unit: ''
  service_category: ''
  slug: mailsenpai-finops
  template: true
image: https://en.mailsenpai.com/wp-content/uploads/2026/10/mailsenpai-og-en.jpg
json_schemas:
- name: Conteggi
  property_count: 11
  slug: mailsenpai-conteggi
- name: Esito
  property_count: 1
  slug: mailsenpai-esito
- name: Evento
  property_count: 11
  slug: mailsenpai-evento
- name: InvioMulti
  property_count: 6
  slug: mailsenpai-invio-multi
- name: InvioRichiesta
  property_count: 17
  slug: mailsenpai-invio-richiesta
- name: ModuloCampi
  property_count: 6
  slug: mailsenpai-modulo-campi
- name: Soppresso
  property_count: 6
  slug: mailsenpai-soppresso
- name: Stato
  property_count: 6
  slug: mailsenpai-stato
- name: Webhook
  property_count: 6
  slug: mailsenpai-webhook
jsonld:
- class_count: 16
  name: Mailsenpai Context
  property_count: 77
  slug: mailsenpai-context
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.mailsenpai.com requiring OAuth.
  name: MailSenpai MCP Server
  slug: mailsenpai-hosted-mcp-yml
modified: '2026-12-06'
name: MailSenpai
nav: Providers
network: true
overview: 'MailSenpai publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 6 APIs, including SMTP Senpai Log API, SMTP Senpai Sending API, SMTP Senpai Suppression API, and 3 more. Tagged areas include Email Marketing, SMTP relay, Artificial Intelligence, Newsletter platform, and Transactional Email.


  The MailSenpai catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  MailSenpai''s developer surface includes authentication, signup flow, documentation, API reference, getting-started guide, support, engineering blog, and 35 more developer resources.'
plans:
- name: MailSenpai Plans Pricing
  plan_count: 2
  slug: mailsenpai-plans-pricing
- name: MailSenpai Price Estimates
  plan_count: 0
  slug: mailsenpai-price-estimates
random_paper: 19
rules:
- authorship: generated
  effective_rule_count: 102
  extends:
  - spectral:oas
  name: MailSenpai API Rules
  rule_count: 61
  severity_counts:
    error: 50
    hint: 0
    info: 3
    warn: 8
  slug: mailsenpai-rules
score:
  band: strong
  composite: 58.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.28
      facet: regulatory
      mean: 15.1
      score: 23.6
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 58.01
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 58.58
  coverage:
    artifact_dirs: 40
    catalog_earned: 70.8
    catalog_earned_first_party: 8.0
    catalog_gap: 44.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 63.8
    contract_governance: 35.6
    contract_quality: 74.4
    developer_ergonomics: 55.2
    discoverability: 91.7
    operational_transparency: 16.7
  previous_composite: 58.6
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 6
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 23.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/mailsenpai/mailsenpai-2026-11-03T135252.png
security:
- kind: authentication
  name: MailSenpai Authentication
  slug: mailsenpai-authentication
  summary_line: 4 schemes
- kind: domain-security
  name: MailSenpai Domain Security
  slug: mailsenpai-domain-security
  summary_line: TLSv1.3 · DMARC
skill_count: 3
skills:
- name: mailsenpai-suppression-add-remove
  slug: mailsenpai-suppression-add-remove
  url: https://artifacts.apis.io/mailsenpai/skills/mailsenpai-suppression-add-remove.md
- name: mailsenpai-webhook-setup-and-test
  slug: mailsenpai-webhook-setup-and-test
  url: https://artifacts.apis.io/mailsenpai/skills/mailsenpai-webhook-setup-and-test.md
- name: mailsenpai-website-forms-submit-and-retrieve
  slug: mailsenpai-website-forms-submit-and-retrieve
  url: https://artifacts.apis.io/mailsenpai/skills/mailsenpai-website-forms-submit-and-retrieve.md
slug: mailsenpai
tags:
- Email Marketing
- SMTP relay
- Artificial Intelligence
- Newsletter platform
- Transactional Email
website: https://en.mailsenpai.com/
---
