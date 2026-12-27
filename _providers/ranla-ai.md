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
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: verified
    ratelimit_headers_declared: partial
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 55.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 71
  human_in_the_loop: 2
  name: Ranla Agentic Access
  operation_count: 117
  slug: ranla-ai-agentic-access
  summary_line: 117 operations · 71 acting · 2 human-in-the-loop
api_count: 1
apis:
- baseURL: https://api.ranla.ai
  baseurl_source: declared
  description: 'Your affiliate and referral program: partners and their links, campaigns (commission plans), referrals, the commission ledger, and payouts. Payout runs are approved by the account owner in the dashboa'
  name: Ranla Affiliates API
  slug: ranla-ai-affiliates-api
- baseURL: https://api.ranla.ai
  baseurl_source: declared
  description: Create and manage event-driven transactional automations
  name: Ranla Automations API
  slug: ranla-ai-automations-api
- baseURL: https://api.ranla.ai
  baseurl_source: declared
  description: 'Sign a CLI or coding agent in through the browser, with no key to copy: start a sign-in, show the person the link and code, poll until they approve, and receive a new API key for the workspace they pi'
  name: Ranla Cli Login API
  slug: ranla-ai-clilogin-api
- baseURL: https://api.ranla.ai
  baseurl_source: declared
  description: Named buckets of contacts, maintained by hand or by API
  name: Ranla Contact Lists API
  slug: ranla-ai-contactlists-api
- baseURL: https://api.ranla.ai
  baseurl_source: declared
  description: People you can market to, with the product attributes you sync up
  name: Ranla Contacts API
  slug: ranla-ai-contacts-api
- baseURL: https://api.ranla.ai
  baseurl_source: declared
  description: Report that a conversion goal happened. Each conversion is attributed to the last campaign or automation email that touched the person — by click id when you have one, otherwise by their most recent c
  name: Ranla Conversions API
  slug: ranla-ai-conversions-api
- baseURL: https://api.ranla.ai
  baseurl_source: declared
  description: Best-effort metrics computed from stored email events
  name: Ranla Deliverability API
  slug: ranla-ai-deliverability-api
- baseURL: https://api.ranla.ai
  baseurl_source: declared
  description: The Domains API from Ranla — 2 operation(s) for domains.
  name: Ranla Domains API
  slug: ranla-ai-domains-api
- baseURL: https://api.ranla.ai
  baseurl_source: declared
  description: The Emails API from Ranla — 5 operation(s) for emails.
  name: Ranla Emails API
  slug: ranla-ai-emails-api
- baseURL: https://api.ranla.ai
  baseurl_source: declared
  description: Custom events that trigger transactional automations
  name: Ranla Events API
  slug: ranla-ai-events-api
- baseURL: https://api.ranla.ai
  baseurl_source: declared
  description: Receive domains, inbound ingestion, and received email retrieval
  name: Ranla Inbound API
  slug: ranla-ai-inbound-api
- baseURL: https://api.ranla.ai
  baseurl_source: declared
  description: The Integrations API from Ranla — 3 operation(s) for integrations.
  name: Ranla Integrations API
  slug: ranla-ai-integrations-api
- baseURL: https://api.ranla.ai
  baseurl_source: declared
  description: Ranla's own `<noun> <verb>` commands (`campaign list`, `segment create`, `page propose`, …) and the approval cards for the ones that need sign-off. The same rules apply as in the app.
  name: Ranla Ranla Commands API
  slug: ranla-ai-ranlacommands-api
- baseURL: https://api.ranla.ai
  baseurl_source: declared
  description: Credentials for the SMTP relay, for tools that send over SMTP instead of the HTTP API
  name: Ranla Smtp Credentials API
  slug: ranla-ai-smtpcredentials-api
- baseURL: https://api.ranla.ai
  baseurl_source: declared
  description: Account-level recipient suppressions (bounce/complaint/manual)
  name: Ranla Suppressions API
  slug: ranla-ai-suppressions-api
