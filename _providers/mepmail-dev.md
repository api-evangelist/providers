---
access_model:
  confidence: high
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: verified
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: half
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
    pagination_ratio: paginated
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: true
    well_known_catalog: true
  schema_version: '0.2'
  score: 65.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 100
  human_in_the_loop: 2
  name: MepMail Agentic Access
  operation_count: 156
  slug: mepmail-dev-agentic-access
  summary_line: 156 operations · 100 acting · 2 human-in-the-loop
api_count: 1
apis:
- baseURL: https://api.mepmail.dev
  baseurl_source: declared
  description: Plan, usage and deliverability of the team.
  name: MepMail Account API
  slug: mepmail-dev-account-api
- baseURL: https://api.mepmail.dev
  baseurl_source: declared
  description: Keys that authenticate API calls.
  name: MepMail API keys API
  slug: mepmail-dev-api-keys-api
- baseURL: https://api.mepmail.dev
  baseurl_source: declared
  description: Resend's audience-scoped contact routes, kept for SDK compatibility.
  name: MepMail Audiences API
  slug: mepmail-dev-audiences-api
- baseURL: https://api.mepmail.dev
  baseurl_source: declared
  description: One email to a whole segment.
  name: MepMail Broadcasts API
  slug: mepmail-dev-broadcasts-api
- baseURL: https://api.mepmail.dev
  baseurl_source: declared
  description: Custom fields stored on every contact.
  name: MepMail Contact properties API
  slug: mepmail-dev-contact-properties-api
- baseURL: https://api.mepmail.dev
  baseurl_source: declared
  description: The people you send to, their topics and segments.
  name: MepMail Contacts API
  slug: mepmail-dev-contacts-api
- baseURL: https://api.mepmail.dev
  baseurl_source: declared
  description: Sending domains and their DNS records.
  name: MepMail Domains API
  slug: mepmail-dev-domains-api
- baseURL: https://api.mepmail.dev
  baseurl_source: declared
  description: Send, schedule, read and cancel emails.
  name: MepMail Emails API
  slug: mepmail-dev-emails-api
- baseURL: https://api.mepmail.dev
  baseurl_source: declared
  description: Saved contact filters for broadcasts.
  name: MepMail Segments API
  slug: mepmail-dev-segments-api
- baseURL: https://api.mepmail.dev
  baseurl_source: declared
  description: Addresses MepMail will not send to (bounces, complaints, unsubscribes).
  name: MepMail Suppressions API
  slug: mepmail-dev-suppressions-api
- baseURL: https://api.mepmail.dev
  baseurl_source: declared
  description: Reusable email content.
  name: MepMail Templates API
  slug: mepmail-dev-templates-api
- baseURL: https://api.mepmail.dev
  baseurl_source: declared
  description: Subscription topics contacts can opt in and out of.
  name: MepMail Topics API
  slug: mepmail-dev-topics-api
- baseURL: https://api.mepmail.dev
  baseurl_source: declared
  description: Signed event deliveries to your endpoints.
  name: MepMail Webhooks API
  slug: mepmail-dev-webhooks-api
artifact_total: 33
asyncapis:
- description: ''
  name: Mepmail Dev Webhooks
  slug: mepmail-dev-webhooks
common:
- group: other
  href: https://artifacts.apis.io/mepmail-dev/capabilities/mepmail-dev-capability-edges.yml
  title: MepMail Business Capability Map
  type: CapabilityMap
  url: capabilities/mepmail-dev-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/mepmail-dev/agentic-access/mepmail-dev-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/mepmail-dev-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/mepmail-dev/rate-limits/mepmail-dev-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/mepmail-dev-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/mepmail-dev/plans/mepmail-dev-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/mepmail-dev-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/mepmail-dev/rules/mepmail-dev-rules.yml
  title: ''
  type: Spectral
  url: rules/mepmail-dev-rules.yml
- group: design
  href: https://artifacts.apis.io/mepmail-dev/json-ld/mepmail-dev-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/mepmail-dev-context.jsonld
