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
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: verified
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: quarter
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: derived
    event_surface_described: verified
    idempotency: verified
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: documented
    rate_limit_signal: verified
    ratelimit_headers_declared: partial
    reversibility_documented: verified
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 62.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 75
  human_in_the_loop: 7
  name: Volai Agentic Access
  operation_count: 129
  slug: volai-cz-agentic-access
  summary_line: 129 operations · 75 acting · 7 human-in-the-loop
api_count: 1
apis:
- description: 'Czech Twilio for vibecoders: numbers, calls, SMS and an AI voice agent through a single REST API.'
  name: volai REST API
  slug: volai-rest-api
- baseURL: https://volai.cz
  baseurl_source: declared
  description: The Account API from Volai covering account.
  name: Volai Account API
  slug: volai-cz-account-api
- baseURL: https://volai.cz
  baseurl_source: declared
  description: The Agents API from Volai covering agents.
  name: Volai Agents API
  slug: volai-cz-agents-api
- baseURL: https://volai.cz
  baseurl_source: declared
  description: The Api Keys API from Volai covering api keys.
  name: Volai Api Keys API
  slug: volai-cz-api-keys-api
- baseURL: https://volai.cz
  baseurl_source: declared
  description: The Balance API from Volai covering balance.
  name: Volai Balance API
  slug: volai-cz-balance-api
- baseURL: https://volai.cz
  baseurl_source: declared
  description: The Billing API from Volai covering billing.
  name: Volai Billing API
  slug: volai-cz-billing-api
- baseURL: https://volai.cz
  baseurl_source: declared
  description: The Calls API from Volai covering calls.
  name: Volai Calls API
  slug: volai-cz-calls-api
- baseURL: https://volai.cz
  baseurl_source: declared
  conformant_ops: 1
  description: The Changelog API from Volai covering changelog.
  name: Volai Changelog API
  slug: volai-cz-changelog-api
- baseURL: https://volai.cz
  baseurl_source: declared
  description: The Credit API from Volai covering credit.
  name: Volai Credit API
  slug: volai-cz-credit-api
- baseURL: https://volai.cz
  baseurl_source: declared
  description: The Dnc API from Volai covering dnc.
  name: Volai Dnc API
  slug: volai-cz-dnc-api
- baseURL: https://volai.cz
  baseurl_source: declared
  description: The Integrations API from Volai covering integrations.
  name: Volai Integrations API
  slug: volai-cz-integrations-api
- baseURL: https://volai.cz
  baseurl_source: declared
  description: The Messages API from Volai covering messages.
  name: Volai Messages API
  slug: volai-cz-messages-api
- baseURL: https://volai.cz
  baseurl_source: declared
  description: The Numbers API from Volai covering numbers.
  name: Volai Numbers API
  slug: volai-cz-numbers-api
- baseURL: https://volai.cz
  baseurl_source: declared
  description: The Outbound API from Volai covering outbound.
  name: Volai Outbound API
  slug: volai-cz-outbound-api
- baseURL: https://volai.cz
  baseurl_source: declared
  description: The Relay API from Volai covering relay.
  name: Volai Relay API
  slug: volai-cz-relay-api
- baseURL: https://volai.cz
  baseurl_source: declared
  description: The Rings API from Volai covering rings.
  name: Volai Rings API
  slug: volai-cz-rings-api
- baseURL: https://volai.cz
  baseurl_source: declared
  description: The Setup Orders API from Volai covering setup orders.
  name: Volai Setup Orders API
  slug: volai-cz-setup-orders-api
- baseURL: https://volai.cz
  baseurl_source: declared
  description: The Sms Numbers API from Volai covering sms numbers.
  name: Volai Sms Numbers API
  slug: volai-cz-sms-numbers-api
- baseURL: https://volai.cz
  baseurl_source: declared
  description: The Subscription API from Volai covering subscription.
  name: Volai Subscription API
  slug: volai-cz-subscription-api
- baseURL: https://volai.cz
  baseurl_source: declared
  description: The Tasks API from Volai covering tasks.
  name: Volai Tasks API
  slug: volai-cz-tasks-api
- baseURL: https://volai.cz
  baseurl_source: declared
  description: The Tools API from Volai covering tools.
  name: Volai Tools API
  slug: volai-cz-tools-api
