---
access_model:
  confidence: medium
  label: Paid
  onboarding: unknown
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
    agent_card: false
    agent_skills: partial
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: false
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: false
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
  score: 36.8
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: RESTful API for LinkedCamp platform providing endpoints for users, campaigns, leads, conversations, webhooks, tags, blacklists, and API tokens.
  name: LinkedCamp API
  slug: api
- baseURL: https://api.linkedcamp.com
  baseurl_source: declared
  description: 'Linkedcamp API as documented publicly: 26 operations. Contract generated from the documentation by API Evangelist (2026-11-14); not the provider''s own document.'
  name: Linkedcamp API
  slug: linkedcamp-com-api
artifact_total: 8
asyncapis:
- description: ''
  name: Linkedcamp Com Webhooks
  slug: linkedcamp-com-webhooks
common:
- group: other
  href: https://artifacts.apis.io/linkedcamp-com/capabilities/linkedcamp-com-capability-edges.yml
  title: Linkedcamp Business Capability Map
  type: CapabilityMap
  url: capabilities/linkedcamp-com-capability-edges.yml
- group: commercial
  href: https://artifacts.apis.io/linkedcamp-com/plans/linkedcamp-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/linkedcamp-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/linkedcamp-com/rules/linkedcamp-com-rules.yml
  title: ''
  type: Spectral
  url: rules/linkedcamp-com-rules.yml
- group: design
  href: https://artifacts.apis.io/linkedcamp-com/vocabulary/linkedcamp-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/linkedcamp-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/linkedcamp-com/asyncapi/linkedcamp-com-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/linkedcamp-com-webhooks.yml
- group: operate
  href: https://artifacts.apis.io/linkedcamp-com/changelog/linkedcamp-com-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/linkedcamp-com-changelog.yml
- group: auth
  title: ''
  type: Compliance
  url: https://www.linkedcamp.com/security
- group: auth
  href: https://artifacts.apis.io/linkedcamp-com/authentication/linkedcamp-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/linkedcamp-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/linkedcamp-com/conformance/linkedcamp-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/linkedcamp-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/linkedcamp-com/llms/linkedcamp-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/linkedcamp-com-llms.txt
- group: other
  href: https://artifacts.apis.io/linkedcamp-com/a2a/linkedcamp-com-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/linkedcamp-com-a2a.yml
- group: auth
  href: https://artifacts.apis.io/linkedcamp-com/well-known/linkedcamp-com-help-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/linkedcamp-com-help-security.txt
- group: agent
  href: https://artifacts.apis.io/linkedcamp-com/well-known/linkedcamp-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/linkedcamp-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/linkedcamp-com/hosts/linkedcamp-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/linkedcamp-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/linkedcamp-com/vendors/linkedcamp-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/linkedcamp-com-vendors.yml
- group: design
  title: ''
  type: Webhooks
  url: https://www.linkedcamp.com/integrations/webhooks
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.linkedcamp.com/terms
- group: operate
  title: ''
  type: Support
  url: https://help.linkedcamp.com/en/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.linkedcamp.com/
- group: auth
  title: ''
  type: Security
  url: https://www.linkedcamp.com/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.linkedcamp.com/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://www.linkedcamp.com/pricing
- group: start
  title: ''
  type: Login
  url: https://app.linkedcamp.com/login
- group: operate
  title: ''
  type: ChangeLog
  url: https://www.linkedcamp.com/changelog
- group: company
  title: ''
  type: Blog
  url: https://www.linkedcamp.com/blog
- group: docs
  title: ''
  type: APIReference
  url: https://docs.linkedcamp.com/api-reference/overview
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.linkedcamp.com/mcp/quickstart
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/LinkedCamp
- group: auth
  href: https://artifacts.apis.io/linkedcamp-com/security/linkedcamp-com-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/linkedcamp-com-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/linkedcamp-com/security/linkedcamp-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/linkedcamp-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.linkedcamp.com
- group: docs
  title: ''
  type: Documentation
  url: https://docs.linkedcamp.com
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/linkedcamp/hermes-plugin
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://docs.linkedcamp.com/.well-known/agent-skills/index.json
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://docs.linkedcamp.com/.well-known/skills/index.json
coverage:
  detail: the company publishes developer documentation but serves no machine-readable contract from it
  evidence:
  - status: null
    url: https://docs.linkedcamp.com/mcp
  - status: 200
    url: https://www.linkedcamp.com
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-14'
description: Linkedcamp provides an AI‑driven LinkedIn outreach platform for lead‑generation agencies. It enables agencies to run automated, agentic LinkedIn campaigns and email follow‑ups across multiple client accounts, with white‑label branding, Stripe Connect billing, and a suite of AI agents that handle messaging, qualification, and reporting. The service offers dedicated IPs, smart limits, safety features, and integrations with CRM and automation tools, all accessible via a RESTful API and MCP tooling for 133 AI tools.
image: https://www.linkedcamp.com/opengraph-image
layout: provider
modified: '2026-11-14'
name: Linkedcamp
nav: Providers
network: true
overview: 'Linkedcamp is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Lead Generation, Artificial Intelligence, Automation, and LinkedIn.


  The Linkedcamp catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Linkedcamp''s developer surface includes changelog, authentication, support, pricing, engineering blog, API reference, getting-started guide, and 28 more developer resources.'
plans:
- name: Linkedcamp Plans Pricing
  plan_count: 10
  slug: linkedcamp-com-plans-pricing
random_paper: 12
rules:
- authorship: generated
  effective_rule_count: 78
  extends:
  - spectral:oas
  name: Linkedcamp API Rules
  rule_count: 37
  severity_counts:
    error: 35
    hint: 0
    info: 1
    warn: 1
  slug: linkedcamp-com-rules
score:
  band: developing
  composite: 50.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.09
      facet: regulatory
      mean: 15.1
      score: 29.0
      weight: 0.15
    base: 48.07
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 50.15
  coverage:
    artifact_dirs: 21
    catalog_earned: 54.8
    catalog_earned_first_party: 12.0
    catalog_gap: 60.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 74.5
    contract_governance: 22.0
    contract_quality: 20.3
    developer_ergonomics: 52.8
    discoverability: 83.9
    operational_transparency: 50.0
  previous_composite: 50.2
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 29.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/linkedcamp-com/linkedcamp-com-2026-12-08T224823.png
security:
- kind: authentication
  name: Linkedcamp Authentication
  slug: linkedcamp-com-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Linkedcamp Domain Security
  slug: linkedcamp-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Linkedcamp Trust Center
  slug: linkedcamp-com-trust-center
  summary_line: PCI DSS, GDPR
slug: linkedcamp-com
tags:
- Company
- Lead Generation
- Artificial Intelligence
- Automation
- LinkedIn
website: https://www.linkedcamp.com
---
