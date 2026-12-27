---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Paid (free trial) · Self-serve signup
  onboarding: self-serve
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - rate-limits
  - security
  - sandbox
  trial: true
  try_now: true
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
    dry_run_mode: true
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: hosted
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: true
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 62.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 17
  human_in_the_loop: 0
  name: SMS Vert Pro Agentic Access
  operation_count: 26
  slug: smsvertpro-com-agentic-access
  summary_line: 26 operations · 17 acting
api_count: 1
apis:
- description: Hosted remote MCP server (streamable HTTP) letting AI assistants send SMS, check credits, read reports and replies, and run OTP flows; Bearer token or OAuth with dynamic client registration.
  name: SMS Vert Pro MCP Server
  slug: sms-vert-pro-mcp-server
- baseURL: https://www.smsvertpro.com/api/v2
  baseurl_source: declared
  description: Obtenir ou renouveler le token d'API.
  name: SMS Vert Pro Authentification API
  slug: smsvertpro-com-authentification-api
- baseURL: https://www.smsvertpro.com/api/v2
  baseurl_source: declared
  description: Solde, informations, tarif, sous-comptes et transferts de crédits.
  name: SMS Vert Pro Compte API
  slug: smsvertpro-com-compte-api
- baseURL: https://www.smsvertpro.com/api/v2
  baseurl_source: declared
  description: Listes de contacts et contacts, avec champs personnalisés.
  name: SMS Vert Pro Contacts API
  slug: smsvertpro-com-contacts-api
- baseURL: https://www.smsvertpro.com/api/v2
  baseurl_source: declared
  description: Envoyer des SMS, immédiatement ou en différé, et annuler un envoi programmé.
  name: SMS Vert Pro Envoi API
  slug: smsvertpro-com-envoi-api
- baseURL: https://www.smsvertpro.com/api/v2
  baseurl_source: declared
  description: Numéros désinscrits (STOP), exclus de tous les envois.
  name: SMS Vert Pro Liste noire API
  slug: smsvertpro-com-liste-noire-api
- baseURL: https://www.smsvertpro.com/api/v2
  baseurl_source: declared
  description: Codes de vérification à usage unique envoyés par SMS.
  name: SMS Vert Pro OTP API
  slug: smsvertpro-com-otp-api
- baseURL: https://www.smsvertpro.com/api/v2
  baseurl_source: declared
  description: Statut de remise de chaque SMS et réponses reçues.
  name: SMS Vert Pro Rapports et réponses API
  slug: smsvertpro-com-rapports-et-reponses-api
artifact_total: 26
common:
- group: auth
  href: https://artifacts.apis.io/smsvertpro-com/security/smsvertpro-com-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/smsvertpro-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/smsvertpro-com/well-known/smsvertpro-com-smsvertpro-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/smsvertpro-com-smsvertpro-security.txt
- group: auth
  href: https://artifacts.apis.io/smsvertpro-com/well-known/smsvertpro-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/smsvertpro-com-security.txt
- group: auth
  href: https://artifacts.apis.io/smsvertpro-com/security/smsvertpro-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/smsvertpro-com-vulnerability-disclosure.yml
- group: other
  href: https://artifacts.apis.io/smsvertpro-com/capabilities/smsvertpro-com-capability-edges.yml
  title: SMS Vert Pro Business Capability Map
  type: X-CapabilityMap
  url: capabilities/smsvertpro-com-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/smsvertpro-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/smsvertpro-com/agentic-access/smsvertpro-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/smsvertpro-com-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/smsvertpro-com/rate-limits/smsvertpro-com-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/smsvertpro-com-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/smsvertpro-com/plans/smsvertpro-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/smsvertpro-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/smsvertpro-com/rules/smsvertpro-com-rules.yml
  title: ''
  type: Spectral
  url: rules/smsvertpro-com-rules.yml
- group: design
  href: https://artifacts.apis.io/smsvertpro-com/json-ld/smsvertpro-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/smsvertpro-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/smsvertpro-com/vocabulary/smsvertpro-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/smsvertpro-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/smsvertpro-com/data-model/smsvertpro-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/smsvertpro-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/smsvertpro-com/conventions/smsvertpro-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/smsvertpro-com-conventions.yml
- group: start
  href: https://artifacts.apis.io/smsvertpro-com/sandbox/smsvertpro-com-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/smsvertpro-com-sandbox.yml
- group: design
  href: https://artifacts.apis.io/smsvertpro-com/errors/smsvertpro-com-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/smsvertpro-com-error-codes.yml
- group: design
  href: https://artifacts.apis.io/smsvertpro-com/errors/smsvertpro-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/smsvertpro-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/smsvertpro-com/conformance/smsvertpro-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/smsvertpro-com-conformance.yml
- group: build
  href: https://artifacts.apis.io/smsvertpro-com/mcp/smsvertpro-com-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/smsvertpro-com-tool-crosswalk.yml
- group: build
  href: https://artifacts.apis.io/smsvertpro-com/integrations/smsvertpro-com-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/smsvertpro-com-integration-edges.yml
- group: build
  href: https://artifacts.apis.io/smsvertpro-com/packages/smsvertpro-com-packages.yml
  title: ''
  type: SDKs
  url: packages/smsvertpro-com-packages.yml
- group: build
  href: https://artifacts.apis.io/smsvertpro-com/packages/smsvertpro-com-packages.yml
  title: ''
  type: Packages
  url: packages/smsvertpro-com-packages.yml