- baseURL: https://api.ranla.ai
  baseurl_source: declared
  description: Email templates with `{{variable}}` interpolation
  name: Ranla Templates API
  slug: ranla-ai-templates-api
- baseURL: https://api.ranla.ai
  baseurl_source: declared
  description: The Webhooks API from Ranla — 2 operation(s) for webhooks.
  name: Ranla Webhooks API
  slug: ranla-ai-webhooks-api
- baseURL: https://api.ranla.ai
  baseurl_source: declared
  description: Manage API keys (list, create, revoke)
  name: Ranla API Keys API
  slug: ranla-ai-api-keys-api
artifact_total: 36
asyncapis:
- description: ''
  name: Ranla Ai Webhooks
  slug: ranla-ai-webhooks
common:
- group: other
  href: https://artifacts.apis.io/ranla-ai/capabilities/ranla-ai-capability-edges.yml
  title: Ranla Business Capability Map
  type: CapabilityMap
  url: capabilities/ranla-ai-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/ranla-ai/agentic-access/ranla-ai-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/ranla-ai-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/ranla-ai/plans/ranla-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/ranla-ai-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/ranla-ai/rules/ranla-ai-rules.yml
  title: ''
  type: Spectral
  url: rules/ranla-ai-rules.yml
- group: design
  href: https://artifacts.apis.io/ranla-ai/json-ld/ranla-ai-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/ranla-ai-context.jsonld
- group: design
  href: https://artifacts.apis.io/ranla-ai/vocabulary/ranla-ai-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/ranla-ai-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/ranla-ai/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/ranla-ai/asyncapi/ranla-ai-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/ranla-ai-webhooks.yml
- group: design
  href: https://artifacts.apis.io/ranla-ai/data-model/ranla-ai-data-model.yml
  title: ''
  type: DataModel
  url: data-model/ranla-ai-data-model.yml
- group: design
  href: https://artifacts.apis.io/ranla-ai/conventions/ranla-ai-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/ranla-ai-conventions.yml
- group: design
  href: https://artifacts.apis.io/ranla-ai/conventions/ranla-ai-conventions.yml
  title: ''
  type: Conventions
  url: conventions/ranla-ai-conventions.yml
- group: auth
  href: https://artifacts.apis.io/ranla-ai/authentication/ranla-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/ranla-ai-authentication.yml
- group: design
  href: https://artifacts.apis.io/ranla-ai/errors/ranla-ai-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/ranla-ai-problem-types.yml
- group: design
  href: https://artifacts.apis.io/ranla-ai/conformance/ranla-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/ranla-ai-conformance.yml
- group: agent
  href: https://artifacts.apis.io/ranla-ai/llms/ranla-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/ranla-ai-llms.txt
- group: agent
  href: https://artifacts.apis.io/ranla-ai/well-known/ranla-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/ranla-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/ranla-ai/hosts/ranla-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/ranla-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/ranla-ai/vendors/ranla-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/ranla-ai-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://ranla.ai/legal/terms
- group: operate
  title: ''
  type: Support
  url: https://ranla.ai/support
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://ranla.ai/legal/privacy
- group: start
  title: ''
  type: Login
  url: https://app.ranla.ai/login
- group: operate
  title: ''
  type: ChangeLog
  url: https://ranla.ai/changelog
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.ranla.ai/quickstart
- group: auth
  href: https://artifacts.apis.io/ranla-ai/security/ranla-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ranla-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://ranla.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.ranla.ai/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.ranla.ai/api-explorer
- group: commercial
  title: ''
  type: Pricing
  url: https://ranla.ai/pricing
