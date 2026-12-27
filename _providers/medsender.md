---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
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
    well_known_catalog: true
  schema_version: '0.2'
  score: 43.4
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 12
  human_in_the_loop: 0
  name: Medsender Agentic Access
  operation_count: 28
  slug: medsender-agentic-access
  summary_line: 28 operations · 12 acting
api_count: 1
apis:
- baseURL: https://api.medsender.com/api/v2
  baseurl_source: declared
  description: The AI Documents API from Medsender — 2 operation(s) for ai documents.
  name: Medsender AI Documents API
  slug: medsender-ai-documents-api
- baseURL: https://api.medsender.com/api/v2
  baseurl_source: declared
  description: The Clients API from Medsender — 2 operation(s) for clients.
  name: Medsender Clients API
  slug: medsender-clients-api
- baseURL: https://api.medsender.com/api/v2
  baseurl_source: declared
  description: The Fax Numbers API from Medsender — 2 operation(s) for fax numbers.
  name: Medsender Fax Numbers API
  slug: medsender-fax-numbers-api
- baseURL: https://api.medsender.com/api/v2
  baseurl_source: declared
  description: The Received Faxes API from Medsender — 4 operation(s) for received faxes.
  name: Medsender Received Faxes API
  slug: medsender-received-faxes-api
- baseURL: https://api.medsender.com/api/v2
  baseurl_source: declared
  description: The Secure Links API from Medsender — 2 operation(s) for secure links.
  name: Medsender Secure Links API
  slug: medsender-secure-links-api
- baseURL: https://api.medsender.com/api/v2
  baseurl_source: declared
  description: The Sent Faxes API from Medsender — 2 operation(s) for sent faxes.
  name: Medsender Sent Faxes API
  slug: medsender-sent-faxes-api
- baseURL: https://api.medsender.com/api/v2
  baseurl_source: declared
  description: The V3 Fax Numbers API from Medsender — 1 operation(s) for v3 fax numbers.
  name: Medsender V3 Fax Numbers API
  slug: medsender-v3-fax-numbers-api
- baseURL: https://api.medsender.com/api/v2
  baseurl_source: declared
  description: The V3 Received Faxes API from Medsender — 2 operation(s) for v3 received faxes.
  name: Medsender V3 Received Faxes API
  slug: medsender-v3-received-faxes-api
- baseURL: https://api.medsender.com/api/v2
  baseurl_source: declared
  description: The V3 Sent Faxes API from Medsender — 2 operation(s) for v3 sent faxes.
  name: Medsender V3 Sent Faxes API
  slug: medsender-v3-sent-faxes-api
artifact_total: 27
asyncapis:
- description: ''
  name: Medsender Webhooks
  slug: medsender-webhooks
common:
- group: other
  href: https://artifacts.apis.io/medsender/capabilities/medsender-capability-edges.yml
  title: Medsender Business Capability Map
  type: CapabilityMap
  url: capabilities/medsender-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/medsender/agentic-access/medsender-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/medsender-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/medsender/rules/medsender-rules.yml
  title: ''
  type: Spectral
  url: rules/medsender-rules.yml
- group: design
  href: https://artifacts.apis.io/medsender/json-ld/medsender-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/medsender-context.jsonld
- group: design
  href: https://artifacts.apis.io/medsender/vocabulary/medsender-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/medsender-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/medsender/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/medsender/asyncapi/medsender-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/medsender-webhooks.yml
- group: design
  href: https://artifacts.apis.io/medsender/data-model/medsender-data-model.yml
  title: ''
  type: DataModel
  url: data-model/medsender-data-model.yml
- group: auth
  href: https://artifacts.apis.io/medsender/authentication/medsender-authentication.yml
  title: ''
  type: Authentication
  url: authentication/medsender-authentication.yml
- group: design
  href: https://artifacts.apis.io/medsender/lifecycle/medsender-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/medsender-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/medsender/errors/medsender-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/medsender-problem-types.yml
- group: design
  href: https://artifacts.apis.io/medsender/conformance/medsender-conformance.yml
  title: ''
  type: Conformance
  url: conformance/medsender-conformance.yml
- group: agent
  href: https://artifacts.apis.io/medsender/llms/medsender-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/medsender-llms.txt
- group: auth
  href: https://artifacts.apis.io/medsender/well-known/medsender-help-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/medsender-help-security.txt
- group: agent
  href: https://artifacts.apis.io/medsender/well-known/medsender-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/medsender-well-known.yml
- group: other
  href: https://artifacts.apis.io/medsender/hosts/medsender-hosts.yml
  title: ''
  type: Hosts
  url: hosts/medsender-hosts.yml
- group: other
  href: https://artifacts.apis.io/medsender/vendors/medsender-vendors.yml
  title: ''
  type: Vendors
  url: vendors/medsender-vendors.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.medsender.com/
