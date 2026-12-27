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
    protected_resource_metadata: verified
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 61.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 22
  human_in_the_loop: 1
  name: FaxTerra Agentic Access
  operation_count: 36
  slug: faxterra-com-agentic-access
  summary_line: 36 operations · 22 acting · 1 human-in-the-loop
api_count: 1
apis:
- baseURL: https://faxterra.com/api/v1
  baseurl_source: declared
  description: 'An owner or admin creates an API key in Settings, under Developer tools, for the account’s own software. It is shown once, acts in that account as the member who made it, and stops when revoked there '
  name: FaxTerra Account API
  slug: faxterra-com-account-api
- baseURL: https://faxterra.com/api/v1
  baseurl_source: declared
  description: Buy pages, a plan or the one-time number.
  name: FaxTerra Billing API
  slug: faxterra-com-billing-api
- baseURL: https://faxterra.com/api/v1
  baseurl_source: declared
  description: Send, quote and follow faxes sent from the account.
  name: FaxTerra Faxes API
  slug: faxterra-com-faxes-api
- baseURL: https://faxterra.com/api/v1
  baseurl_source: declared
  description: The guide, this document and the price list.
  name: FaxTerra Meta API
  slug: faxterra-com-meta-api
- baseURL: https://faxterra.com/api/v1
  baseurl_source: declared
  description: FaxTerra’s directory of verified fax numbers, and the account’s address book.
  name: FaxTerra Numbers API
  slug: faxterra-com-numbers-api
- baseURL: https://faxterra.com/api/v1
  baseurl_source: declared
  description: Faxes the account’s numbers received.
  name: FaxTerra Received faxes API
  slug: faxterra-com-received-faxes-api
- baseURL: https://faxterra.com/api/v1
  baseurl_source: declared
  description: A person signs in with an emailed code, accepting the Terms. An API key (below) needs no sign-in.
  name: FaxTerra Sign In API
  slug: faxterra-com-sign-in-api
- baseURL: https://faxterra.com/api/v1
  baseurl_source: declared
  description: Upload a document, then finalize it before sending.
  name: FaxTerra Uploads API
  slug: faxterra-com-uploads-api
- baseURL: https://faxterra.com/api/v1
  baseurl_source: declared
  description: 'An owner or admin adds an https endpoint in Settings, under Developer tools, and chooses its events; each is a POST of a WebhookEvent. It is signed: FaxTerra-Signature is t=<unix seconds>,v1=<hex HMAC'
  name: FaxTerra Webhooks API
  slug: faxterra-com-webhooks-api
artifact_total: 29
asyncapis:
- description: ''
  name: Faxterra Com Webhooks
  slug: faxterra-com-webhooks
common:
- group: other
  href: https://artifacts.apis.io/faxterra-com/capabilities/faxterra-com-capability-edges.yml
  title: FaxTerra Business Capability Map
  type: CapabilityMap
  url: capabilities/faxterra-com-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/faxterra-com/agentic-access/faxterra-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/faxterra-com-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/faxterra-com/plans/faxterra-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/faxterra-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/faxterra-com/rules/faxterra-com-rules.yml
  title: ''
  type: Spectral
  url: rules/faxterra-com-rules.yml
- group: design
  href: https://artifacts.apis.io/faxterra-com/json-ld/faxterra-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/faxterra-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/faxterra-com/vocabulary/faxterra-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/faxterra-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/faxterra-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/faxterra-com/asyncapi/faxterra-com-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/faxterra-com-webhooks.yml
- group: design
  href: https://artifacts.apis.io/faxterra-com/data-model/faxterra-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/faxterra-com-data-model.yml
- group: operate
  href: https://artifacts.apis.io/faxterra-com/changelog/faxterra-com-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/faxterra-com-changelog.yml
- group: design
  href: https://artifacts.apis.io/faxterra-com/conventions/faxterra-com-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/faxterra-com-conventions.yml
- group: design
  href: https://artifacts.apis.io/faxterra-com/conventions/faxterra-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/faxterra-com-conventions.yml
- group: auth
  title: ''
  type: Compliance
  url: https://faxterra.com/trust
- group: auth
  href: https://artifacts.apis.io/faxterra-com/authentication/faxterra-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/faxterra-com-authentication.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://faxterra.com/uptime
- group: design
  href: https://artifacts.apis.io/faxterra-com/lifecycle/faxterra-com-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/faxterra-com-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/faxterra-com/errors/faxterra-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/faxterra-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/faxterra-com/conformance/faxterra-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/faxterra-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/faxterra-com/llms/faxterra-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/faxterra-com-llms.txt
- group: auth
  href: https://artifacts.apis.io/faxterra-com/well-known/faxterra-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/faxterra-com-security.txt
- group: agent
  href: https://artifacts.apis.io/faxterra-com/well-known/faxterra-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/faxterra-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/faxterra-com/hosts/faxterra-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/faxterra-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/faxterra-com/vendors/faxterra-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/faxterra-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://faxterra.com/terms