- baseURL: https://volai.cz
  baseurl_source: declared
  description: The Voice Sms Numbers API from Volai covering voice sms numbers.
  name: Volai Voice Sms Numbers API
  slug: volai-cz-voice-sms-numbers-api
- baseURL: https://volai.cz
  baseurl_source: declared
  description: The Voices API from Volai covering voices.
  name: Volai Voices API
  slug: volai-cz-voices-api
- baseURL: https://volai.cz
  baseurl_source: declared
  description: The Webhook API from Volai covering webhook.
  name: Volai Webhook API
  slug: volai-cz-webhook-api
- description: Official hosted MCP server connecting MCP clients to Volai telephony and AI voice agent tools over Streamable HTTP; OAuth sign-in discovered via protected-resource metadata, or a Bearer vk_ API key.
  name: Volai MCP server
  slug: volai-mcp-server
artifact_total: 35
asyncapis:
- description: ''
  name: Volai Cz Webhooks
  slug: volai-cz-webhooks
common:
- group: start
  title: ''
  type: DeveloperPortal
  url: https://api.example.com/hooks/volai&quot;
- group: commercial
  href: https://artifacts.apis.io/volai-cz/finops/volai-cz-finops.yml
  title: ''
  type: FinOps
  url: finops/volai-cz-finops.yml
- group: design
  href: https://artifacts.apis.io/volai-cz/vocabulary/volai-cz-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/volai-cz-vocabulary.yml
- group: auth
  href: https://artifacts.apis.io/volai-cz/well-known/volai-cz-volai-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/volai-cz-volai-security.txt
- group: build
  href: https://artifacts.apis.io/volai-cz/integrations/volai-cz-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/volai-cz-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/volai-cz/capabilities/volai-cz-capability-edges.yml
  title: volai-cz Business Capability Map
  type: CapabilityMap
  url: capabilities/volai-cz-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/volai-cz/agentic-access/volai-cz-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/volai-cz-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/volai-cz/plans/volai-cz-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/volai-cz-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/volai-cz/rules/volai-cz-rules.yml
  title: ''
  type: Spectral
  url: rules/volai-cz-rules.yml
- group: agent
  href: https://artifacts.apis.io/volai-cz/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/volai-cz/asyncapi/volai-cz-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/volai-cz-webhooks.yml
- group: build
  href: https://artifacts.apis.io/volai-cz/cli/volai-cz-cli.yml
  title: ''
  type: CLI
  url: cli/volai-cz-cli.yml
- group: operate
  href: https://artifacts.apis.io/volai-cz/changelog/volai-cz-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/volai-cz-changelog.yml
- group: design
  href: https://artifacts.apis.io/volai-cz/conventions/volai-cz-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/volai-cz-conventions.yml
- group: design
  href: https://artifacts.apis.io/volai-cz/conventions/volai-cz-conventions.yml
  title: ''
  type: Conventions
  url: conventions/volai-cz-conventions.yml
- group: auth
  href: https://artifacts.apis.io/volai-cz/security/volai-cz-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/volai-cz-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/volai-cz/authentication/volai-cz-authentication.yml
  title: ''
  type: Authentication
  url: authentication/volai-cz-authentication.yml
- group: design
  href: https://artifacts.apis.io/volai-cz/errors/volai-cz-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/volai-cz-problem-types.yml
- group: design
  href: https://artifacts.apis.io/volai-cz/conformance/volai-cz-conformance.yml
  title: ''
  type: Conformance
  url: conformance/volai-cz-conformance.yml
- group: agent
  href: https://artifacts.apis.io/volai-cz/llms/volai-cz-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/volai-cz-llms.txt
- group: auth
  href: https://artifacts.apis.io/volai-cz/well-known/volai-cz-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/volai-cz-security.txt
- group: agent
  href: https://artifacts.apis.io/volai-cz/well-known/volai-cz-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/volai-cz-well-known.yml
- group: other
  href: https://artifacts.apis.io/volai-cz/hosts/volai-cz-hosts.yml
  title: ''
  type: Hosts
  url: hosts/volai-cz-hosts.yml