- group: start
  title: ''
  type: SignUp
  url: https://medsender.com/sign-up
- group: company
  title: ''
  type: Newsroom
  url: https://medsender.com/press
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/medsender
- group: auth
  href: https://artifacts.apis.io/medsender/security/medsender-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/medsender-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/medsender/security/medsender-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/medsender-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://medsender.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://app.medsender.com/login
- group: docs
  title: ''
  type: Documentation
  url: https://medsender.com/resources
- group: docs
  title: ''
  type: APIReference
  url: https://medsender.com/fax-api
- group: start
  title: ''
  type: GettingStarted
  url: https://medsender.com/demo
- group: operate
  title: ''
  type: Support
  url: https://medsender.com/support
- group: company
  title: ''
  type: Blog
  url: https://medsender.com/resources?type=blog
- group: commercial
  title: ''
  type: Pricing
  url: https://medsender.com/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://medsender.com/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://medsender.com/privacy-policy
created: '2026-11-15'
description: Medsender provides AI‑powered fax, referral management, and call automation solutions for healthcare practices. By automating front‑office communications, it helps clinics reduce patient wait times, improve referral conversion, and maintain HIPAA‑compliant, end‑to‑end encrypted data handling. The platform integrates with major EMR systems and offers a secure fax API, AI‑driven voice calling, and a referral leakage calculator to streamline administrative workflows.
image: https://cdn.prod.website-files.com/6a342e6cb22a2399879d503c/6a872a3a3bfe2f3b8f4e0761_medsender-share-card.png
json_schemas:
- name: Email
  property_count: 17
  slug: medsender-email
- name: ReceivedFax
  property_count: 27
  slug: medsender-received-fax
- name: SentFaxCreateRequest
  property_count: 10
  slug: medsender-sent-fax-create-request
- name: SentFax
  property_count: 19
  slug: medsender-sent-fax
- name: V3SentFaxCreateRequest
  property_count: 10
  slug: medsender-v3-sent-fax-create-request
- name: V3SentFaxDetail
  property_count: 20
  slug: medsender-v3-sent-fax-detail
jsonld:
- class_count: 52
  name: Medsender Context
  property_count: 139
  slug: medsender-context
layout: provider
modified: '2026-11-15'
name: Medsender
nav: Providers
network: true
overview: 'Medsender publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 9 APIs, including AI Documents API, Clients API, Fax Numbers API, and 6 more. Tagged areas include Referral Management, Fax Automation, Patient Recapture, Call Automation, and EHR Integration.


  The Medsender catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Medsender''s developer surface includes authentication, signup flow, documentation, API reference, getting-started guide, support, engineering blog, and 26 more developer resources.'
random_paper: 31
rules:
- authorship: generated
  effective_rule_count: 97
  extends:
  - spectral:oas
  name: Medsender API Rules
  rule_count: 56
  severity_counts:
    error: 52
    hint: 0
    info: 1
    warn: 3
  slug: medsender-rules
score:
  band: developing
  composite: 53.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.82
      facet: regulatory
      mean: 12.1
      score: 24.2
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 52.38
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 53.49
  coverage:
    artifact_dirs: 26
    catalog_earned: 62.8
    catalog_earned_first_party: 0.0
    catalog_gap: 52.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 22.0
    contract_quality: 73.4
    developer_ergonomics: 48.3
    discoverability: 85.7
    operational_transparency: 35.7
  previous_composite: 53.5
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 9
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 24.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/medsender/medsender-2026-12-08T230620.png
security:
- kind: authentication
  name: Medsender Authentication
  slug: medsender-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Medsender Domain Security
  slug: medsender-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Medsender Trust Center
  slug: medsender-trust-center
  summary_line: trust center published
skill_count: 5
skills:
- name: medsender-create-and-retrieve-client
  slug: medsender-create-and-retrieve-client
  url: https://artifacts.apis.io/medsender/skills/medsender-create-and-retrieve-client.md
- name: medsender-provision-fax-number
  slug: medsender-provision-fax-number
  url: https://artifacts.apis.io/medsender/skills/medsender-provision-fax-number.md
- name: medsender-receive-and-forward-fax
  slug: medsender-receive-and-forward-fax
  url: https://artifacts.apis.io/medsender/skills/medsender-receive-and-forward-fax.md
- name: medsender-secure-links-send-and-retrieve
  slug: medsender-secure-links-send-and-retrieve
  url: https://artifacts.apis.io/medsender/skills/medsender-secure-links-send-and-retrieve.md
- name: medsender-send-and-retrieve-fax
  slug: medsender-send-and-retrieve-fax
  url: https://artifacts.apis.io/medsender/skills/medsender-send-and-retrieve-fax.md
slug: medsender
tags:
- Referral Management
- Fax Automation
- Patient Recapture
- Call Automation
- EHR Integration
website: https://medsender.com/
---