- group: operate
  title: ''
  type: Support
  url: https://faxterra.com/help
- group: auth
  title: ''
  type: Security
  url: https://faxterra.com/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://faxterra.com/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://faxterra.com/pricing
- group: start
  title: ''
  type: Login
  url: https://faxterra.com/auth/login
- group: operate
  title: ''
  type: ChangeLog
  url: https://faxterra.com/changelog
- group: start
  title: ''
  type: GettingStarted
  url: https://faxterra.com/developers/quickstart
- group: docs
  title: ''
  type: APIReference
  url: https://faxterra.com/developers/reference
- group: auth
  href: https://artifacts.apis.io/faxterra-com/security/faxterra-com-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/faxterra-com-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/faxterra-com/security/faxterra-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/faxterra-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/faxterra-com/security/faxterra-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/faxterra-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://faxterra.com
- group: docs
  title: ''
  type: Documentation
  url: https://faxterra.com/developers
created: '2026-12-02'
description: FaxTerra provides an online fax service that enables users to send and receive faxes instantly through web, mobile apps, or API integrations. The platform offers 10 free pages per month, with paid plans starting at $4.99 per month, and includes features such as no ads, no watermarks, and no need for a physical fax machine. It supports AI assistants and software applications to automate fax workflows, catering to businesses and individuals seeking reliable digital fax solutions.
image: https://faxterra.com/opengraph-image?5173ea8d473f8455
json_schemas:
- name: Account
  property_count: 10
  slug: faxterra-com-account
- name: Contact
  property_count: 5
  slug: faxterra-com-contact
- name: DirectoryLine
  property_count: 9
  slug: faxterra-com-directory-line
- name: Fax
  property_count: 23
  slug: faxterra-com-fax
- name: Pricing
  property_count: 6
  slug: faxterra-com-pricing
- name: ReceivedFax
  property_count: 12
  slug: faxterra-com-received-fax
jsonld:
- class_count: 9
  name: Faxterra Com Context
  property_count: 64
  slug: faxterra-com-context
layout: provider
modified: '2026-12-02'
name: FaxTerra
nav: Providers
network: true
overview: 'FaxTerra publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 9 APIs, including Account API, Billing API, Faxes API, and 6 more. Tagged areas include Company, Fax, Online Fax, and Communications.


  The FaxTerra catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  FaxTerra''s developer surface includes changelog, authentication, support, pricing, getting-started guide, API reference, documentation, and 30 more developer resources.'
plans:
- name: FaxTerra Plans Pricing
  plan_count: 8
  slug: faxterra-com-plans-pricing
random_paper: 25
rules:
- authorship: generated
  effective_rule_count: 97
  extends:
  - spectral:oas
  name: FaxTerra API Rules
  rule_count: 56
  severity_counts:
    error: 47
    hint: 0
    info: 2
    warn: 7
  slug: faxterra-com-rules
score:
  band: strong
  composite: 62.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.08
      facet: regulatory
      mean: 15.1
      score: 35.6
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 59.95
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 62.32
  coverage:
    artifact_dirs: 27
    catalog_earned: 69.8
    catalog_earned_first_party: 12.0
    catalog_gap: 45.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 74.5
    contract_governance: 35.6
    contract_quality: 72.9
    developer_ergonomics: 45.9
    discoverability: 75.0
    operational_transparency: 45.2
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 62.3
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 9
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: US
      standard: hipaa
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 35.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: FaxTerra Authentication
  slug: faxterra-com-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: FaxTerra Domain Security
  slug: faxterra-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: FaxTerra Vulnerability Disclosure
  slug: faxterra-com-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: FaxTerra Trust Center
  slug: faxterra-com-trust-center
  summary_line: HIPAA
skill_count: 5
skills:
- name: faxterra-com-accept-terms-and-get-account
  slug: faxterra-com-accept-terms-and-get-account
  url: https://artifacts.apis.io/faxterra-com/skills/faxterra-com-accept-terms-and-get-account.md
- name: faxterra-com-list-received-faxes
  slug: faxterra-com-list-received-faxes
  url: https://artifacts.apis.io/faxterra-com/skills/faxterra-com-list-received-faxes.md
- name: faxterra-com-manage-contacts
  slug: faxterra-com-manage-contacts
  url: https://artifacts.apis.io/faxterra-com/skills/faxterra-com-manage-contacts.md
- name: faxterra-com-send-fax
  slug: faxterra-com-send-fax
  url: https://artifacts.apis.io/faxterra-com/skills/faxterra-com-send-fax.md
- name: faxterra-com-webhook-test
  slug: faxterra-com-webhook-test
  url: https://artifacts.apis.io/faxterra-com/skills/faxterra-com-webhook-test.md
slug: faxterra-com
tags:
- Company
- Fax
- Online Fax
- Communications
website: https://faxterra.com
---