- group: design
  href: https://artifacts.apis.io/mepmail-dev/vocabulary/mepmail-dev-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/mepmail-dev-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/mepmail-dev/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/mepmail-dev/asyncapi/mepmail-dev-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/mepmail-dev-webhooks.yml
- group: design
  href: https://artifacts.apis.io/mepmail-dev/data-model/mepmail-dev-data-model.yml
  title: ''
  type: DataModel
  url: data-model/mepmail-dev-data-model.yml
- group: build
  href: https://artifacts.apis.io/mepmail-dev/cli/mepmail-dev-cli.yml
  title: ''
  type: CLI
  url: cli/mepmail-dev-cli.yml
- group: design
  href: https://artifacts.apis.io/mepmail-dev/conventions/mepmail-dev-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/mepmail-dev-conventions.yml
- group: design
  href: https://artifacts.apis.io/mepmail-dev/conventions/mepmail-dev-conventions.yml
  title: ''
  type: Conventions
  url: conventions/mepmail-dev-conventions.yml
- group: auth
  title: ''
  type: Compliance
  url: https://mepmail.dev/security
- group: auth
  href: https://artifacts.apis.io/mepmail-dev/authentication/mepmail-dev-authentication.yml
  title: ''
  type: Authentication
  url: authentication/mepmail-dev-authentication.yml
- group: design
  href: https://artifacts.apis.io/mepmail-dev/errors/mepmail-dev-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/mepmail-dev-problem-types.yml
- group: design
  href: https://artifacts.apis.io/mepmail-dev/conformance/mepmail-dev-conformance.yml
  title: ''
  type: Conformance
  url: conformance/mepmail-dev-conformance.yml
- group: agent
  href: https://artifacts.apis.io/mepmail-dev/llms/mepmail-dev-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/mepmail-dev-llms.txt
- group: auth
  href: https://artifacts.apis.io/mepmail-dev/well-known/mepmail-dev-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/mepmail-dev-security.txt
- group: agent
  href: https://artifacts.apis.io/mepmail-dev/well-known/mepmail-dev-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/mepmail-dev-well-known.yml
- group: other
  href: https://artifacts.apis.io/mepmail-dev/hosts/mepmail-dev-hosts.yml
  title: ''
  type: Hosts
  url: hosts/mepmail-dev-hosts.yml
- group: other
  href: https://artifacts.apis.io/mepmail-dev/vendors/mepmail-dev-vendors.yml
  title: ''
  type: Vendors
  url: vendors/mepmail-dev-vendors.yml
- group: build
  href: https://artifacts.apis.io/mepmail-dev/packages/mepmail-dev-packages.yml
  title: ''
  type: SDKs
  url: packages/mepmail-dev-packages.yml
- group: build
  href: https://artifacts.apis.io/mepmail-dev/packages/mepmail-dev-packages.yml
  title: ''
  type: Packages
  url: packages/mepmail-dev-packages.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://mepmail.dev/terms
- group: operate
  title: ''
  type: Support
  url: https://mepmail.dev/support
- group: operate
  title: ''
  type: StatusPage
  url: https://mepmail.dev/status
- group: auth
  title: ''
  type: Security
  url: https://mepmail.dev/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://mepmail.dev/privacy
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/je4ndev
- group: operate
  title: ''
  type: ChangeLog
  url: https://mepmail.dev/changelog
- group: commercial
  title: ''
  type: Pricing
  url: https://mepmail.dev/pricing
- group: start
  title: ''
  type: SignUp
  url: https://mepmail.dev/signup
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.mepmail.dev/quickstart
- group: docs
  title: ''
  type: Documentation
  url: https://docs.mepmail.dev/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://api.mepmail.dev`
- group: docs
  title: ''
  type: APIReference
  url: https://docs.mepmail.dev/api-reference
- group: auth
  href: https://artifacts.apis.io/mepmail-dev/security/mepmail-dev-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/mepmail-dev-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/mepmail-dev/security/mepmail-dev-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/mepmail-dev-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/mepmail-dev/security/mepmail-dev-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/mepmail-dev-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://mepmail.dev/
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://mepmail.dev/.well-known/agent-skills/index.json
created: '2026-11-18'
description: MepMail provides an Email API and mailbox service for applications and AI agents. It offers sending, receiving, and managing email through a modern RESTful interface, with support for SMTP and MCP integrations. The platform includes features like delivery statistics, bounce handling, and abuse protection, targeting developers building communication capabilities into their products.
image: https://mepmail.dev/og.jpg
json_schemas:
- name: BatchGetContactsResponse
  property_count: 3
  slug: mepmail-dev-batch-get-contacts-response
