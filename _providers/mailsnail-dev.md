---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Paid · Self-serve signup
  onboarding: self-serve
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
  dimensions:
    agent_card: near-conformant
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: false
    idempotency: documented
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 37.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 9
  human_in_the_loop: 1
  name: MailSnail Agentic Access
  operation_count: 14
  slug: mailsnail-dev-agentic-access
  summary_line: 14 operations · 9 acting · 1 human-in-the-loop
api_count: 1
apis:
- baseURL: https://api.mailsnail.dev/v1
  baseurl_source: declared
  description: Get an API key and pay for mail from a balance.
  name: MailSnail Accounts API
  slug: mailsnail-dev-accounts-api
- baseURL: https://api.mailsnail.dev/v1
  baseurl_source: declared
  description: Send and track physical letters.
  name: MailSnail Letters API
  slug: mailsnail-dev-letters-api
- baseURL: https://api.mailsnail.dev/v1
  baseurl_source: declared
  description: Send postcards. Temporarily unavailable.
  name: MailSnail Postcards API
  slug: mailsnail-dev-postcards-api
- baseURL: https://api.mailsnail.dev/v1
  baseurl_source: declared
  description: Proof a letter and get the price without charging.
  name: MailSnail Preview API
  slug: mailsnail-dev-preview-api
- baseURL: https://api.mailsnail.dev/v1
  baseurl_source: declared
  description: USPS address verification.
  name: MailSnail Verify API
  slug: mailsnail-dev-verify-api
artifact_total: 19
common:
- group: agent
  href: https://artifacts.apis.io/mailsnail-dev/agentic-access/mailsnail-dev-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/mailsnail-dev-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/mailsnail-dev/plans/mailsnail-dev-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/mailsnail-dev-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/mailsnail-dev/rules/mailsnail-dev-rules.yml
  title: ''
  type: Spectral
  url: rules/mailsnail-dev-rules.yml
- group: design
  href: https://artifacts.apis.io/mailsnail-dev/json-ld/mailsnail-dev-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/mailsnail-dev-context.jsonld
- group: design
  href: https://artifacts.apis.io/mailsnail-dev/vocabulary/mailsnail-dev-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/mailsnail-dev-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/mailsnail-dev/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/mailsnail-dev/data-model/mailsnail-dev-data-model.yml
  title: ''
  type: DataModel
  url: data-model/mailsnail-dev-data-model.yml
- group: design
  href: https://artifacts.apis.io/mailsnail-dev/conventions/mailsnail-dev-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/mailsnail-dev-conventions.yml
- group: design
  href: https://artifacts.apis.io/mailsnail-dev/conventions/mailsnail-dev-conventions.yml
  title: ''
  type: Conventions
  url: conventions/mailsnail-dev-conventions.yml
- group: auth
  href: https://artifacts.apis.io/mailsnail-dev/authentication/mailsnail-dev-authentication.yml
  title: ''
  type: Authentication
  url: authentication/mailsnail-dev-authentication.yml
- group: design
  href: https://artifacts.apis.io/mailsnail-dev/errors/mailsnail-dev-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/mailsnail-dev-problem-types.yml
- group: design
  href: https://artifacts.apis.io/mailsnail-dev/conformance/mailsnail-dev-conformance.yml
  title: ''
  type: Conformance
  url: conformance/mailsnail-dev-conformance.yml
- group: agent
  href: https://artifacts.apis.io/mailsnail-dev/llms/mailsnail-dev-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/mailsnail-dev-llms.txt
- group: other
  href: https://artifacts.apis.io/mailsnail-dev/a2a/mailsnail-dev-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/mailsnail-dev-a2a.yml
- group: auth
  href: https://artifacts.apis.io/mailsnail-dev/well-known/mailsnail-dev-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/mailsnail-dev-security.txt
- group: agent
  href: https://artifacts.apis.io/mailsnail-dev/well-known/mailsnail-dev-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/mailsnail-dev-well-known.yml
- group: other
  href: https://artifacts.apis.io/mailsnail-dev/hosts/mailsnail-dev-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/mailsnail-dev-hosts.yml