created: '2026-11-22'
description: Ranla is an AI‑powered growth engineering platform that automates marketing tasks across channels such as email, paid ads, search, Reddit and social. It connects to code repositories and analytics tools, proposes and runs experiments, tracks sign‑ups, activations and revenue, and provides measurable lift on growth goals. Targeted at SaaS companies, startups and mid‑market businesses, Ranla offers a no‑code interface, AI‑driven recommendations, and integrates with GitHub, PostHog, Amplitude, Mixpanel, Stripe, Slack and more.
image: https://ranla.ai/brand/og-image.png
json_schemas:
- name: CreateAffiliateCampaignRequest
  property_count: 19
  slug: ranla-ai-create-affiliate-campaign-request
- name: EmailListItem
  property_count: 17
  slug: ranla-ai-email-list-item
- name: SendEmailRequest
  property_count: 23
  slug: ranla-ai-send-email-request
- name: TriggerEventRequest
  property_count: 6
  slug: ranla-ai-trigger-event-request
- name: UpdateAffiliateRequest
  property_count: 13
  slug: ranla-ai-update-affiliate-request
- name: VerifyDomainResponse
  property_count: 15
  slug: ranla-ai-verify-domain-response
jsonld:
- class_count: 120
  name: Ranla Ai Context
  property_count: 268
  slug: ranla-ai-context
layout: provider
modified: '2026-11-22'
name: Ranla
nav: Providers
network: true
overview: 'Ranla publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 18 APIs, including Affiliates API, Automations API, Cli Login API, and 15 more. Tagged areas include Artificial Intelligence, Marketing, Growth, Software-as-a-Service, and Automation.


  The Ranla catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Ranla''s developer surface includes authentication, support, changelog, getting-started guide, documentation, API reference, pricing, and 22 more developer resources.'
plans:
- name: Ranla Plans Pricing
  plan_count: 5
  slug: ranla-ai-plans-pricing
random_paper: 13
rules:
- authorship: generated
  effective_rule_count: 98
  extends:
  - spectral:oas
  name: Ranla API Rules
  rule_count: 57
  severity_counts:
    error: 41
    hint: 0
    info: 1
    warn: 15
  slug: ranla-ai-rules
score:
  band: strong
  composite: 61.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.49
      facet: regulatory
      mean: 15.1
      score: 18.4
      weight: 0.15
    - against: peer mean
      contribution: 8.18
      facet: upsert
      mean: 7.06
      score: 88.9
      weight: 0.1
    base: 52.81
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 61.49
  coverage:
    artifact_dirs: 24
    catalog_earned: 74.8
    catalog_earned_first_party: 12.0
    catalog_gap: 40.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 74.2
    developer_ergonomics: 45.9
    discoverability: 73.2
    operational_transparency: 21.4
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 61.5
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 18
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 18.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 88.9
security:
- kind: authentication
  name: Ranla Authentication
  slug: ranla-ai-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Ranla Domain Security
  slug: ranla-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 5
skills:
- name: ranla-ai-contact-upsert
  slug: ranla-ai-contact-upsert
  url: https://artifacts.apis.io/ranla-ai/skills/ranla-ai-contact-upsert.md
- name: ranla-ai-conversions-create-and-list
  slug: ranla-ai-conversions-create-and-list
  url: https://artifacts.apis.io/ranla-ai/skills/ranla-ai-conversions-create-and-list.md
- name: ranla-ai-create-and-activate-automation
  slug: ranla-ai-create-and-activate-automation
  url: https://artifacts.apis.io/ranla-ai/skills/ranla-ai-create-and-activate-automation.md
- name: ranla-ai-create-and-approve-affiliate
  slug: ranla-ai-create-and-approve-affiliate
  url: https://artifacts.apis.io/ranla-ai/skills/ranla-ai-create-and-approve-affiliate.md
- name: ranla-ai-manage-webhooks
  slug: ranla-ai-manage-webhooks
  url: https://artifacts.apis.io/ranla-ai/skills/ranla-ai-manage-webhooks.md
slug: ranla-ai
tags:
- Artificial Intelligence
- Marketing
- Growth
- Software-as-a-Service
- Automation
- Company
website: https://ranla.ai/
---