- name: CreateDomainResponse
  property_count: 10
  slug: mepmail-dev-create-domain-response
- name: GetDomainResponse
  property_count: 11
  slug: mepmail-dev-get-domain-response
- name: ListContactsResponse
  property_count: 3
  slug: mepmail-dev-list-contacts-response
- name: SendEmailRequest
  property_count: 14
  slug: mepmail-dev-send-email-request
- name: UsageResponse
  property_count: 9
  slug: mepmail-dev-usage-response
jsonld:
- class_count: 91
  name: Mepmail Dev Context
  property_count: 112
  slug: mepmail-dev-context
layout: provider
modified: '2026-11-18'
name: MepMail
nav: Providers
network: true
overview: 'MepMail publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 13 APIs, including Account API, API keys API, Audiences API, and 10 more. Tagged areas include Email, Services, Communications, and Developers.


  The MepMail catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  MepMail''s developer surface includes CLI, authentication, support, changelog, pricing, signup flow, getting-started guide, and 35 more developer resources.'
plans:
- name: MepMail Plans Pricing
  plan_count: 8
  slug: mepmail-dev-plans-pricing
random_paper: 25
rate_limits:
- limit_count: 5
  name: MepMail Rate Limits
  slug: mepmail-dev-rate-limits
rules:
- authorship: generated
  effective_rule_count: 99
  extends:
  - spectral:oas
  name: MepMail API Rules
  rule_count: 58
  severity_counts:
    error: 47
    hint: 0
    info: 2
    warn: 9
  slug: mepmail-dev-rules
score:
  band: exemplar
  composite: 76.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.24
      facet: regulatory
      mean: 15.1
      score: 36.7
      weight: 0.15
    - against: peer mean
      contribution: 3.18
      facet: upsert
      mean: 7.06
      score: 38.9
      weight: 0.1
    base: 69.91
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 76.34
  coverage:
    artifact_dirs: 28
    catalog_earned: 81.8
    catalog_earned_first_party: 24.0
    catalog_gap: 33.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 74.5
    contract_governance: 22.0
    contract_quality: 85.1
    developer_ergonomics: 66.9
    discoverability: 75.0
    operational_transparency: 78.6
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 76.3
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 13
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 36.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 38.9
screenshot: https://apis.io/screenshots/mepmail-dev/mepmail-dev-2026-12-08T230754.png
security:
- kind: authentication
  name: MepMail Authentication
  slug: mepmail-dev-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: MepMail Domain Security
  slug: mepmail-dev-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: MepMail Vulnerability Disclosure
  slug: mepmail-dev-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: MepMail Trust Center
  slug: mepmail-dev-trust-center
  summary_line: SOC 2, ISO 27001, GDPR
skill_count: 4
skills:
- name: mepmail-dev-contact-lifecycle
  slug: mepmail-dev-contact-lifecycle
  url: https://artifacts.apis.io/mepmail-dev/skills/mepmail-dev-contact-lifecycle.md
- name: mepmail-dev-create-and-publish-template
  slug: mepmail-dev-create-and-publish-template
  url: https://artifacts.apis.io/mepmail-dev/skills/mepmail-dev-create-and-publish-template.md
- name: mepmail-dev-manage-webhooks
  slug: mepmail-dev-manage-webhooks
  url: https://artifacts.apis.io/mepmail-dev/skills/mepmail-dev-manage-webhooks.md
- name: mepmail-dev-send-email-and-retrieve
  slug: mepmail-dev-send-email-and-retrieve
  url: https://artifacts.apis.io/mepmail-dev/skills/mepmail-dev-send-email-and-retrieve.md
slug: mepmail-dev
tags:
- Email
- Services
- Communications
- Developers
website: https://mepmail.dev/
---
