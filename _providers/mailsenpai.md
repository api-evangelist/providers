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
    agent_skills: derived
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: verified
    idempotency: verified
    markdown_negotiation: na
    mcp_server: verified
    mcp_tool_quality: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    pagination_ratio: na
    protected_resource_metadata: verified
    rate_limit_signal: false
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 64.0
  scored_at: '2026-11-28'
agentic_access:
- acting_count: 6
  human_in_the_loop: 0
  name: SMTP Senpai (MailSenpai) Agentic Access
  operation_count: 13
  slug: mailsenpai-agentic-access
  summary_line: 13 operations · 6 acting
api_count: 1
apis:
- baseURL: https://app.mailsenpai.com/relay/v1
  baseurl_source: declared
  description: The Account API from SMTP Senpai (MailSenpai) — 1 operation(s) for account.
  name: SMTP Senpai (MailSenpai) Account API
  slug: mailsenpai-account-api
- baseURL: https://app.mailsenpai.com/relay/v1
  baseurl_source: declared
  description: The Log API from SMTP Senpai (MailSenpai) — 2 operation(s) for log.
  name: SMTP Senpai (MailSenpai) Log API
  slug: mailsenpai-log-api
- baseURL: https://app.mailsenpai.com/relay/v1
  baseurl_source: declared
  description: The Sending API from SMTP Senpai (MailSenpai) — 1 operation(s) for sending.
  name: SMTP Senpai (MailSenpai) Sending API
  slug: mailsenpai-sending-api
- baseURL: https://app.mailsenpai.com/relay/v1
  baseurl_source: declared
  description: The Suppression API from SMTP Senpai (MailSenpai) — 3 operation(s) for suppression.
  name: SMTP Senpai (MailSenpai) Suppression API
  slug: mailsenpai-suppression-api
- baseURL: https://app.mailsenpai.com/relay/v1
  baseurl_source: declared
  description: The Webhooks API from SMTP Senpai (MailSenpai) — 2 operation(s) for webhooks.
  name: SMTP Senpai (MailSenpai) Webhooks API
  slug: mailsenpai-webhooks-api
- baseURL: https://app.mailsenpai.com/relay/v1
  baseurl_source: declared
  description: The Website forms API from SMTP Senpai (MailSenpai) — 1 operation(s) for website forms.
  name: SMTP Senpai (MailSenpai) Website forms API
  slug: mailsenpai-website-forms-api
- baseURL: https://app.mailsenpai.com/relay/v1
  baseurl_source: declared
  description: The Account API from SMTP Senpai (MailSenpai) — 1 operation(s) for account.
  name: SMTP Senpai (MailSenpai) Account API
  slug: mailsenpai-account-api
- baseURL: https://app.mailsenpai.com/relay/v1
  baseurl_source: declared
  description: The Log API from SMTP Senpai (MailSenpai) — 2 operation(s) for log.
  name: SMTP Senpai (MailSenpai) Log API
  slug: mailsenpai-log-api
- baseURL: https://app.mailsenpai.com/relay/v1
  baseurl_source: declared
  description: The SMTP Senpai API API from SMTP Senpai (MailSenpai), for smtp senpai api.
  name: SMTP Senpai (MailSenpai) SMTP Senpai API
  slug: mailsenpai-smtp-senpai-api-api
artifact_total: 31
asyncapis:
- description: ''
  name: Mailsenpai Webhooks
  slug: mailsenpai-webhooks
common:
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
  title: ''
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
description: 'MailSenpai is an Italian email service for businesses, operating since 2016 with servers and data hosted in the European Union. It offers two products: an email marketing platform for newsletters and campaigns, and SMTP Senpai, a transactional email relay service with REST API and SMTP access. The service supports Italian and English support, provides DKIM signing, SPF/DKIM/DMARC checks, and detailed sending logs. Plans are tiered with a free trial and pricing in euros, targeting B2B outreach and marketing automation.'
finops:
- has_sources: true
  method: derived
  name: SMTP Senpai (MailSenpai) Finops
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
  name: SMTP Senpai (MailSenpai) MCP Server
  slug: mailsenpai-hosted-mcp-yml
modified: '2026-10-12'
name: SMTP Senpai (MailSenpai)
nav: Providers
network: true
overview: 'SMTP Senpai (MailSenpai) publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 9 APIs, including Account API, Log API, Sending API, and 6 more. Tagged areas include Email Marketing, B2B Outreach, SMTP relay, Artificial Intelligence, and Newsletter platform.


  The SMTP Senpai (MailSenpai) catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  SMTP Senpai (MailSenpai)''s developer surface includes authentication, signup flow, documentation, API reference, getting-started guide, support, engineering blog, and 34 more developer resources.'
plans:
- name: SMTP Senpai (MailSenpai) Plans Pricing
  plan_count: 2
  slug: mailsenpai-plans-pricing
- name: SMTP Senpai (MailSenpai) Price Estimates
  plan_count: 0
  slug: mailsenpai-price-estimates
random_paper: 19
rules:
- authorship: generated
  effective_rule_count: 101
  extends:
  - spectral:oas
  name: SMTP Senpai (MailSenpai) API Rules
  rule_count: 60
  severity_counts:
    error: 51
    hint: 0
    info: 2
    warn: 7
  slug: mailsenpai-rules
score:
  band: strong
  composite: 58.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.14
      facet: regulatory
      mean: 15.1
      score: 22.7
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 58.27
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 58.71
  coverage:
    artifact_dirs: 37
    catalog_earned: 70.8
    catalog_earned_first_party: 8.0
    catalog_gap: 44.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: -1.3
  facets:
    access_clarity: 63.8
    contract_governance: 35.6
    contract_quality: 74.4
    developer_ergonomics: 56.5
    discoverability: 91.7
    operational_transparency: 16.7
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - italy
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  previous_composite: 60.0
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 7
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
    score: 22.7
  schema_version: 0.30.0
  scored_at: '2026-11-28'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/mailsenpai/mailsenpai-2026-11-03T135252.png
security:
- kind: authentication
  name: SMTP Senpai (MailSenpai) Authentication
  slug: mailsenpai-authentication
  summary_line: 4 schemes
- kind: domain-security
  name: SMTP Senpai (MailSenpai) Domain Security
  slug: mailsenpai-domain-security
  summary_line: TLSv1.3 · DMARC
skill_count: 3
skills:
- name: mailsenpai-suppression-add-remove
  slug: mailsenpai-suppression-add-remove
- name: mailsenpai-webhook-setup-and-test
  slug: mailsenpai-webhook-setup-and-test
- name: mailsenpai-website-forms-submit-and-retrieve
  slug: mailsenpai-website-forms-submit-and-retrieve
slug: mailsenpai
tags:
- Email Marketing
- B2B Outreach
- SMTP relay
- Artificial Intelligence
- Newsletter platform
website: https://en.mailsenpai.com/
---