- group: other
  href: https://artifacts.apis.io/volai-cz/vendors/volai-cz-vendors.yml
  title: ''
  type: Vendors
  url: vendors/volai-cz-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://volai.cz/en/legal/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://volai.cz/en/legal/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://volai.cz/en/pricing
- group: docs
  title: ''
  type: Documentation
  url: https://volai.cz/docs
- group: operate
  title: ''
  type: ChangeLog
  url: https://volai.cz/en/changelog
- group: company
  title: ''
  type: Blog
  url: https://volai.cz/blog
- group: start
  title: ''
  type: GettingStarted
  url: https://volai.cz/en/docs
- group: docs
  title: ''
  type: APIReference
  url: https://volai.cz/docs/api
- group: auth
  href: https://artifacts.apis.io/volai-cz/security/volai-cz-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/volai-cz-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/volai-cz/security/volai-cz-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/volai-cz-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://volai.cz/
- group: commercial
  href: https://artifacts.apis.io/volai-cz/terms/volai-cz-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/volai-cz-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/volai-cz/privacy/volai-cz-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/volai-cz-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/volai-cz/eligibility/volai-cz-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/volai-cz-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/volai-cz/ai-preferences/volai-cz-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/volai-cz-ai-preferences.yml
- group: other
  title: ''
  type: APIsJSON
  url: https://volai.cz/.well-known/apis.json
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://volai.cz/.well-known/agent-skills/index.json
created: '2026-10-31'
description: Volai is a Czech telephony platform (operated by ANOVIA Finance s.r.o.) offering phone numbers, voice calls, SMS and AI voice agents through a single REST API and an official hosted MCP server at https://volai.cz/mcp (Streamable HTTP, OAuth or vk_ API key), listed in the MCP registry as cz.volai/volai. Developers can integrate calling, messaging, calendar-aware voice agents and billing without contracts, and the company publishes an APIs.json index at https://volai.cz/.well-known/apis.json.
finops:
- has_sources: true
  method: derived
  name: Volai Finops
  primary_unit: seat
  service_category: ''
  slug: volai-cz-finops
  template: false
image: https://volai.cz/cs/opengraph-image/og?b998a108c0ec35c0
layout: provider
mcp_servers:
- description: Remote MCP server at volai.cz requiring OAuth; 103 tools listed.
  name: Volai MCP server
  slug: volai-mcp-server
modified: '2026-12-03'
name: Volai
nav: Providers
network: true
overview: 'Volai publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 25 APIs, including Account API, Agents API, Api Keys API, and 22 more. Tagged areas include Company, Telecommunication, Voice, SMS, and MCP.


  The Volai catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Volai''s developer surface includes CLI, changelog, authentication, pricing, documentation, engineering blog, getting-started guide, and 34 more developer resources.'
plans:
- name: Volai Plans Pricing
  plan_count: 3
  slug: volai-cz-plans-pricing
random_paper: 5
rules:
- authorship: generated
  effective_rule_count: 98
  extends:
  - spectral:oas
  name: Volai API Rules
  rule_count: 57
  severity_counts:
    error: 46
    hint: 0
    info: 2
    warn: 9
  slug: volai-cz-rules
score:
  band: strong
  composite: 58.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.07
      facet: regulatory
      mean: 20.4
      score: 27.5
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 58.25
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 58.6
  coverage:
    artifact_dirs: 37
    catalog_earned: 57.8
    catalog_earned_first_party: 12.0
    catalog_gap: 57.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 70.2
    contract_governance: 22.0
    contract_quality: 60.1
    developer_ergonomics: 66.7
    discoverability: 91.7
    operational_transparency: 31.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - czech-republic
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 58.6
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 23
    mcp: first-party
    skills: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Telecommunications
    regime_id: telecommunications
    score: 27.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Volai Authentication
  slug: volai-cz-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Volai Domain Security
  slug: volai-cz-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Volai Vulnerability Disclosure
  slug: volai-cz-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 1
skills:
- name: sample-workflow
  slug: volai-cz-sample-skill
  url: https://artifacts.apis.io/volai-cz/skills/volai-cz-sample-skill.md
slug: volai-cz
tags:
- Company
- Telecommunication
- Voice
- SMS
- MCP
- AI Voice Agents
website: https://volai.cz/
---