- group: auth
  href: https://artifacts.apis.io/smsvertpro-com/authentication/smsvertpro-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/smsvertpro-com-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://www.smsvertpro.com/
- group: agent
  href: https://artifacts.apis.io/smsvertpro-com/llms/smsvertpro-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/smsvertpro-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/smsvertpro-com/mcp/smsvertpro-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/smsvertpro-com-mcp.yml
- group: agent
  href: https://artifacts.apis.io/smsvertpro-com/well-known/smsvertpro-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/smsvertpro-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/smsvertpro-com/hosts/smsvertpro-com-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/smsvertpro-com-hosts.yml
- group: auth
  href: https://artifacts.apis.io/smsvertpro-com/security/smsvertpro-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/smsvertpro-com-domain-security.yml
- group: docs
  title: ''
  type: Documentation
  url: https://www.smsvertpro.com/api/doc-v2.php
- group: docs
  title: ''
  type: APIReference
  url: https://www.smsvertpro.com/api/doc-v2.php
- group: commercial
  title: ''
  type: Pricing
  url: https://www.smsvertpro.com/tarifs/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.smsvertpro.com/mentions-legales/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.smsvertpro.com/politique-de-confidentialite/
- group: operate
  title: ''
  type: Support
  url: https://www.smsvertpro.com/contact/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/3-bees-online
- group: build
  title: ''
  type: Integrations
  url: https://www.smsvertpro.com/integration-ia/
created: '2026-11-24'
description: SMS Vert Pro is a French professional SMS platform published since 2009 by 3 Bees Online SAS. It offers marketing and transactional SMS, RCS, OTP codes, contact lists and sub-accounts through a REST API (OpenAPI 3.1, bearer token), a hosted remote MCP server with OAuth, and open-source MCP servers in Python, TypeScript and PHP. Pricing is prepaid per SMS with no subscription, 10 free SMS to test, and online signup with business accounts validated by the team before activation.
json_schemas:
- name: CampaignReport
  property_count: 7
  slug: smsvertpro-com-campaign-report
- name: ContactRef
  property_count: 2
  slug: smsvertpro-com-contact-ref
- name: Contact
  property_count: 7
  slug: smsvertpro-com-contact
- name: DeliveryStatus
  property_count: 0
  slug: smsvertpro-com-delivery-status
- name: Login
  property_count: 2
  slug: smsvertpro-com-login
- name: SendSmsRequest
  property_count: 3
  slug: smsvertpro-com-send-sms-request
- name: SendSmsResponse
  property_count: 8
  slug: smsvertpro-com-send-sms-response
jsonld:
- class_count: 11
  name: Smsvertpro Com Context
  property_count: 27
  slug: smsvertpro-com-context
layout: provider
mcp_servers:
- description: Remote MCP server at www.smsvertpro.com over streamable HTTP requiring OAuth; 10 tools listed.
  name: SMS Vert Pro MCP Server
  slug: sms-vert-pro-mcp-server
modified: '2026-12-03'
name: SMS Vert Pro
nav: Providers
network: true
overview: 'SMS Vert Pro publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 8 APIs, including Authentification API, Compte API, Contacts API, and 5 more. Tagged areas include SMS, Marketing, Messaging, France, and MCP.


  The SMS Vert Pro catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  SMS Vert Pro''s developer surface includes sandbox, authentication, documentation, API reference, pricing, support, and 31 more developer resources.'
plans:
- name: SMS Vert Pro Plans Pricing
  plan_count: 6
  slug: smsvertpro-com-plans-pricing
random_paper: 9
rate_limits:
- limit_count: 1
  name: SMS Vert Pro Rate Limits
  slug: smsvertpro-com-rate-limits
rules:
- authorship: generated
  effective_rule_count: 100
  extends:
  - spectral:oas
  name: SMS Vert Pro API Rules
  rule_count: 59
  severity_counts:
    error: 54
    hint: 0
    info: 1
    warn: 4
  slug: smsvertpro-com-rules
score:
  band: strong
  composite: 55.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.92
      facet: regulatory
      mean: 20.4
      score: 26.5
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 55.12
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 55.33
  coverage:
    artifact_dirs: 29
    catalog_earned: 80.8
    catalog_earned_first_party: 20.0
    catalog_gap: 34.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: -1.7
  facets:
    access_clarity: 51.1
    contract_governance: 22.0
    contract_quality: 74.1
    developer_ergonomics: 52.9
    discoverability: 88.3
    operational_transparency: 33.3
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - france
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - france-iberia
  previous_composite: 57.0
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 7
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Telecommunications
    regime_id: telecommunications
    score: 26.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: SMS Vert Pro Authentication
  slug: smsvertpro-com-authentication
  summary_line: http/oauth2 · 2 schemes
- kind: domain-security
  name: SMS Vert Pro Domain Security
  slug: smsvertpro-com-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: vulnerability-disclosure
  name: SMS Vert Pro Vulnerability Disclosure
  slug: smsvertpro-com-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 2
skills:
- name: otp-verification
  slug: smsvertpro-com-otp
  url: https://artifacts.apis.io/smsvertpro-com/skills/smsvertpro-com-otp.md
- name: send-sms
  slug: smsvertpro-com-send-sms
  url: https://artifacts.apis.io/smsvertpro-com/skills/smsvertpro-com-send-sms.md
slug: smsvertpro-com
tags:
- SMS
- Marketing
- Messaging
- France
- MCP
- OTP
- RCS
- Transactional Messaging
website: https://www.smsvertpro.com/
---