- group: other
  href: https://artifacts.apis.io/mailsnail-dev/vendors/mailsnail-dev-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/mailsnail-dev-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://mailsnail.dev/terms
- group: auth
  title: ''
  type: Security
  url: https://mailsnail.dev/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://mailsnail.dev/privacy
- group: auth
  href: https://artifacts.apis.io/mailsnail-dev/security/mailsnail-dev-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/mailsnail-dev-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/mailsnail-dev/security/mailsnail-dev-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/mailsnail-dev-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://mailsnail.dev/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://mailsnail.dev/developers
- group: docs
  title: ''
  type: Documentation
  url: https://mailsnail.dev/llms.txt
- group: docs
  title: ''
  type: APIReference
  url: https://mailsnail.dev/openapi.json
- group: company
  title: ''
  type: Blog
  url: https://mailsnail.dev/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://mailsnail.dev/pricing
- group: start
  title: ''
  type: GettingStarted
  url: https://mailsnail.dev/send
created: '2026-12-24'
description: MailSnail lets Claude, ChatGPT, Cursor and any AI agent mail real USPS letters and certified mail. No sign-in is required; the agent drafts the letter and you pay per letter by card. The service provides a streamable HTTP MCP endpoint for sending physical mail, address verification, balance checks, and cancellation. It integrates with AI workflows to automate physical correspondence.
image: https://mailsnail.dev/api/og?title=The+way+AI+agents+send+physical+mail&site=MailSnail
json_schemas:
- name: Address
  property_count: 8
  slug: mailsnail-dev-address
- name: LetterRequest
  property_count: 8
  slug: mailsnail-dev-letter-request
- name: LetterResponse
  property_count: 16
  slug: mailsnail-dev-letter-response
- name: NewAccount
  property_count: 9
  slug: mailsnail-dev-new-account
- name: PreviewResponse
  property_count: 12
  slug: mailsnail-dev-preview-response
- name: SendLetterRequest
  property_count: 10
  slug: mailsnail-dev-send-letter-request
jsonld:
- class_count: 11
  name: Mailsnail Dev Context
  property_count: 63
  slug: mailsnail-dev-context
layout: provider
modified: '2026-12-24'
name: MailSnail
nav: Providers
network: true
overview: 'MailSnail publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 5 APIs, including Accounts API, Letters API, Postcards API, and 2 more. Tagged areas include Company, Artificial Intelligence, Mail, Physical, and Automation.


  The MailSnail catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  MailSnail''s developer surface includes authentication, documentation, API reference, engineering blog, pricing, getting-started guide, and 24 more developer resources.'
plans:
- name: MailSnail Plans Pricing
  plan_count: 4
  slug: mailsnail-dev-plans-pricing
random_paper: 38
rules:
- authorship: generated
  effective_rule_count: 98
  extends:
  - spectral:oas
  name: MailSnail API Rules
  rule_count: 57
  severity_counts:
    error: 54
    hint: 0
    info: 2
    warn: 1
  slug: mailsnail-dev-rules
score:
  band: developing
  composite: 52.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.21
      facet: regulatory
      mean: 15.1
      score: 29.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 50.47
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 51.96
  coverage:
    artifact_dirs: 24
    catalog_earned: 74.8
    catalog_earned_first_party: 12.0
    catalog_gap: 40.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 51.1
    contract_governance: 22.0
    contract_quality: 69.6
    developer_ergonomics: 52.9
    discoverability: 83.9
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 5
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 29.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: MailSnail Authentication
  slug: mailsnail-dev-authentication
  summary_line: 3 schemes
- kind: domain-security
  name: MailSnail Domain Security
  slug: mailsnail-dev-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: MailSnail Vulnerability Disclosure
  slug: mailsnail-dev-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 1
skills:
- name: get-balance
  slug: mailsnail-dev-get-balance
  url: https://artifacts.apis.io/mailsnail-dev/skills/mailsnail-dev-get-balance.md
slug: mailsnail-dev
tags:
- Company
- Artificial Intelligence
- Mail
- Physical
- Automation
website: https://mailsnail.dev/
---
